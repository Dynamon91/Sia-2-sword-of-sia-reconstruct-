"""Convert the sampled 70–134 second W1L2 scenes and enemy cutouts."""
from pathlib import Path
import argparse
import hashlib
import io
import json
import zipfile

import numpy as np
from PIL import Image

from convert_bridge_run import quantize
from convert_continuation_background import png, write
from convert_w1l2_opening import extract, shape_mask, smooth_mask
from repair_sprite_edges import indexed

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "reference/w1l2_reference_audio.zip"


def sprite(source, crop, polygon, header):
    image = Image.fromarray(source).crop(crop).convert("RGBA")
    from PIL import ImageDraw
    alpha = Image.new("L", image.size)
    ImageDraw.Draw(alpha).polygon(polygon, fill=255)
    image.putalpha(alpha)
    raw = indexed(image, header)
    raw[np.asarray(alpha) == 0] = 0
    return raw.tobytes(), png(image)


def compose():
    archive_bytes = ARCHIVE.read_bytes()
    digest = hashlib.sha256(archive_bytes).hexdigest()
    header = (ROOT / "assets/continuation_palette.bin").read_bytes()
    assert len(header) == 512
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        frames = {second: extract(archive, second)
                  for second in (70, 90, 100, 110, 120, 130)}

    jobs = {
        "swamp": {
            "second": 90,
            "boxes": [(0, 0, 240, 14), (204, 14, 240, 43), (91, 14, 146, 45),
                      (0, 132, 88, 160), (211, 130, 240, 160)],
            "polygons": [[(149, 97), (160, 97), (168, 103), (173, 101),
                          (185, 103), (192, 109), (198, 111), (206, 115),
                          (212, 122), (212, 130), (208, 137), (208, 145),
                          (199, 151), (186, 151), (180, 148), (168, 151),
                          (158, 148), (153, 143), (149, 137), (144, 133),
                          (143, 126), (146, 118), (141, 113), (144, 107)]],
            "removed": ["recording banner and portrait", "captured Sia", "emerald counter", "swamp creature and heart HUD"],
            "limits": ["path pixels behind the creature are extended from the adjacent recorded cobbles", "enemy patrol and walk plane are estimates"],
        },
        "islands": {
            "second": 100,
            "boxes": [(0, 0, 240, 14), (204, 14, 240, 42), (170, 103, 197, 130),
                      (222, 84, 240, 111), (60, 14, 111, 44)],
            "polygons": [[(94, 100), (101, 94), (112, 96), (121, 102),
                          (133, 103), (143, 111), (150, 122), (151, 132),
                          (145, 141), (134, 145), (117, 143), (104, 139),
                          (96, 132), (94, 122), (98, 113)],
                         [(142, 20), (146, 15), (154, 15), (159, 17),
                          (164, 14), (172, 15), (178, 18), (184, 19),
                          (189, 24), (191, 28), (188, 32), (193, 35),
                          (188, 40), (191, 44), (184, 48), (181, 53),
                          (175, 55), (169, 59), (161, 57), (155, 59),
                          (149, 55), (145, 50), (143, 46), (139, 43),
                          (141, 37), (137, 32), (141, 27)],
                         ],
            "removed": ["recording banner and portrait", "captured Sia", "emerald and heart HUD", "flying creature"],
            "limits": ["island walk surfaces are estimated from the visible rocks"],
        },
        "hut": {
            "second": 110,
            "boxes": [(0, 0, 240, 14), (204, 14, 240, 42), (139, 84, 162, 110),
                      (0, 122, 46, 160), (18, 14, 63, 43),
                      (61, 96, 111, 145), (47, 105, 82, 144),
                      (190, 97, 230, 151)],
            "polygons": [],
            "removed": ["recording banner and portrait", "captured Sia", "hut-side character and gem", "health emblem and flying creature"],
            "limits": ["hut guard is a hand-masked single pose; its patrol and collision are provisional"],
        },
        "pads": {
            "second": 120,
            "boxes": [(0, 0, 240, 14), (204, 14, 240, 42), (91, 14, 145, 48),
                      (0, 14, 36, 44), (54, 105, 99, 155)],
            "polygons": [],
            "removed": ["recording banner and portrait", "captured Sia", "gem counter", "flying creature"],
            "limits": ["the safe areas on the water surface are estimated"],
        },
        "boss": {
            "second": 130,
            "boxes": [(0, 0, 240, 14), (204, 14, 240, 42), (91, 85, 118, 111),
                      (15, 14, 66, 47), (209, 130, 240, 160)],
            "polygons": [[(63, 111), (70, 101), (83, 98), (96, 103), (104, 96),
                          (119, 100), (128, 108), (140, 108), (148, 118),
                          (143, 129), (148, 137), (141, 146), (128, 148),
                          (121, 145), (113, 150), (94, 148), (84, 144),
                          (76, 146), (68, 139), (71, 128), (62, 122)]],
            "removed": ["recording banner and portrait", "captured boss and hit flash", "health emblem"],
            "limits": ["the cage and hit timing are not interactive"],
        },
    }
    outputs = {}
    reports = []
    for name, job in jobs.items():
        original = frames[job["second"]]
        image = original.copy()
        mask = shape_mask(job["boxes"], job["polygons"])
        image[:14] = original[14]
        image, iterations = smooth_mask(image, mask)
        if name == "swamp":
            # The two nearby frames show the same horizontal timber path with
            # the creature at different positions. Tile only the occluded walk plane.
            tile = frames[70][140:156, 0:44]
            for x in range(137, 216):
                image[140:156, x] = tile[:, (x - 137) % tile.shape[1]]
        binary, preview = quantize(image, mask, header)
        outputs[f"w1l2_{name}_background.bin"] = binary
        outputs[f"w1l2_{name}_background.png"] = png(Image.fromarray(image))
        outputs[f"w1l2_{name}_background_preview.png"] = png(
            preview.resize((720, 480), Image.Resampling.NEAREST))
        reports.append({
            "name": name, "source_seconds": job["second"],
            "source_frame": f"reference/w1l2/frames/{job['second'] // 10:03}.png",
            "source_video_sha256": "38d3b030e7e25a923558bba7095551fc310a9db13d543aa7026f3547daa667fa",
            "archive_sha256": digest, "palette_sha256": hashlib.sha256(header).hexdigest(),
            "size": [240, 160], "geometry": "provisional", "removed": job["removed"],
            "repaired_pixels": int(mask.sum()), "repair_iterations": iterations,
            "limits": job["limits"],
        })

    boss_bin, boss_png = sprite(frames[90], (139, 95, 215, 151),
        [(10, 7), (20, 2), (29, 6), (34, 8), (42, 7), (51, 11),
         (58, 14), (65, 20), (72, 25), (74, 31), (70, 36), (70, 44),
         (62, 51), (49, 54), (39, 51), (29, 55), (19, 52), (13, 47),
         (9, 41), (4, 37), (5, 29), (2, 24), (5, 17)], header)
    guard_bin, guard_png = sprite(frames[110], (183, 70, 231, 134),
        [(16, 5), (23, 7), (27, 12), (28, 19), (36, 22), (42, 27),
         (43, 34), (39, 39), (35, 40), (33, 47), (31, 56), (27, 61),
         (22, 60), (18, 56), (13, 56), (9, 52), (7, 45), (3, 39),
         (4, 31), (7, 25), (10, 21), (10, 14)], header)
    outputs["w1l2_swamp_sprite.bin"] = boss_bin
    outputs["w1l2_swamp_sprite.png"] = boss_png
    outputs["w1l2_hut_guard.bin"] = guard_bin
    outputs["w1l2_hut_guard.png"] = guard_png
    reports.extend([
        {"name": "swamp creature", "source_seconds": 70,
         "source_frame": "reference/w1l2/frames/007.png", "size": [80, 56],
         "anchor": [40, 56], "method": "hand-masked frame extraction", "geometry": "provisional",
         "limits": ["single extracted pose; animation is not recovered"]},
        {"name": "hut guard", "source_seconds": 110,
         "source_frame": "reference/w1l2/frames/011.png", "size": [48, 64],
         "anchor": [24, 64], "method": "hand-masked frame extraction", "geometry": "provisional",
         "limits": ["single extracted pose; animation is not recovered"]},
    ])
    outputs["w1l2_late_manifest.json"] = (json.dumps({
        "reference_video": "W1L2", "integrated_in_rom": True, "views": reports,
        "limits": ["selected sampled scenes from 90–134s are integrated; the 70s frame supplies a single enemy pose", "transitions, walk surfaces and enemy timing are estimates"],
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
                assert Image.open(path).convert("RGBA").tobytes() == Image.open(io.BytesIO(data)).convert("RGBA").tobytes(), name
            else:
                assert path.read_bytes() == data, name
        else:
            write(path, data)
    print("PASS W1L2 continuation: actor-free sampled swamp, islands, hut, pads and boss views; provisional route geometry")


if __name__ == "__main__":
    main()
