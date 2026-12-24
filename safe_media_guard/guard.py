import re
import subprocess
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class RedactionResult:
    sanitized_text: str
    redacted_counts: Dict[str, int]
    has_pii: bool


# Regex patterns for common Indian & global PII
PII_PATTERNS = {
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
    "PHONE_IN": r"(?:\+91[\-\s]?)?\b[6-9]\d{9}\b",
    "PAN_IN": r"\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b",
    "AADHAAR_LIKE": r"\b\d{4}[\s\-]?\d{4}[\s\-]?\d{4}\b",
}


def redact_pii(text: str) -> RedactionResult:
    """
    Scans text for common PII patterns and replaces them with placeholders.
    Designed to run locally before sending prompts to any cloud LLM/API.
    """
    sanitized = text
    counts: Dict[str, int] = {}

    for label, pattern in PII_PATTERNS.items():
        matches = re.findall(pattern, sanitized)
        if matches:
            counts[label] = len(matches)
            sanitized = re.sub(pattern, f"[{label}_REDACTED]", sanitized)

    return RedactionResult(
        sanitized_text=sanitized,
        redacted_counts=counts,
        has_pii=bool(counts),
    )


def tag_video_metadata(
    input_path: str,
    output_path: str,
    model_name: str = "LTX-Video",
    creator: str = "Stan45E",
) -> List[str]:
    """
    Embeds AI provenance metadata into an MP4 file using FFmpeg without
    re-encoding the video stream (fast & lossless).
    """
    comment = f"AI-Generated: true | Model: {model_name} | Creator: {creator}"
    cmd = [
        "ffmpeg",
        "-y",
        "-i", input_path,
        "-c", "copy",
        "-metadata", f"comment={comment}",
        "-metadata", f"artist={creator}",
        "-metadata", "ai_generated=true",
        output_path,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return cmd
