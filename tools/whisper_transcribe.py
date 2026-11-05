#!/usr/bin/env python3
"""Whisper Transcription Script - Faster Whisper
Default: large-v3-turbo (best quality). Use --model-dir for custom paths.
"""

import argparse
import sys
import warnings
warnings.filterwarnings("ignore")

# Default model path (local, pre-downloaded)
DEFAULT_MODEL_DIR = "/home/node/.openclaw/workspace/models/faster-whisper-large-v3-turbo"

def transcribe(audio_path, language="de", model_dir=None):
    if model_dir is None:
        model_dir = DEFAULT_MODEL_DIR
    from faster_whisper import WhisperModel
    print(f"Loading model from {model_dir}...", file=sys.stderr)
    model = WhisperModel(model_dir, device="auto", compute_type="auto")
    print(f"Transcribing {audio_path}...", file=sys.stderr)
    segments, info = model.transcribe(audio_path, language=language, beam_size=5, vad_filter=True)
    print(f"Detected: {info.language} (prob: {info.language_probability:.2f})", file=sys.stderr)
    return " ".join(seg.text for seg in segments).strip()

def main():
    parser = argparse.ArgumentParser(description="Whisper Transcription mit faster-whisper (default: large-v3-turbo)")
    parser.add_argument("audio_file", help="Audio file path")
    parser.add_argument("--language", "-l", default="de", help="Language code (default: de)")
    parser.add_argument("--model-dir", type=str, default=None, help=f"Local model directory (default: {DEFAULT_MODEL_DIR})")
    args = parser.parse_args()
    try:
        result = transcribe(args.audio_file, args.language, args.model_dir)
        print(result)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
