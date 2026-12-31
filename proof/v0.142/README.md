# v0.142 — two airborne kicks in one jump (work in progress)

The supplied Village Chief footage includes an extended kick (F966–968), the tucked airborne pose (F969–971), and another same-facing kick (F972–977). The footage does not reveal the original controller input, so this reconstruction fits a fresh B press during the late phase of the first airborne kick. It accepts one additional same-facing kick, with a tucked transition. Holding B cannot repeat it, and each actual contact retains the existing immunity, hit count and audio rules. The source sprite cels and airborne physics are unchanged. The two native attack poses use actual source RGB555 pixels matched by the emulator callback, not generative artwork.

| First kick (actual hit) | Second kick (actual hit) |
|---|---|
| ![First actual hit](boss-v142-contact-first.png) | ![Second actual hit](boss-v142-contact-second.png) |

| First kick | Tuck | Second kick |
|---|---|---|
| ![Right first](boss-v142-right-kick1.png) | ![Right tuck](boss-v142-right-tuck2.png) | ![Right second](boss-v142-right-kick2.png) |
| ![Left first](boss-v142-left-kick1.png) | ![Left tuck](boss-v142-left-tuck2.png) | ![Left second](boss-v142-left-kick2.png) |

Both facings and real misses confirmed by normal controller input; source-colored impact flash on the second genuine contact matches 183/183 visible pixels. The two real contact events are separated by the 18-refresh old immunity; the follow-up does not bypass immunity or conjure a hit. No ground spin teleported into landing. All earlier boss native test routes remain unchanged.

Native GBA build, 33,545,760 bytes unpadded; 8,672 bytes of headroom. SHA-256 `5426f4ebf0a403f2ba2eda0e3b6b2920bfee224b26ad8a88b7de6a5e69c35b38`. Physical hardware testing unconfirmed.
