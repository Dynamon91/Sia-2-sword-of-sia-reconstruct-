"""Build three actor-free opening views from the sampled W1L2 video frames."""
from pathlib import Path
import argparse
import hashlib
import io
import json
import zipfile

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt

from convert_bridge_run import quantize
from convert_continuation_background import png, write

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "reference/w1l2_reference_audio.zip"
TIMES = {"forest": 20, "platform": 50, "rope": 60}


def smooth_mask(image, mask):
    work = image.astype(np.float32)
    _, nearest = distance_transform_edt(mask, return_indices=True)
    work[mask] = work[tuple(axis[mask] for axis in nearest)]
    for iteration in range(12000):
        padded = np.pad(work, ((1, 1), (1, 1), (0, 0)), mode="edge")
        average = (padded[:-2, 1:-1] + padded[2:, 1:-1] +
                   padded[1:-1, :-2] + padded[1:-1, 2:]) / 4
        delta = float(np.max(np.abs(work[mask] - average[mask])))
        work[mask] = average[mask]
        if delta < 0.05:
            break
    else:
        raise ValueError("background repair did not converge")
    result = image.copy()
    result[mask] = np.rint(work[mask]).clip(0, 255).astype(np.uint8)
    return result, iteration + 1


def rectangles(boxes):
    mask = np.zeros((160, 240), dtype=bool)
    for x0, y0, x1, y1 in boxes:
        mask[y0:y1, x0:x1] = True
    return mask


def shape_mask(boxes=(), polygons=()):
    image = Image.new("1", (240, 160), 0)
    draw = ImageDraw.Draw(image)
    for box in boxes:
        draw.rectangle(box, fill=1)
    for polygon in polygons:
        draw.polygon(polygon, fill=1)
    return np.asarray(image, dtype=bool).copy()


def extract(archive, second):
    index = json.loads(archive.read("reference/w1l2/index.json"))
    row = next(item for item in index["frames"] if item["video_seconds"] == second)
    image = np.asarray(Image.open(io.BytesIO(
        archive.read("reference/w1l2/" + row["file"]))).convert("RGB"))
    assert image.shape == (160, 240, 3)
    return image.copy()


