
import json
from pathlib import Path
from datetime import datetime, timezone

from scripts.generate_story import generate_story
from scripts.generate_voice import generate_voice
from scripts.create_subtitles import create_subtitles
from scripts.create_video import create_video
from scripts.quality_check import check_video

def main():
    story = generate_story()

    folder = Path("output") / datetime.now(
        timezone.utc
    ).strftime("%Y%m%d_%H%M%S")

    folder.mkdir(parents=True, exist_ok=True)

    with open(folder / "story.json", "w", encoding="utf-8") as f:
        json.dump(story, f, ensure_ascii=False, indent=2)

    dialogue = " ".join(
        scene.get("dialogue", "")
        for scene in story.get("scenes", [])
    ).strip()

    if not dialogue:
        raise ValueError("Gemini returned an empty story.")

    audio = str(folder / "aloo_voice.mp3")
    video = str(folder / "aloo_short.mp4")
    subtitles = str(folder / "aloo_short.srt")

    generate_voice(dialogue, audio)
    create_subtitles(story, subtitles)
    create_video(audio, video, story)
    check_video(video)

    print("ALOO VIDEO CREATED:", video)

if __name__ == "__main__":
    main()
