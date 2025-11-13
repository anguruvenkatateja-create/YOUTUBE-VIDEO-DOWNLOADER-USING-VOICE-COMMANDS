from flask import Flask, request, jsonify
from pytube import YouTube

app = Flask(__name__)

@app.route('/api/youtube', methods=['POST'])
def youtube_info():
    data = request.get_json()
    query = data['query']
    # In real code, handle YouTube search separately!
    try:
        yt = YouTube(query)
        response = {
            'title': yt.title,
            'thumbnail': yt.thumbnail_url,
            'duration': yt.length,
            'streams': []
        }
        for stream in yt.streams.filter(progressive=True, file_extension='mp4'):
            response['streams'].append({
                'mime_type': stream.mime_type,
                'resolution': stream.resolution,
                'url': stream.url
            })
        for stream in yt.streams.filter(only_audio=True):
            response['streams'].append({
                'mime_type': stream.mime_type,
                'resolution': None,
                'url': stream.url
            })
        return jsonify(response)
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)