def compose():
    archive_bytes = ARCHIVE.read_bytes()
    archive_hash = hashlib.sha256(archive_bytes).hexdigest()
    header = (ROOT / "assets/continuation_palette.bin").read_bytes()
    assert len(header) == 512
    reports = []
    outputs = {}
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        sources = {second: extract(archive, second) for second in (20, 30, 50, 60)}

    # 20s and 30s show the same forest clearing with Sia and the ground
    # creature in different positions. Use the clear donor pixels where both
    # captures expose the same location, then repair only the residual overlap.
    forest = sources[20].copy()
    forest_boxes = [
        (0, 0, 240, 14), (195, 14, 240, 45),
        (39, 38, 76, 77), (127, 14, 172, 51),
        (150, 47, 186, 91), (196, 86, 222, 114), (225, 78, 240, 118),
        (53, 102, 105, 154), (103, 95, 172, 154),
    ]
    donor_boxes = [
        (0, 0, 240, 14), (195, 14, 240, 45),
        (58, 69, 96, 114), (81, 91, 111, 134),
        (94, 9, 146, 52), (117, 97, 146, 127),
        (215, 128, 240, 160), (225, 78, 240, 118),
        (56, 96, 106, 154), (83, 107, 124, 151), (151, 97, 185, 154),
    ]
    forest_mask = shape_mask(forest_boxes, [
        [(57, 107), (65, 106), (78, 109), (87, 116), (94, 122), (88, 130),
         (94, 138), (89, 147), (82, 152), (69, 150), (61, 145), (57, 137),
         (60, 128), (53, 122)],
        [(109, 105), (119, 102), (130, 105), (138, 112), (149, 116), (156, 125),
         (150, 136), (147, 146), (137, 152), (119, 149), (111, 143), (113, 132),
         (106, 124)],
        [(83, 117), (91, 113), (98, 116), (108, 121), (117, 125),
         (118, 136), (109, 145), (97, 141), (89, 134)],
        [(139, 106), (145, 96), (153, 90), (161, 93), (168, 98),
         (166, 108), (158, 113), (150, 118)],
    ])
    donor_mask = shape_mask(donor_boxes, [
        [(59, 101), (66, 98), (80, 102), (90, 110), (97, 120), (92, 130),
         (99, 138), (92, 148), (83, 152), (69, 150), (61, 145), (57, 136),
         (61, 126), (56, 117)],
        [(153, 103), (162, 101), (169, 105), (174, 112), (181, 115), (183, 125),
         (180, 136), (178, 147), (170, 152), (160, 150), (154, 143), (157, 132),
         (151, 122)],
        [(83, 117), (92, 111), (101, 114), (111, 121), (120, 127),
         (119, 137), (110, 145), (98, 141), (90, 134)],
    ])
    # Replace the recording banner with the captured forest row below it.
    forest[:14] = sources[20][14]
    forest[forest_mask & ~donor_mask] = sources[30][forest_mask & ~donor_mask]
    residual = forest_mask & donor_mask
    forest, iterations = smooth_mask(forest, residual)
    # The lower path is a repeated captured cobble texture, partly hidden by
    # both actors. Extend a clean strip from its visible left edge so the walk
    # plane remains legible after actor removal.
    path_tile = sources[20][138:154, 12:52]
    for x in range(53, 172):
        forest[138:154, x] = path_tile[:, (x - 53) % path_tile.shape[1]]
    binary, preview = quantize(forest, forest_mask, header)
    outputs["w1l2_forest_background.bin"] = binary
    outputs["w1l2_forest_background.png"] = png(Image.fromarray(forest))
    outputs["w1l2_forest_background_preview.png"] = png(
        preview.resize((720, 480), Image.Resampling.NEAREST))
    reports.append({
        "name": "forest", "source_seconds": [20, 30],
        "source_frames": ["reference/w1l2/frames/002.png", "reference/w1l2/frames/003.png"],
        "source_video_sha256": "38d3b030e7e25a923558bba7095551fc310a9db13d543aa7026f3547daa667fa",
        "archive_sha256": archive_hash, "palette_sha256": hashlib.sha256(header).hexdigest(),
        "size": [240, 160], "geometry": "provisional",
        "removed": ["recording banner and portrait HUD", "captured Sia", "captured ground creature", "flying creatures and emerald"],
        "repaired_pixels": int(forest_mask.sum()), "shared_frame_repair_iterations": iterations,
        "limits": ["residual actor overlap is harmonically filled", "forest route and enemy placement are estimates"],
    })

    jobs = {
        "platform": {
            "source": 50,
            "boxes": [(0, 0, 240, 14), (204, 14, 240, 40),
                      (181, 60, 201, 84)],
            "polygons": [
                [(56, 60), (64, 59), (71, 62), (76, 69), (85, 69), (93, 74),
                 (96, 82), (90, 88), (89, 97), (83, 105), (68, 107), (59, 102),
                 (53, 96), (56, 88), (51, 82)],
                [(193, 66), (204, 64), (212, 68), (217, 75), (224, 78), (230, 87),
                 (235, 98), (231, 106), (220, 111), (207, 109), (198, 102),
                 (193, 93), (198, 84), (189, 78)],
            ],
            "removed": ["recording banner and portrait HUD", "captured Sia", "emerald", "tree creature"],
            "limits": ["platform and enemy collision volumes are provisional", "hidden tree pixels behind Sia and creature are filled"],
        },
        "rope": {
            "source": 60,
            "boxes": [(0, 0, 240, 14), (204, 14, 240, 40),
                      (93, 9, 146, 51), (58, 53, 98, 109)],
            "polygons": [[(62, 56), (69, 54), (80, 58), (85, 65), (92, 69),
                          (96, 79), (92, 87), (94, 96), (88, 105), (81, 109),
                          (72, 103), (69, 94), (63, 88), (65, 77), (59, 70)]],
            "removed": ["recording banner and portrait HUD", "captured Sia", "gem counter"],
            "limits": ["the timber walk plane is extended left from captured plank pixels for stage entry"],
        },
    }
    for name, job in jobs.items():
        original = sources[job["source"]]
        image = original.copy()
        mask = shape_mask(job["boxes"], job.get("polygons", []))
        image[:14] = original[14]
        image, iterations = smooth_mask(image, mask)
        if name == "platform":
            # Sia stands on this captured timber plank. Reuse its exposed
            # right end to restore the short section hidden behind her.
            tile = original[100:116, 100:124]
            for x in range(52, 101):
                image[100:116, x] = tile[:, (x - 52) % tile.shape[1]]
        if name == "rope":
            # The captured plank enters at x=82. Continue its own repeated
            # timber texture leftwards as a clearly recorded entry estimate.
            image[53:56, 58:99] = original[53:56, 58:99]
            image[108:125, 82:100] = image[108:125, 100:118]
            image[108:125, :82] = image[108:125, 82:164]
            mask[108:125, :82] = True
        binary, preview = quantize(image, mask, header)
        outputs[f"w1l2_{name}_background.bin"] = binary
        outputs[f"w1l2_{name}_background.png"] = png(Image.fromarray(image))
        outputs[f"w1l2_{name}_background_preview.png"] = png(
            preview.resize((720, 480), Image.Resampling.NEAREST))
        reports.append({
            "name": name, "source_seconds": job["source"],
            "source_frame": f"reference/w1l2/frames/{job['source'] // 10:03}.png",
            "source_video_sha256": "38d3b030e7e25a923558bba7095551fc310a9db13d543aa7026f3547daa667fa",
            "archive_sha256": archive_hash, "palette_sha256": hashlib.sha256(header).hexdigest(),
            "size": [240, 160], "geometry": "provisional", "removed": job["removed"],
            "repaired_pixels": int(mask.sum()), "repair_iterations": iterations,
            "limits": job["limits"],
        })

    outputs["w1l2_opening_manifest.json"] = (json.dumps({
        "reference_video": "W1L2", "integrated_in_rom": True,
        "views": reports,
        "limits": ["only the sampled 20–60s opening is playable", "camera joins between these captures are estimates"],
    }, indent=2) + "\n").encode()
    return outputs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, data in compose().items():
        path = ROOT / "assets" / name
        if args.check:
            if name.endswith(".png"):
                assert Image.open(path).convert("RGB").tobytes() == Image.open(io.BytesIO(data)).convert("RGB").tobytes(), name
            else:
                assert path.read_bytes() == data, name
        else:
            write(path, data)
    print("PASS W1L2 opening: three reproducible actor-free views from 20–60s reference frames; provisional joins and walk planes")


if __name__ == "__main__":
    main()
