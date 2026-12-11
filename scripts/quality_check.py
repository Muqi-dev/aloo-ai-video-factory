
import subprocess
import json
import os

def check_video(video):
    result = subprocess.run([
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height",
        "-of", "json", video
    ], capture_output=True, text=True, check=True)

    data = json.loads(result.stdout)
    stream = data["streams"][0]

    if stream["width"] != 1080 or stream["height"] != 1920:
        raise ValueError("Incorrect video dimensions.")

    if os.path.getsize(video) < 100_000:
        raise ValueError("Video file is too small.")

    print("QUALITY CHECK PASSED")
