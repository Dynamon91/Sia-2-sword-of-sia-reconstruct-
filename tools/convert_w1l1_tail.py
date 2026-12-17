"""Build the video-derived, actor-free final W1L1 gameplay views."""
from pathlib import Path
import argparse, hashlib, io, json, zipfile
import numpy as np
from PIL import Image, ImageDraw
from convert_bridge_run import quantize
from convert_continuation_background import png, write
from convert_checkpoint_island import ARCHIVE, VIDEO_SHA256

ROOT = Path(__file__).resolve().parents[1]
FRAMES = ROOT / "reference/w1l1/frame_index.json"


def smooth_mask(image, mask):
    """Harmonic fill of small overlays from the surrounding captured pixels."""
    work = image.astype(np.float32)
    known = ~mask
    # Initialize each missing pixel from its nearest observed neighbour. The
    # relaxation then follows nearby sky, rock, or wood without blurring the
    # rest of the original capture.
    from scipy.ndimage import distance_transform_edt
    _, nearest = distance_transform_edt(mask, return_indices=True)
    work[mask] = work[tuple(axis[mask] for axis in nearest)]
    for iteration in range(2500):
        padded = np.pad(work, ((1, 1), (1, 1), (0, 0)), mode="edge")
        average = (padded[:-2, 1:-1] + padded[2:, 1:-1] +
                   padded[1:-1, :-2] + padded[1:-1, 2:]) / 4
        delta = float(np.max(np.abs(work[mask] - average[mask])))
        work[mask] = average[mask]
        if delta < 0.02:
            break
    else:
        raise ValueError("background repair did not converge")
    result = image.copy()
    result[mask] = np.rint(work[mask]).clip(0, 255).astype(np.uint8)
    return result, iteration + 1


