# v0.159: Original grounded landing animation (native GBA work in progress)

The supplied Mountain Tops and Marine Village gameplay shows two 30 fps source frames of the original grounded landing pose before normal movement resumes. This milestone restores four actual native display refreshes at the existing physical contacts, not an idle placeholder: stationary and direction-held jumps, moving board and boat, and immediate second jump. Existing source-measured visual deck roots (+7 Mountain board and +9 Marine boat) and game physics are unchanged. The Marine lower source quadrants are merged losslessly into one hardware rectangle; indexed colors, silhouette and root are exact, and the previous renderer planning deadline failure is fixed.

![Ten actual native mGBA grounded and moving-carrier captures](v159-native-landing-contact.png)

All six new controller-driven tests verify the ten actual native captures and 715 exact palette pixels each. The 1,754 matched historical native images include 197 intentional landing/stride substitutions (186,830 exact projected pixels including 129 source skull overlaps, no unrelated changes); all other captures, the 202 Bayou chain images and all 22 Mountain Tops saved handoffs are exact. No music, scenery or physical collision changes. The overall game remains work in progress.
