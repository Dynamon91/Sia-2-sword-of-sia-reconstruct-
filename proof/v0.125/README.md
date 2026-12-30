# v0.125 — Source rising kick and lossless space recovery (WIP)

The Village Chief now follows the diagonal sweep with the original high
rising kick from supplied gameplay frame 896 when Sia is airborne, then
returns to the grounded recovery pose. This is a separate source cel with
the actual white arc and planted foot. It retains 1,851 source RGB555
pixels; the original collision window is unchanged, so a successful
jump still avoids damage. The native controller test verifies the
sequence, successful evade and both facings (832 and 679 unobscured
pixels exactly matching the retained source art).

| Chief facing left | Chief facing right |
| --- | --- |
| ![Native left rising kick](rising-left.png) | ![Native right rising kick](rising-right.png) |

Actual 240×160 mGBA captures, not footage composited into a preview.

The two menu backgrounds and the source Continue screen plus its four
confirmation phases are now lossless indexed full-screen banks using
the existing native decoder. All seven decoded screens are exact.
27 independently recaptured menu/Continue shots match v0.124
byte-for-byte; the 10/9/8 countdown, four acceptance cels, source
audio, retry and cold saves remain playable. The complete transition
is slightly quicker (13 refreshes in the tested route) because decoding
replaces a slow patch, while the verified countdown interval is unchanged.
The cartridge now has 140,792 bytes available (137,656 net recovered after
including the new kick). Substantial additional storage recovery and
further source attack/response refinement remain necessary.