def compose():
    index = json.loads(FRAMES.read_text())
    by_time = {row["requested_video_seconds"]: row for row in index["frames"]}
    header = (ROOT / "assets/continuation_palette.bin").read_bytes()
    assert len(header) == 512
    jobs = {
        "tail_cave": {
            "seconds": 214,
            "holes": [(0, 0, 240, 14), (204, 14, 240, 36), (84, 59, 120, 110), (145, 52, 188, 109)],
            "limits": ["actor overlap with the cave floor is inpainted", "the unseen cave exit is estimated"],
        },
        "tail_bridge": {
            "seconds": 224,
            "holes": [(0, 0, 240, 14), (204, 14, 240, 36), (105, 73, 139, 121)],
            "limits": ["Sia is removed from the timber bridge", "the ladder under Sia is restored from the second recorded ladder"],
        },
        "tail_ledge": {
            "seconds": 294,
            "holes": [(0, 0, 240, 14), (96, 14, 153, 33), (204, 14, 240, 36), (129, 36, 147, 56), (131, 61, 163, 109)],
            "limits": ["camera transition from the bridge is estimated", "the gem is removed from the ladder and its rung repair is interpolated", "collision bounds follow the visible island tops"],
        },
        "tail_float": {
            "seconds": 314,
            "holes": [(0, 0, 240, 14), (0, 14, 46, 42), (194, 14, 240, 49), (55, 15, 96, 66), (109, 37, 127, 54)],
            "limits": ["camera transition from the ledge is estimated", "both floating platform foot anchors are estimated from the captured tops"],
        },
        "tail_sacks": {
            "seconds": 339,
            "holes": [(0, 0, 240, 14), (72, 14, 180, 44), (204, 14, 240, 36), (70, 55, 107, 105)],
            "limits": ["camera transition from the floating ledge is estimated", "hanging sacks remain captured scenery; hit boxes use the visible lower bags"],
        },
        "tail_portal": {
            "seconds": 364,
            "holes": [(0, 0, 240, 14), (204, 14, 240, 36), (46, 14, 138, 58), (103, 53, 134, 104), (17, 112, 48, 157)],
            "limits": ["the gate is reconstructed from the visible bright pixels behind Sia", "the final fight platform and portal collision are estimates", "the captured flying enemy is removed"],
        },
    }
    outputs = {}
    reports = []
    with zipfile.ZipFile(ARCHIVE) as archive:
        for name, job in jobs.items():
            row = by_time[job["seconds"]]
            raw = archive.read("w1l1/" + row["file"])
            original = np.asarray(Image.open(io.BytesIO(raw)).convert("RGB"))
            assert original.shape == (160, 240, 3)
            image = original.copy()
            mask = np.zeros((160, 240), dtype=bool)
            for x0, y0, x1, y1 in job["holes"]:
                mask[y0:y1, x0:x1] = True

            # A row from the captured sky replaces the recording banner. The
            # wide header band is then gently filled so it does not read as a
            # black strip in game.
            image[:14] = original[14]
            image, iterations = smooth_mask(image, mask)
            changed = mask.copy()

            if name == "tail_bridge":
                # Both ladders are the same captured construction. Restore
                # the lower rungs behind the removed actor from the clear one.
                image[104:160, 105:132] = original[104:160, 201:228]
                changed[104:160, 105:132] = True
            elif name == "tail_ledge":
                # The captured emerald overlaps two ladder rungs. Extend their
                # repeated pixel pattern through the repaired hole so a
                # collected gem does not leave a broken ladder behind.
                image[40:44, 129:147] = original[34:38, 129:147]
                image[48:52, 129:147] = original[57:61, 129:147]
                changed[40:44, 129:147] = True
                changed[48:52, 129:147] = True
            elif name == "tail_float":
                # The upper rock ledge continues behind Sia. Copy a narrow
                # section from its clear left side across the hidden edge.
                image[48:65, 54:66] = original[48:65, 42:54]
                changed[48:65, 54:66] = True
            elif name == "tail_sacks":
                # The captured platform edge continues behind the removed
                # sprite. Its neighboring unobscured pixels provide the local
                # stone-and-grass texture.
                image[99:116, 70:107] = original[99:116, 112:149]
                for y in range(99, 116):
                    start = image[y, 106].astype(np.float32)
                    stop = original[y, 107].astype(np.float32)
                    for x in range(103, 107):
                        alpha = (x - 102) / 5
                        image[y, x] = np.rint(start * (1 - alpha) + stop * alpha).astype(np.uint8)
                changed[99:116, 70:107] = True
            elif name == "tail_portal":
                # Keep the visible white core of the gate that Sia overlaps.
                region = original[53:104, 120:140]
                bright = np.min(region, axis=2) > 168
                image[53:104, 120:140][bright] = region[bright]
                changed[53:104, 120:140] |= bright

            # All unsampled pixels retain their captured RGB values.
            assert np.array_equal(image[~changed], original[~changed])
            binary, preview = quantize(image, mask, header)
            outputs[f"{name}_background.bin"] = binary
            outputs[f"{name}_background.png"] = png(Image.fromarray(image))
            outputs[f"{name}_preview.png"] = png(preview.resize((720, 480), Image.Resampling.NEAREST))
            reports.append({
                "name": name,
                "source_seconds": job["seconds"],
                "source_frame": f"reference/w1l1_reference.zip:w1l1/{row['file']}",
                "source_frame_sha256": hashlib.sha256(raw).hexdigest(),
                "source_video_sha256": VIDEO_SHA256,
                "source_archive_sha256": hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
                "size": [240, 160],
                "palette_sha256": hashlib.sha256(header).hexdigest(),
                "geometry": "provisional",
                "removed": ["recording banner/logo", "captured HUD where present", "recorded Sia"] + (["recorded cave guard"] if name == "tail_cave" else ["recorded flying enemy"] if name == "tail_portal" else []),
                "changed_pixels": int(changed.sum()),
                "observed_pixels_preserved": int((~changed).sum()),
                "repair_iterations": iterations,
                "limits": job["limits"],
            })
    outputs["w1l1_tail_manifest.json"] = (json.dumps({
        "reference_video": "W1L1",
        "integrated_in_rom": True,
        "views": reports,
        "limits": ["all intermediate camera cuts between sampled frames are estimated"],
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
    print("PASS W1L1 tail: six reproducible actor-free views from the supplied video")


if __name__ == "__main__":
    main()
