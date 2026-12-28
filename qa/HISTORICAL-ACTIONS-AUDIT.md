# Historical GitHub Actions audit — v0.45

Audited all 66 failed workflow runs from the retired prototype (39 distinct commits), including each failed job log. The runs are preserved, not re-run or deleted to conceal failures. The tests below use the current packed reconstruction, not the old prototype. No runtime source, visual assets, soundtrack, or gameplay were changed.

## Failure groups and current verification

| Historical failure | Runs | Current verification |
|---|---:|---|
| Old scrolling-bank generator | 3 | All checksummed checkpoint parts restore; native scrolling, camera, bridge and Bayou tests. |
| Old build or test compile error | 2 | Current ARM build and current native test harness (obsolete files no longer used). |
| Old lever asset manifest | 3 | Current asset hashes restore; real lever, gate and reverse-crawl tests. |
| Intro presentation/pixels | 38 | Full 3,226-source-index intro audit, 6,423 actual mGBA refreshes, max RGB MAE 1.343, no late frames or mismatches; ten supplied-audio alignment samples. |
| Crawl/scroll rendering | 4 | Current source-backed bridge, crawl poses, guard and backtracking tests; screenshots inspected. |
| IWRAM overflow | 9 | Linker bound, build map: IWRAM end 0x03005fb8, 3,144 bytes before required stack margin limit 0x03006c00. |
| Loading transition | 4 | Native actual source loading graphic RGB MAE 0.0131; 172 observed refreshes, input/audio state checked. |
| Lever collision/progression | 2 | Thorns block before lever; activate, crawl, reverse, foes and cold state; summit gate and 1,679 contact checks. |
| Settings/other | 1 | Menu audio/mute, skip flag, three files, overwrite confirmation, full cold restart. |

The packed source assets do not prove unknown/occluded original pixels. These tests establish current native playback and game behavior; physical hardware remains untested. The historical failures are not asserted to be retrospectively passing.

## All historical failed runs

