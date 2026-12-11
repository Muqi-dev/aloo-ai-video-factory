import subprocess

def create_video(audio, output):

    command = [
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i", "color=c=0xF3D7A3:s=1080x1920:r=25:d=45",
        "-i", audio,
        "-vf",
        "drawtext=text='ALOO':"
        "fontcolor=0x5A3218:"
        "fontsize=110:"
        "x=(w-text_w)/2:"
        "y=300,"
        "format=yuv420p",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-c:a", "aac",
        "-shortest",
        "-movflags", "+faststart",
        output
    ]

    subprocess.run(command, check=True)
