import json
import os
from pathlib import Path
from datetime import datetime

from scripts.generate_story import generate_story
from scripts.generate_voice import generate_voice
from scripts.create_video import create_video
from scripts.quality_check import check_video

def main():

    story = generate_story()

    folder = Path("output") / datetime.utcnow().strftime(
        "%Y%m%d_%H%M%S"
    )

    folder.mkdir(parents=True, exist_ok=True)

    with open(folder / "story.json", "w", encoding="utf-8") as f:
        json.dump(story, f, ensure_ascii=False, indent=2)

    dialogue = " ".join(
        scene["dialogue"]
        for scene in story["scenes"]
        if scene.get("dialogue")
    )

    audio = str(folder / "aloo_voice.wav")
    video = str(folder / "aloo_short.mp4")

    generate_voice(dialogue, audio)

    create_video(audio, video)

    check_video(video)

    print("ALOO VIDEO CREATED:", video)

if __name__ == "__main__":
    main()
