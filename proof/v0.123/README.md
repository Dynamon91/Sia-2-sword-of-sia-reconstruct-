# v0.123 — original-source boss audio (work in progress)

The Village Chief encounter and reward now play a repeating **contiguous
interval taken from the user-supplied original gameplay recording**.
No new composition, recreated melody, external music or isolated-stem
claim is involved. The source interval is from the post-fight reward
portion, avoiding combat weapon effects in the background clip. It may
still carry incidental source sounds from that recording.

The native signed 8-bit PCM interval is 353,316 samples at 16,384 Hz
(21.564697 seconds), from 50.562500–72.127197 seconds of the supplied
recording, with actual source continuation as its DMA guard. The observed
source recurrence correlation is 0.971997 at the seam (zero endpoint
sample jump). Playback is aligned to the approximate source phase of the
encounter; the original game's internal music data is not available.

On real damage, the existing actual source impact cue temporarily replaces
the background route, avoiding doubled music from the supplied mixed cue;
the shared native sample clock advances continuously. Music resumes at the
clock-derived phase. The loop is also serviced while source reward groups
are decoded. The original source transform/defeat cues and saved audio
option remain functional.

| Native music loop | After actual damage |
| --- | --- |
| ![Loop](wrap-native.png) | ![Damage](actual-impact.png) |
| **After actual player strike** | **Native saved mute** |
| ![Attack](attack-native.png) | ![Audio off](native-mute-setting.png) |

Actual 240×160 native mGBA captures, obtained with controller input.
Native callback correlation with the supplied recording was 0.981 before
the wrap, 0.980 after it, 0.973 after real impact cues, and 0.966 after a
reward-group decode crossed its loop boundary. The original impact cues
and final-strike cue are independently checked. Actual warm/cold mute
output is silent while the game still takes real damage. The prior source
art, progression, save data and timing regressions remain active.

Remaining work: further attack/collision/animation refinement, additional
source audio when available, and substantial cartridge space recovery
before reconstructing the later worlds. This is not a claim that the
original isolated soundtrack has been recovered.
