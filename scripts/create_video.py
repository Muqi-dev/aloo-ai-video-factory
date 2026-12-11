
import subprocess
import json
from pathlib import Path

def create_video(audio, output, story):
    image = "assets/characters/aloo/aloo.png"
    subtitle = str(Path(output).with_suffix(".srt"))

    if not Path(image).exists():
        raise FileNotFoundError(f"Missing character image: {image}")

    duration = max(30, int(story.get("duration_seconds", 40)))

    # Slow zoom effect on the master character image.
    vf = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,"
        "zoompan=z='min(zoom+0.0005,1.12)':"
        "x='iw/2-(iw/zoom/2)':"
        "y='ih/2-(ih/zoom/2)':"
        "d=1:s=1080x1920:fps=25,"
        "setsar=1,"
        f"subtitles={subtitle}:"
        "force_style='FontName=DejaVu Sans,FontSize=22,"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
        "BorderStyle=1,Outline=3,Alignment=2,MarginV=150',"
        "format=yuv420p"
    )

    command = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", image,
        "-i", audio,
        "-vf", vf,
        "-t", str(duration),
        "-r", "25",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-c:a", "aac",
        "-b:a", "128k",
        "-shortest",
        "-movflags", "+faststart",
        output
    ]

    subprocess.run(command, check=True)
