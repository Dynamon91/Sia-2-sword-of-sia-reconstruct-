# v0.72 actual native mGBA proof (work in progress)

These are genuine emulator frames captured from normal controller input, not footage or generated concept art. They show the same nest bird's ladder pursuit, moving-platform dive, actual health damage and original-style white hit flash; and the distinct source lower sword guard's walk, settling, prone and removal after defeat. The upper route can avoid the lower dive. Source-derived cels, fitted movement and no recording overlays.

Native proof: `qa/test_mountain_v72_pursuit.py`, exact linked visual/PCM ABI: `qa/audit_mountain_v72.py`. In the pursuit route, 401 grounded contacts, 793 native frames, 251,270 actual mixed audio sample values (RMS ~1,300), and native timer loop at 8.0503 seconds. Separate actual controller evasion and two-hit guard/settling/cold-persistence routes pass.

ROM SHA-256 `16f0a3af031a03ae40176a048106c82339b187ba894138824eae790cfda5c319`. Original footage is private. Physical hardware unverified; lower spatial fog and remaining final presentation audit still WIP.

![Actual native mGBA proof](Lady-Sia-2-v0.72-mGBA-proof.png)
