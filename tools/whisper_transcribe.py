#!/usr/bin/env python3
"""Whisper Transcription - faster-whisper

Modelle werden bevorzugt LOKAL aus workspace/models/ geladen.
Beispiele:
  python3 tools/whisper_transcribe.py audio.ogg --language de --model medium
  python3 tools/whisper_transcribe.py audio.ogg --model large-v3-turbo
  python3 tools/whisper_transcribe.py audio.ogg --model-dir /pfad/zum/ordner
  python3 tools/whisper_transcribe.py --list-models
"""

import argparse
import os
import sys
import warnings

warnings.filterwarnings("ignore")

MODELS_DIR = "/home/node/.openclaw/workspace/models"
DEFAULT_MODEL = "large-v3-turbo"
KNOWN = ["tiny", "base", "small", "medium", "large-v3", "large-v3-turbo"]


def resolve_model_dir(name):
    """Name -> lokales Modellverzeichnis. None = nicht lokal vorhanden."""
    if name in KNOWN:
        p = os.path.join(MODELS_DIR, "faster-whisper-" + name)
        if os.path.isdir(p):
            return p
    return None


def main():
    ap = argparse.ArgumentParser(description="Whisper-Transkription mit faster-whisper")
    ap.add_argument("audio_file", nargs="?", help="Audio-Datei")
    ap.add_argument("--language", "-l", default="de", help="Sprache (default: de)")
    ap.add_argument("--model", "-m", default=DEFAULT_MODEL,
                    help="Modellname: " + ", ".join(KNOWN) + " (default: " + DEFAULT_MODEL + ")")
    ap.add_argument("--model-dir", type=str, default=None,
                    help="Direkter Pfad zum Modellordner (ueberschreibt --model)")
    ap.add_argument("--list-models", action="store_true", help="Lokale Modelle auflisten und beenden")
    args = ap.parse_args()

    if args.list_models:
        print("Lokale Modelle in " + MODELS_DIR + ":")
        found = False
        for n in KNOWN:
            p = os.path.join(MODELS_DIR, "faster-whisper-" + n)
            if os.path.isdir(p):
                print("  " + n + "  ->  " + p)
                found = True
        if not found:
            print("  (keine)")
        return

    if not args.audio_file:
        print("FEHLER: audio_file fehlt (oder --list-models nutzen).", file=sys.stderr)
        sys.exit(2)

    model_dir = args.model_dir
    if not model_dir:
        model_dir = resolve_model_dir(args.model)
        if not model_dir:
            p = os.path.join(MODELS_DIR, "faster-whisper-" + args.model)
            print("FEHLER: Modell " + args.model + " ist nicht lokal vorhanden.", file=sys.stderr)
            print("  erwartet: " + p, file=sys.stderr)
            print("  Verfuegbar mit --list-models. Ein Download ist aus dem Container", file=sys.stderr)
            print("  nicht moeglich (Egress-Allowlist).", file=sys.stderr)
            sys.exit(2)

    try:
        from faster_whisper import WhisperModel
    except Exception as e:
        print("FEHLER: faster_whisper nicht verfuegbar: " + str(e), file=sys.stderr)
        sys.exit(1)

    print("Lade Modell: " + model_dir, file=sys.stderr)
    model = WhisperModel(model_dir, device="auto", compute_type="auto")
    print("Transkribiere: " + args.audio_file, file=sys.stderr)
    segments, info = model.transcribe(args.audio_file, language=args.language, beam_size=5, vad_filter=True)
    print("Erkannt: " + info.language + " (prob: " + ("%.2f" % info.language_probability) + ")", file=sys.stderr)
    print(" ".join(seg.text for seg in segments).strip())


if __name__ == "__main__":
    main()