from flask import Flask, render_template, request, jsonify
from gtts import gTTS
import os, time, glob

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/tts', methods=['POST'])
def tts():
    data = request.get_json()
    text = data.get('text', '')

    if not text.strip():
        return jsonify({"error": "No text provided"}), 400

    # Remove old mp3 files before creating a new one
    old_files = glob.glob("static/output_*.mp3")
    for file in old_files:
        os.remove(file)

    # Generate unique filename to avoid caching
    timestamp = int(time.time())
    filename = f"static/output_{timestamp}.mp3"
    
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(filename)

    return jsonify({"audio_url": filename})

if __name__ == '__main__':
    app.run(debug=True)
