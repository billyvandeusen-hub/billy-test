import socket
from datetime import datetime, timezone

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    # Inside a container, the hostname is the container ID (first 12 characters).
    container_id = socket.gethostname()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return f"""<!DOCTYPE html>
<html>
<head>
  <title>Billy's test app</title>
  <style>
    body {{ font-family: sans-serif; max-width: 40rem; margin: 4rem auto; padding: 0 1rem; }}
    code {{ background: #eee; padding: 0.1rem 0.4rem; border-radius: 4px; }}
  </style>
</head>
<body>
  <h1>It works!</h1>
  <p>This page comes from my own Docker image, running on EC2.</p>
  <p>Container ID: <code>{container_id}</code></p>
  <p>Page generated at: {now}</p>
</body>
</html>"""


if __name__ == "__main__":
    # 0.0.0.0 = accept connections from outside the container, not just from inside it.
    app.run(host="0.0.0.0", port=5000)
