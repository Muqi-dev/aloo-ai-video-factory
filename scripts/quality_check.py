import subprocess
import json
import os

def check_video(path):

    result = subprocess.run([
        "ffprobe",
        "-v", "error",
        "-show_entries",
        "stream=codec_type,width,height",
        "-of", "json",
        path
    ], capture_output=True, text=True, check=True)

    data = json.loads(result.stdout)

    video = next(
        (s for s in data["streams"]
         if s["codec_type"] == "video"),
        None
    )

    if not video:
        raise ValueError("No video stream")

    if video["width"] != 1080 or video["height"] != 1920:
        raise ValueError("Incorrect video resolution")

    if os.path.getsize(path) < 10000:
        raise ValueError("Video file is too small")

    print("QUALITY CHECK PASSED")
