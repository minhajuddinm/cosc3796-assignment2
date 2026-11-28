# server.py - COSC 3796 Assignment 2 receiver. Run: python server.py
import os
import time
from flask import Flask, request, render_template_string, send_from_directory

app = Flask(__name__)
UPLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

PAGE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="30">
  <title>Received Screenshots</title>
  <style>
    body { font-family: system-ui, sans-serif; background:#111; color:#eee; margin:24px; }
    h1 { font-size:20px; }
    .shot { margin-bottom:24px; }
    .shot img { max-width:900px; width:100%; border:1px solid #333; }
    .meta { color:#888; font-size:13px; margin-top:4px; }
    .empty { color:#888; }
  </style>
</head>
<body>
  <h1>Received Screenshots <span class="meta">(auto-refresh every 30s)</span></h1>
  {% if shots %}
    {% for s in shots %}
      <div class="shot">
        <img src="/uploads/{{ s.name }}">
        <div class="meta">{{ s.name }} &mdash; {{ s.when }}</div>
      </div>
    {% endfor %}
  {% else %}
    <p class="empty">No screenshots received yet.</p>
  {% endif %}
</body>
</html>
"""

@app.route("/upload", methods=["POST"])
def upload():
    f = request.files.get("screenshot")
    if not f:
        return "no file", 400
    name = "shot_%d.png" % int(time.time() * 1000)
    f.save(os.path.join(UPLOAD_DIR, name))
    print("[+] received", name, "from", request.remote_addr, flush=True)
    return "ok", 200

@app.route("/uploads/<path:name>")
def serve_upload(name):
    return send_from_directory(UPLOAD_DIR, name)

@app.route("/")
def index():
    files = [f for f in os.listdir(UPLOAD_DIR) if f.lower().endswith(".png")]
    files.sort(reverse=True)
    shots = []
    for f in files[:20]:
        ts = os.path.getmtime(os.path.join(UPLOAD_DIR, f))
        shots.append({"name": f, "when": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))})
    return render_template_string(PAGE, shots=shots)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)
