import os
import json
from google import genai

def generate_story():

    api_key = os.environ["GEMINI_API_KEY"]
    model = os.environ["GEMINI_MODEL"]

    client = genai.Client(api_key=api_key)

    with open(
        "prompts/story_prompt.txt",
        encoding="utf-8"
    ) as f:
        prompt = f.read()

    interaction = client.interactions.create(
        model=model,
        input=prompt
    )

    story = json.loads(interaction.output_text)

    if not story.get("scenes"):
        raise ValueError("No scenes generated")

    return story
