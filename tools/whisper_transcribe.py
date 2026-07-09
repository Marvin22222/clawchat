#!/usr/bin/env python3
"""Whisper Transcription Script - Faster Whisper mit large-v3 Modell"""

import argparse
import sys
import warnings
warnings.filterwarnings("ignore")

def transcribe(audio_path, language="de", model_size="large-v3"):
    """Transcribe audio file using faster-whisper"""
    
    from faster_whisper import WhisperModel
    
    print(f"Loading {model_size} model...", file=sys.stderr)
    model = WhisperModel(model_size, device="auto", compute_type="auto")
    
    print(f"Transcribing {audio_path}...", file=sys.stderr)
    segments, info = model.transcribe(
        audio_path,
        language=language,
        beam_size=5,
        vad_filter=True
    )
    
    print(f"Detected language: {info.language} (prob: {info.language_probability:.2f})", file=sys.stderr)
    
    full_text = []
    for segment in segments:
        full_text.append(segment.text)
    
    return " ".join(full_text).strip()

def main():
    parser = argparse.ArgumentParser(description="Whisper Transcription mit faster-whisper")
    parser.add_argument("audio_file", help="Path to audio file")
    parser.add_argument("--language", "-l", default="de", help="Language code (default: de)")
    parser.add_argument("--model", "-m", default="medium", help="Model size (default: medium)")
    
    args = parser.parse_args()
    
    try:
        result = transcribe(args.audio_file, args.language, args.model)
        print(result)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()