| Run | Commit | Failure |
|---|---|---|
| [51801540519](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/51801540519) | `c75359d303cd` | Old scrolling-bank generator |
| [50252364243](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/50252364243) | `4090e65617e2` | Old scrolling-bank generator |
| [50053175838](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/50053175838) | `b6011f652d43` | Old scrolling-bank generator |
| [49231646099](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/49231646099) | `a53e64b7c34f` | Old build or test compile error |
| [45006010059](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/45006010059) | `f65a5198f309` | Old lever asset manifest |
| [43722112555](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43722112555) | `e828119ea1bd` | Intro presentation/pixels |
| [43722107470](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43722107470) | `e828119ea1bd` | Intro presentation/pixels |
| [43709490239](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43709490239) | `292eb6d4715c` | Crawl/scroll rendering |
| [43709485044](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43709485044) | `292eb6d4715c` | Crawl/scroll rendering |
| [43709115415](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43709115415) | `a1bafbdcfc8c` | Crawl/scroll rendering |
| [43709109573](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43709109573) | `a1bafbdcfc8c` | Crawl/scroll rendering |
| [43708864127](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43708864127) | `e75cbfcdcde2` | IWRAM overflow |
| [43708859317](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43708859317) | `e75cbfcdcde2` | IWRAM overflow |
| [43708645056](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43708645056) | `74bce77049c2` | IWRAM overflow |
| [43708640560](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43708640560) | `74bce77049c2` | IWRAM overflow |
| [43708178261](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43708178261) | `2a32b143fbc4` | IWRAM overflow |
| [43708174405](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43708174405) | `2a32b143fbc4` | IWRAM overflow |
| [43672553527](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43672553527) | `f30d10b82259` | Loading transition |
| [43672548006](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43672548006) | `f30d10b82259` | Loading transition |
| [43672257559](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43672257559) | `bff2a1816b0a` | Loading transition |
| [43672253965](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43672253965) | `bff2a1816b0a` | Loading transition |
| [43671895366](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671895366) | `4fe6da9b61bf` | Intro presentation/pixels |
| [43671890928](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671890928) | `4fe6da9b61bf` | Intro presentation/pixels |
| [43671879727](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671879727) | `775ac76386d2` | Intro presentation/pixels |
| [43671875306](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671875306) | `775ac76386d2` | Intro presentation/pixels |
| [43671559150](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671559150) | `91c0230520bb` | Intro presentation/pixels |
| [43671556399](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671556399) | `91c0230520bb` | Intro presentation/pixels |
| [43671554692](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671554692) | `51884c04b1f7` | Intro presentation/pixels |
| [43671234635](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671234635) | `49c641ffa8bb` | Intro presentation/pixels |
| [43671232638](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671232638) | `49c641ffa8bb` | Intro presentation/pixels |
| [43671229914](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43671229914) | `555bbb218800` | Intro presentation/pixels |
| [43670865730](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43670865730) | `a460fb7ae84e` | Intro presentation/pixels |
| [43670861079](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43670861079) | `a460fb7ae84e` | Intro presentation/pixels |
| [43670512679](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43670512679) | `f7d08902d376` | Intro presentation/pixels |
| [43670507534](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43670507534) | `f7d08902d376` | Intro presentation/pixels |
| [43669997239](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669997239) | `3ab3c80121e6` | Intro presentation/pixels |
| [43669994384](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669994384) | `3ab3c80121e6` | Intro presentation/pixels |
| [43669730617](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669730617) | `40b272a50e3c` | IWRAM overflow |
| [43669728535](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669728535) | `40b272a50e3c` | IWRAM overflow |
| [43669726470](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669726470) | `89b7cfaf673a` | IWRAM overflow |
| [43669458739](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669458739) | `5737fb7fb2b3` | Intro presentation/pixels |
| [43669454279](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669454279) | `5737fb7fb2b3` | Intro presentation/pixels |
| [43669165713](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669165713) | `d50715373a50` | Intro presentation/pixels |
| [43669161428](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669161428) | `d50715373a50` | Intro presentation/pixels |
| [43669088853](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669088853) | `373d753359b2` | Intro presentation/pixels |
| [43669085121](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43669085121) | `373d753359b2` | Intro presentation/pixels |
| [43668889859](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668889859) | `ba7a33957ca9` | Intro presentation/pixels |
| [43668885934](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668885934) | `ba7a33957ca9` | Intro presentation/pixels |
| [43668870981](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668870981) | `9d7bdd475b96` | Intro presentation/pixels |
| [43668866434](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668866434) | `9d7bdd475b96` | Intro presentation/pixels |
| [43668534989](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668534989) | `18419f81127d` | Intro presentation/pixels |
| [43668530418](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668530418) | `18419f81127d` | Intro presentation/pixels |
| [43668194837](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668194837) | `900bd1317b97` | Intro presentation/pixels |
| [43668189302](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43668189302) | `900bd1317b97` | Intro presentation/pixels |
| [43667604547](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43667604547) | `abae8163c9e4` | Intro presentation/pixels |
| [43667600008](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43667600008) | `abae8163c9e4` | Intro presentation/pixels |
| [43667316248](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43667316248) | `7a654cc67c2e` | Intro presentation/pixels |
| [43667311617](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43667311617) | `7a654cc67c2e` | Intro presentation/pixels |
| [43666997314](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43666997314) | `0f8436d300c3` | Intro presentation/pixels |
| [43666991460](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43666991460) | `0f8436d300c3` | Intro presentation/pixels |
| [42625561419](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/42625561419) | `dc7e77b965d0` | Old lever asset manifest |
| [42625551097](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/42625551097) | `dc7e77b965d0` | Old lever asset manifest |
| [42527586653](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/42527586653) | `eadca9a15edb` | Old build or test compile error |
| [42526268024](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/42526268024) | `173954034519` | Lever collision/progression |
| [42525644059](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/42525644059) | `01b9fa87c654` | Lever collision/progression |
| [41238261436](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/41238261436) | `f3ce565e4584` | Settings/other |
