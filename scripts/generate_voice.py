import subprocess

def generate_voice(text, output):

    subprocess.run([
        "espeak-ng",
        "-v", "ur",
        "-s", "145",
        "-w", output,
        text
    ], check=True)
