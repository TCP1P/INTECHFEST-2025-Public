import os
import random
import shutil
from uuid import uuid4
import uuid
from flask import Flask, render_template, request, jsonify
import requests
from werkzeug.utils import secure_filename
from pydub import AudioSegment


app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

tracks = [
    {
        "id": "1",
        "title": "Aruarian Dance",
        "artist": "Nujabes",
        "duration": "3:45",
        "plays": "2.1M",
        "audio_url": "/static/audio/aru.mp3",
        "image_url": "/static/img/aru.jpg"
    },
    {
    "id": "2",
    "title": "Luv(sic) Part 1",
    "artist": "Nujabes ft. Shing02",
    "duration": "4:36",
    "plays": "2.1M",
    "audio_url": "/static/audio/luvp1.mp3",
    "image_url": "/static/img/aru.jpg"
  },
  {
    "id": "3",
    "title": "Luv(sic) Part 2",
    "myfav": os.getenv("FLAG", "INTECHFEST{0101day}"),
    "artist": "Nujabes ft. Shing02",
    "duration": "4:28",
    "plays": "1.9M",
    "audio_url": "/static/audio/luvp2.mp3",
    "image_url": "/static/img/aru.jpg"
  }
]

@app.after_request
def apply_csp(response):
    response.headers["Content-Security-Policy"] = (
    "default-src 'self'; "
    "style-src 'self' 'unsafe-inline'; "
    "img-src *"
    )
    return response

@app.route("/")
def index():
    return render_template("index.html", tracks=tracks)

@app.route("/song")
def getsong():
    return render_template("song.html", tracks=tracks)

banger_song_listener = [
 
]

@app.route("/check-song", methods=["POST"])
def song():
    if "file" not in request.files:
        return jsonify({"error": "No file part in request"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)
    try:
        if (request.remote_addr in banger_song_listener):
            dest_path = os.path.join("static/audio", f"{uuid.uuid4().hex}.{os.path.splitext(filename)[1]}")
            shutil.copy(filepath, dest_path)
            
            title = request.form.get("title", filename.rsplit(".", 1)[0])  #
            artist = request.form.get("artist", "Unknown Artist")
            duration = request.form.get("duration", "0")
            image_url = request.form.get("image_url", "/static/img/aru.jpg")
            try:
                requests.get(image_url)
            except:
                pass
            new_track = {
                "id": str(uuid4()), 
                "title": title, 
                "artist": artist,
                "duration":duration,
                "plays": "0",
                "audio_url": f"/static/audio/{filename}",  
                "image_url": image_url,
                "from_ip" : request.remote_addr
            }
            tracks.append(new_track)
            return jsonify({"success": "Song uploaded successfully"}), 201
        else:
            audio = AudioSegment.from_file(filepath)
            duration = len(audio) / 1000.0  
            channels = audio.channels
            frame_rate = audio.frame_rate
            if channels == 2 and frame_rate > 44200 and "nujabes" in filename.lower():
                banger_song_listener.append(request.remote_addr)
           
            return jsonify({
                "filename": filename,
                "duration_sec": round(duration, 2),
                "channels": channels,
                "frame_rate": frame_rate,
            })
    except Exception as e:
        os.remove(filepath)
        return jsonify({"error": str(e)}), 500
    finally:
        os.remove(filepath)
    

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5001,debug=False)
