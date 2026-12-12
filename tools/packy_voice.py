#!/usr/bin/env python3
"""Packy's voice for the home page tour (B201, 12 Dec 2026).

Writes public/audio/packy-tour-1.mp3 .. -4.mp3, one per step of public/home-tour.js,
spoken by Piper (free, open-source text-to-speech, runs offline once set up).

Voice: Piper's "kristin" (US English, medium), trained on LibriVox recordings, which are
public domain (the voice's MODEL_CARD on huggingface.co/rhasspy/piper-voices says so), so
the audio may be used on a commercial site. Two other public-domain voices were offered:
"cori" (UK, high) and "ljspeech" (US, high); change VOICE to switch.

Setup (once):
    pip install piper-tts
    curl -L -o <dir>/en_US-kristin-medium.onnx      https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/kristin/medium/en_US-kristin-medium.onnx
    curl -L -o <dir>/en_US-kristin-medium.onnx.json https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/kristin/medium/en_US-kristin-medium.onnx.json
Run:
    python3 tools/packy_voice.py <dir with the .onnx files>
Then bump AUDIO_V in public/home-tour.js (the files are cached) and re-run w180 (home-tour.js?v=<hash>).

The words follow the captions in public/home-tour.js STEPS, written to be spoken; change both together.
"""
import os, subprocess, sys, tempfile

VOICE = "en_US-kristin-medium"
LINES = [
    "Hi, I'm Packy! This map is where trips start. Tap any country with a green dot for its packing list, itinerary, and what to know before you go.",
    "Japan is our biggest guide. Tap Japan to zoom in on the airports, stations, cities and day trips, each with its own guide.",
    "Know where you're going? Type a country, or a city in Japan, and jump straight to its guide.",
    "Or let me draft your whole trip. Tell me where, when, and who's going. You get one plan with packing, weather and things to do, and you can email it to yourself. No sign-up.",
]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    model = os.path.join(sys.argv[1], VOICE + ".onnx")
    if not os.path.exists(model):
        sys.exit("missing " + model)
    out = os.path.join(ROOT, "public", "audio")
    os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for n, line in enumerate(LINES, 1):
            wav = os.path.join(tmp, "%d.wav" % n)
            subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", wav], input=line.encode(), check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            mp3 = os.path.join(out, "packy-tour-%d.mp3" % n)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ac", "1", "-b:a", "48k", mp3], check=True)
            print("wrote", os.path.relpath(mp3, ROOT))


if __name__ == "__main__":
    main()
