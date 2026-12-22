"""The Vietnamese voice cannot say the English letter G ('ze'), so 'GG Academy' comes from an English voice.
Run after vo.py has recorded the intro: /usr/bin/python3 gg.py (mp3), then splice.py (join)."""
import asyncio
import edge_tts


async def main():
    await edge_tts.Communicate('Gee Gee Academy.', 'en-US-JennyNeural', rate='+4%', pitch='+12Hz').save('gg.mp3')

asyncio.run(main())
