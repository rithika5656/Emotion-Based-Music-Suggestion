from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Playlists for different emotions
PLAYLISTS = {
    'happy': [
        {'song': 'Walking on Sunshine', 'artist': 'Katrina & The Waves'},
        {'song': 'Good as Hell', 'artist': 'Lizzo'},
        {'song': 'Don\'t Stop Me Now', 'artist': 'Queen'},
        {'song': 'Shut Up and Dance', 'artist': 'Walk the Moon'},
        {'song': 'Electric Feel', 'artist': 'MGMT'},
    ],
    'sad': [
        {'song': 'Someone Like You', 'artist': 'Adele'},
        {'song': 'The Night We Met', 'artist': 'Lord Huron'},
        {'song': 'Skinny Love', 'artist': 'Bon Iver'},
        {'song': 'All Too Well', 'artist': 'Taylor Swift'},
        {'song': 'Tears in Heaven', 'artist': 'Eric Clapton'},
    ],
    'stressed': [
        {'song': 'Weightless', 'artist': 'Marconi Union'},
        {'song': 'Calm Down', 'artist': 'Rema & Selena Gomez'},
        {'song': 'Breathe', 'artist': 'Pink Floyd'},
        {'song': 'Meditation', 'artist': 'Vangelis'},
        {'song': 'Oasis', 'artist': 'Ólafur Arnalds'},
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/suggest', methods=['POST'])
def suggest_playlist():
    data = request.json
    mood = data.get('mood', '').lower()
    
    if mood not in PLAYLISTS:
        return jsonify({'error': 'Invalid mood. Choose from: happy, sad, stressed'}), 400
    
    playlist = PLAYLISTS[mood]
    return jsonify({
        'mood': mood,
        'playlist': playlist,
        'count': len(playlist)
    })

@app.route('/api/moods', methods=['GET'])
def get_moods():
    return jsonify({'moods': list(PLAYLISTS.keys())})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
