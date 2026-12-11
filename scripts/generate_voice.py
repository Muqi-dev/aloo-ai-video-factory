
import asyncio
import edge_tts

VOICE = "ur-PK-AsadNeural"

async def _generate(text, output):
    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="-5%",
        pitch="+5Hz"
    )
    await communicate.save(output)

def generate_voice(text, output):
    asyncio.run(_generate(text, output))
