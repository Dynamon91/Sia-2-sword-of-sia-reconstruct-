# Pirate Ships: first galleon (v0.167 WIP)

![Actual native mGBA captures, nearest-neighbor enlargement](native-galleon-montage.png)

This milestone extends the playable GBA source reconstruction from the first two rowboats to the galleon raft and upper deck. It is not a complete level or a recovered original ROM.

- Actual native input verifies four successful pirate encounters, one additional real wound, two collected gems, raft landing, ladder ascent and reverse descent, red/black pirate defeat and prone animation, a cold upper-deck checkpoint and persistence of previous progress.
- Independently registered source footage: 36,207 opaque near-galleon pixels and 6,308 opaque distant wreck pixels, with 63 masked source witness frames. The original source rope/bow motif is reused only from clean matched footage. Some permanently occluded art and remaining animation polish are WIP.
- All 164 previously used background palette slots remain exact; 92 unused slots supply the new footage-derived colors. Island and wreck have source-fitted separate parallax. No external soundtrack or recreated music was added.
- Existing near-span direct addressing recovers 49,560 bytes; far-renderer timing regressions from alternative packing were rejected. Native cartridge remains 33,551,576 bytes / 2,856 bytes remaining.
- ROM SHA-256 93ca9f402c3297a83c6cbd8aa92ce6cf38c2381a414c82fd83db87a047bf7006.
- Next: additional lossless storage recovery and the actual bowsprit crossing, following boats, raft, barrels, beach and further source-proven sections. Physical hardware and full game completion remain pending.

The image shows real mGBA program output, not a mockup or video replay. The code, source asset tests, save tests and 25 native screenshot digests are part of the repository restoration/validation workflow.
