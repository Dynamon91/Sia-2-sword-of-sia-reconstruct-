# v0.71 actual native mGBA proof (work in progress)

The sheet contains genuine emulator frame captures from normal controller input, not source footage or concept art. From the previously earned cave save: source lower ladder, fixed deck, both moving boards, guard contact/defeat, independent archer arrow and defeat, world heart, reverse hang/pull, failed source return towards the spike rock, life debit, original Continue screen and restored statue. Full native test: `qa/test_mountain_v71_lower.py`. Source wall occlusions and fog/motion timing are fitted. Physical GBA hardware not verified.

Native lower-route QA: 988 grounded contacts, 2,955 emulator frames, 993,012 native mixed audio samples (RMS 1,194), gameplay event requests gem/hit/landing/sword 1/5/4/3. ROM SHA-256 `02ed8acd7b9c16e53dda4055f46b72ec8f09fcaff000a09cb6ee8e48b6402990`; earned save SHA-256 `edc0cc2b2aa5a9581d2af4be62a4fac463634f448530d998bdb438d0ad4e98ea`. Legacy packed renderer uses a single disjoint near/far span pass, preserving native frame budget for earlier airborne encounters.

![Actual native mGBA proof](Lady-Sia-2-v0.71-mGBA-proof.png)
