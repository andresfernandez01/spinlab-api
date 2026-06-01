from flask import Flask, jsonify, request
from flask_cors import CORS
from ytmusicapi import YTMusic
import traceback

app = Flask(__name__)
CORS(app)

yt = YTMusic()

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'version': '1.0'})

@app.route('/search', methods=['GET'])
def search():
    q = request.args.get('q', '').strip()
    limit = int(request.args.get('limit', 8))
    if not q:
        return jsonify({'error': 'Missing query'}), 400
    try:
        results = yt.search(q, filter='songs', limit=limit)
        tracks = []
        for r in results[:limit]:
            vid = r.get('videoId')
            if not vid:
                continue
            thumb = ''
            thumbs = r.get('thumbnails', [])
            if thumbs:
                thumb = thumbs[-1].get('url', '')
            artists = r.get('artists', [])
            artist = artists[0].get('name', '') if artists else ''
            album = r.get('album', {})
            album_name = album.get('name', '') if album else ''
            tracks.append({
                'videoId': vid,
                'title': r.get('title', ''),
                'artist': artist,
                'album': album_name,
                'duration': r.get('duration', ''),
                'thumbnail': thumb,
            })
        return jsonify({'tracks': tracks})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/recommendations', methods=['GET'])
def recommendations():
    vid = request.args.get('videoId', '').strip()
    limit = int(request.args.get('limit', 10))
    if not vid:
        return jsonify({'error': 'Missing videoId'}), 400
    try:
        data = yt.get_watch_playlist(videoId=vid, limit=limit+1)
        tracks = []
        for r in (data.get('tracks') or [])[1:limit+1]:  # skip first (current track)
            v = r.get('videoId')
            if not v:
                continue
            thumb = ''
            thumbs = r.get('thumbnail', [])
            if thumbs:
                thumb = thumbs[-1].get('url', '')
            artists = r.get('artists', [])
            artist = artists[0].get('name', '') if artists else ''
            tracks.append({
                'videoId': v,
                'title': r.get('title', ''),
                'artist': artist,
                'duration': r.get('duration', ''),
                'thumbnail': thumb,
            })
        return jsonify({'tracks': tracks})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/metadata', methods=['GET'])
def metadata():
    vid = request.args.get('videoId', '').strip()
    if not vid:
        return jsonify({'error': 'Missing videoId'}), 400
    try:
        data = yt.get_song(vid)
        details = data.get('videoDetails', {})
        micro = data.get('microformat', {}).get('microformatDataRenderer', {})
        thumbs = details.get('thumbnail', {}).get('thumbnails', [])
        thumb = thumbs[-1].get('url', '') if thumbs else ''
        return jsonify({
            'videoId': vid,
            'title': details.get('title', ''),
            'artist': details.get('author', ''),
            'thumbnail': thumb,
            'description': micro.get('description', ''),
            'duration': details.get('lengthSeconds', ''),
        })
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
