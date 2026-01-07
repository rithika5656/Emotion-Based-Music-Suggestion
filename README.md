# Emotion-Based Music Suggestion

A simple web application that suggests music playlists based on user mood (Happy, Sad, or Stressed).

## Features

- **Mood Selection**: Choose from three emotions - Happy, Sad, or Stressed
- **Smart Recommendations**: Get curated playlists tailored to your current emotional state
- **Responsive Design**: Beautiful UI that works on desktop and mobile devices
- **Real-time Suggestions**: Instant playlist recommendations

## Tech Stack

- **Backend**: Python with Flask
- **Frontend**: HTML, CSS, JavaScript
- **API**: RESTful API with Flask-CORS

## Installation

1. Clone the repository:
```bash
git clone https://github.com/rithika5656/Emotion-Based-Music-Suggestion.git
cd Emotion-Based-Music-Suggestion
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Select your mood and discover your playlist!

## Project Structure

```
Emotion-Based-Music-Suggestion/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── style.css         # Styling
    └── script.js         # Frontend logic
```

## API Endpoints

- `GET /` - Serve the main page
- `POST /api/suggest` - Get playlist recommendations
  - Request: `{"mood": "happy|sad|stressed"}`
  - Response: `{"mood": "...", "playlist": [...], "count": ...}`
- `GET /api/moods` - Get available moods

## Innovation

This app demonstrates how emotional intelligence can be applied to music recommendations, creating a personalized experience based on psychological principles of music therapy.

## License

MIT License
