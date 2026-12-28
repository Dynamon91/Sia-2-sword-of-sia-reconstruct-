# Native mGBA verification (v0.58 WIP)

All captures are actual framebuffer reads from the native GBA ROM, using real controller input and a save earned through previous native routes, not mockups. The source footage is kept private. The source board, rope and exterior art use frames F9770–9970; the right cliff is visible, but its gameplay is not implemented here.

- Moving deck: no-input carry for 346 game ticks through two direction reversals; exact world deck/foot contact and reverse jump.
- Actual independent heart and two green gems, 9 to 10 to 11, 4 to 5 HP. Actual zero-life tally and Game Over 11. Ordinary cold reload retains eleven gems at static safe anchor; real loss and Continue roll back to the checkpoint's own nine-gem snapshot. Interrupted cold loss produces the same saved bytes.
- New test: 639 grounded contacts, 1,984 emulator frames. No physical hardware test.
- ROM SHA256: 2f315a48394bdd7f419f17ad75750acde8f0e951e34eb939e7ec79a6f363fdff
- The original engine and hidden mechanics are not recovered. Board reversal is fitted. The next guard, jump to the right cliff, lower islands, earlier alternate bridge and Level 3 ending remain WIP.

![Actual native screenshots](Lady-Sia-2-v0.58-mGBA-proof.png)
