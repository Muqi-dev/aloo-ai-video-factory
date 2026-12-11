
import json

def create_subtitles(story, output):
    scenes = story.get("scenes", [])
    total = sum(max(1, len(s.get("dialogue", "").split()))
                for s in scenes)

    duration = max(30, int(story.get("duration_seconds", 40)))
    current = 0
    lines = []

    def stamp(seconds):
        h = seconds // 3600
        m = (seconds % 3600) // 60
        s = seconds % 60
        return f"{h:02}:{m:02}:{s:02},000"

    for scene in scenes:
        text = scene.get("dialogue", "").strip()
        if not text:
            continue

        words = max(1, len(text.split()))
        start = int(current / total * duration)
        current += words
        end = int(current / total * duration)

        lines.extend([
            str(len(lines) // 4 + 1),
            f"{stamp(start)} --> {stamp(max(start + 1, end))}",
            text,
            ""
        ])

    with open(output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
