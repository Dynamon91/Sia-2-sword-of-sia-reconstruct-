# v0.75 — source-matched Level 3 sound and quiet music excerpt (WIP)

Actual mGBA captures, displayed at 2× native resolution. They show the normal controller path through the bird attack, actual damage, retreat, source sword guard and a player sword swing on the cleared board. The source video is not included.

The previous Level 3 mixed-recording loop included the bird attack. The new 65,948-sample, 4.025-second continuous excerpt comes from the supplied video while Sia stands on a moving lower cave lift (F7035–7156); no music has been recreated or fetched. The measured source waveform boundary correlation is 0.902. This remains a mixed excerpt, not the full isolated soundtrack.

The 2,624-sample sword cue is taken from a visible non-contact swing near source F4806–4811. The repeated waveform appears in 37 of 41 other selected slash-event windows, with multiple correlations of 0.94–0.99; the earlier source gem and checkpoint cues also match the new reference events. A bandpass and short gain/fade edit reduce mixed background in the sword cue. Earlier level cue banks are unchanged.

Native tests confirm one cue requested and started at the actual B button edge, 41,980 timer ticks remaining (2,624 samples × 16 ticks), no repeating cue while held, and no phantom health or save changes. Recorded native mixer output is non-silent. Source hit/landing/orb effects remain supported by earlier footage but have not all been independently isolated in Level 3.

ROM SHA-256 `72efd97089f599a5dcd0d4514107111eb253651b67a18bbca3aaf180fea207bd`. Physical GBA verification pending.

![Actual mGBA captures](Lady-Sia-2-v0.75-mGBA-proof.png)
