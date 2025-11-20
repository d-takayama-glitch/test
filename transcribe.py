"""Simple Whisper-based transcription helper for meeting audio."""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable, Tuple

import whisper


TextAndSegments = Tuple[str, Iterable[dict]]


def transcribe_audio(
    audio_path: Path,
    model_name: str = "small",
    language: str | None = None,
) -> TextAndSegments:
    """Run Whisper on the provided audio file.

    Parameters
    ----------
    audio_path: Path
        Path to the audio file to transcribe.
    model_name: str
        Whisper model name such as "tiny", "small", or "base".
    language: str | None
        Optional ISO language code. If omitted Whisper will try to detect it.

    Returns
    -------
    tuple[str, Iterable[dict]]
        The transcript text and the raw segment data returned by Whisper.
    """

    model = whisper.load_model(model_name)
    result = model.transcribe(str(audio_path), language=language)
    return result["text"].strip(), result.get("segments", [])


def write_outputs(
    transcript: str,
    segments: Iterable[dict],
    text_output: Path | None,
    segments_output: Path | None,
) -> None:
    if text_output:
        text_output.parent.mkdir(parents=True, exist_ok=True)
        text_output.write_text(transcript + "\n", encoding="utf-8")
    if segments_output:
        segments_output.parent.mkdir(parents=True, exist_ok=True)
        import json

        segments_output.write_text(
            json.dumps(list(segments), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Transcribe meeting audio with OpenAI Whisper.",
    )
    parser.add_argument(
        "audio",
        type=Path,
        help="Path to the audio file (mp3, wav, m4a, etc.)",
    )
    parser.add_argument(
        "--model",
        default="small",
        help="Whisper model size to load (tiny, base, small, medium, large)",
    )
    parser.add_argument(
        "--language",
        default=None,
        help="Optional language code (e.g. ja, en). Use auto-detect when omitted.",
    )
    parser.add_argument(
        "--text-output",
        type=Path,
        help="Where to save the transcript text. Defaults to stdout when omitted.",
    )
    parser.add_argument(
        "--segments-output",
        type=Path,
        help="Optional path to save raw segment JSON with timestamps and confidences.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    transcript, segments = transcribe_audio(
        audio_path=args.audio,
        model_name=args.model,
        language=args.language,
    )

    write_outputs(transcript, segments, args.text_output, args.segments_output)

    if args.text_output is None:
        print(transcript)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
