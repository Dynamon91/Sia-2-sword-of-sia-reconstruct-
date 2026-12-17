"""Prepare a playable view from the supplied 199-second W1L1 exposure.

The video banner, HUD, Sia, and the recorded guard are excluded. Sky beneath
the actor is interpolated from the visible sky. The small area under the guard
uses the captured island edge as a donor and is marked as an estimate.
"""
from pathlib import Path
import argparse, hashlib, io, json, zipfile
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation
from convert_bridge_run import sky_fill, quantize
from convert_continuation_background import png, write
from repair_sprite_edges import indexed
from convert_bridge_run import ROOT

VIDEO_SHA256 = "7773b43f66bb03375dc18d33e9d6bcbb57a9e7869f5afe7cc1824228ddf06d51"
ARCHIVE = ROOT / "reference/w1l1_reference.zip"

def compose():
    index = json.loads((ROOT / "reference/w1l1/frame_index.json").read_text())
    frame = next(row for row in index["frames"] if row["requested_video_seconds"] == 199)
    assert frame["file"] == "frames/029.png"
    with zipfile.ZipFile(ARCHIVE) as archive:
        raw = archive.read("w1l1/" + frame["file"])
    original = np.asarray(Image.open(io.BytesIO(raw)).convert("RGB"))
    assert original.shape == (160, 240, 3)
    a = original.copy()
    holes = np.zeros((160, 240), dtype=bool)
    holes[:14] = True                         # recording title and logo
    holes[13:49, 91:147] = True              # recorded gem counter
    holes[13:45, 192:240] = True             # captured life display/avatar
    holes[56:108, 54:87] = True              # airborne Sia and sword
    holes[78:160, 182:214] = True            # guard, rendered as a game actor
    heart_region = original[136:160, 212:240]
    hr, hg, hb = heart_region.astype(np.int16).transpose(2, 0, 1)
    heart_core = (hr > 145) & (hr > hg * 1.3) & (hr > hb * 1.2)
    heart_mask = binary_dilation(heart_core, iterations=2)
    assert 150 < heart_core.sum() < 400
    holes[136:160, 212:240] |= heart_mask
    header = (ROOT / "assets/continuation_palette.bin").read_bytes()
    iterations = sky_fill(a, holes, (143, 159), 151)
    # The guard covers the lower edge of the right island. Reuse an unobscured
    # section of the same captured island texture, shifted to its lower ledge.
    donor = original[144:160, 30:64]
    assert donor.shape == (16, 34, 3)
    island_edge = np.asarray(Image.fromarray(donor).resize((32, 21), Image.Resampling.NEAREST))
    a[139:160, 182:214] = island_edge
    changed = holes.copy()
    changed[139:160, 182:214] = True
    assert np.array_equal(a[~changed], original[~changed])
    binary, preview = quantize(a, holes, header)
    heart_rgba = np.dstack((heart_region, heart_mask.astype(np.uint8) * 255))
    heart_png = Image.fromarray(heart_rgba)
    heart_indices = indexed(heart_png, header)
    report = {
        "source_video_sha256": VIDEO_SHA256,
        "source_archive_sha256": hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
        "source_seconds": 199,
        "source_frame": "reference/w1l1_reference.zip:w1l1/frames/029.png",
        "source_frame_sha256": hashlib.sha256(raw).hexdigest(),
        "viewport_origin": [-864, 360],
        "playable_view_origin": [-709, 360],
        "geometry": "provisional",
        "changed_pixels": int(changed.sum()),
        "observed_pixels_preserved": int((~changed).sum()),
        "sky_fill_iterations": iterations,
        "estimated_region": [182, 139, 214, 160],
        "donor_region": [30, 144, 64, 160],
        "estimated_donor_pixels": int(island_edge.shape[0] * island_edge.shape[1]),
        "removed": ["recording banner/logo", "captured HUD", "Sia and sword", "recorded guard"],
        "limits": ["194-to-199 transition is inferred", "collision surfaces and camera origin are provisional", "the small platform behind the recorded guard uses resized visible island texture"]
    }
    outputs = {
        "checkpoint_island_background.bin": binary,
        "checkpoint_island_background.png": png(Image.fromarray(a)),
        "checkpoint_island_background_preview.png": png(preview.resize((720, 480), Image.Resampling.NEAREST)),
        "checkpoint_heart.png": png(heart_png),
        "checkpoint_heart.bin": heart_indices.tobytes(),
        "checkpoint_island_manifest.json": (json.dumps(report, indent=2) + "\n").encode()
    }
    return outputs

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    for name, data in compose().items():
        path = ROOT / "assets" / name
        if args.check:
            assert path.read_bytes() == data, name
        else:
            write(path, data)
    print("PASS checkpoint island: actor-free 199-second background and source manifest")

if __name__ == "__main__":
    main()
