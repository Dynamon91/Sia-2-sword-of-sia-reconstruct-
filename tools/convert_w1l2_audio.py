"""Convert the supplied W1L2 background estimate to GBA unsigned 8-bit PCM."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "music/w1l2_separation/music_background_trial.flac"
OUTPUT = ROOT / "assets/w1l2_audio.pcm"
MANIFEST = ROOT / "assets/w1l2_audio_manifest.json"
RATE = 16384
START = 20.0
SOURCE_END = 136.60302734375
SAMPLES = 1910424


def convert():
    result = subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-i", str(SOURCE),
        "-ss", str(START), "-t", str(SOURCE_END - START),
        "-map", "0:a:0", "-ac", "1", "-ar", str(RATE),
        "-c:a", "pcm_u8", "-f", "u8", "pipe:1",
    ], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    data = result.stdout
    assert len(data) == SAMPLES, (len(data), SAMPLES)
    return data


def manifest(data):
    return (json.dumps({
        "source": "music/w1l2_separation/music_background_trial.flac",
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "source_start_seconds": START,
        "source_end_seconds": SOURCE_END,
        "sample_rate": RATE,
        "channels": 1,
        "encoding": "unsigned 8-bit PCM for GBA Direct Sound FIFO",
        "samples": len(data),
        "duration_seconds": len(data) / RATE,
        "method": "ffmpeg decodes the provided mono 16 kHz FLAC and converts the gameplay portion to unsigned 8-bit PCM",
        "integrated_in_rom": True,
        "limits": [
            "the source is a recurring-background separation estimate, not a clean isolated music stem",
            "audio is the 20–136.603 s portion of the W1L2 reference video",
            "isolated event residuals are not yet identified or mapped to gameplay actions",
        ],
    }, indent=2) + "\n").encode()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = convert()
    report = manifest(data)
    if args.check:
        assert OUTPUT.read_bytes() == data
        assert MANIFEST.read_bytes() == report
    else:
        OUTPUT.write_bytes(data)
        MANIFEST.write_bytes(report)
    print(f"PASS W1L2 audio: {len(data)} samples at {RATE} Hz from the supplied 20–136.603s background estimate")


if __name__ == "__main__":
    main()
