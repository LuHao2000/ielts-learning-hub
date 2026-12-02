#!/usr/bin/env python3
"""Optional helper to generate high-quality UK/US/AU neural TTS MP3 audio via edge-tts.

Usage:
    pip install edge-tts
    python3 scripts/generate_tts.py "There is always a trade-off between accuracy and latency." --accent uk --out audio/sample.mp3
"""

import argparse
import asyncio
from pathlib import Path

VOICES = {
    "uk": "en-GB-SoniaNeural",
    "us": "en-US-JennyNeural",
    "au": "en-AU-NatashaNeural",
}


async def synthesize(text: str, accent: str, out_path: Path, rate: str) -> None:
    import edge_tts  # type: ignore

    out_path.parent.mkdir(parents=True, exist_ok=True)
    voice = VOICES.get(accent, VOICES["uk"])
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await communicate.save(str(out_path))
    print(f"Saved [{accent} / {voice}] -> {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate neural IELTS TTS audio (UK/US/AU).")
    parser.add_argument("text", help="English word, phrase, or sentence to synthesize.")
    parser.add_argument("--accent", choices=["uk", "us", "au"], default="uk", help="Accent (default: uk).")
    parser.add_argument("--rate", default="-5%", help="Speech rate adjustment, e.g. -10%%, +0%% (default: -5%%).")
    parser.add_argument("--out", default="audio/output.mp3", help="Output MP3 file path.")
    args = parser.parse_args()

    asyncio.run(synthesize(args.text, args.accent, Path(args.out), args.rate))


if __name__ == "__main__":
    main()
