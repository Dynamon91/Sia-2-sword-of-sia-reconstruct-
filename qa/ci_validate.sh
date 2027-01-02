#!/usr/bin/env bash
# Validate the actual current reconstruction from a fresh checkout. No source
# recordings, external asset downloads, save-state shortcuts or skipped tests.
set -euo pipefail
cd "$(dirname "$0")/.."
export ARM_TOOLCHAIN="${ARM_TOOLCHAIN:-/usr/bin}"
export MGBA_LIBRETRO="${MGBA_LIBRETRO:-/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so}"
test -f "$MGBA_LIBRETRO"
# Host-side C audits are required, not optional. Fail before restoration if
# a native compiler is absent (ARM GCC is a separate toolchain).
command -v cc >/dev/null || { echo "ERROR: host C compiler (cc) is required" >&2; exit 1; }
cc --version
python3 -c 'import sys; sys.exit(bool(sys.flags.optimize))' || { echo "ERROR: Python assertions must be enabled for source restoration and QA" >&2; exit 1; }
ci_script_sha=$(sha256sum qa/ci_validate.sh)
python3 restore_assets.py --audit-baseline
printf '%s\n' "$ci_script_sha" | sha256sum --check

python3 qa/audit_mountain_v47.py
python3 qa/audit_mountain_v48.py
python3 qa/audit_mountain_v49.py
python3 qa/audit_mountain_v50.py
python3 qa/audit_mountain_v51.py
python3 qa/audit_mountain_v52.py
python3 qa/audit_mountain_v53.py
python3 qa/audit_mountain_v54.py
python3 qa/audit_mountain_v55.py
python3 qa/audit_mountain_v56.py
python3 qa/audit_mountain_v57.py
python3 qa/audit_mountain_v58.py
python3 qa/audit_mountain_v59.py
python3 qa/audit_mountain_v60.py
sh build.sh
python3 qa/audit_v78_pack.py
python3 qa/audit_marine_v79.py
python3 qa/audit_marine_v80.py
python3 qa/audit_visual_v81.py
python3 qa/audit_marine_v82.py
python3 qa/audit_marine_v85.py
python3 qa/audit_marine_shore.py
python3 qa/audit_marine_tray.py
python3 qa/audit_marine_upper_v90.py
python3 qa/audit_marine_span_v90.py
python3 qa/audit_marine_tower_v91.py
python3 qa/audit_safe_banks_v93.py
python3 qa/audit_bayou_v143_overlay.py
python3 qa/audit_boss_v144_source.py
python3 qa/audit_marine_tower_v93.py
python3 qa/audit_marine_cutaway_v94.py
python3 qa/audit_marine_fourth_v95.py
python3 qa/audit_marine_bridge_v96.py
python3 qa/audit_far_v97.py
python3 qa/audit_marine_hanging_v97.py
python3 qa/audit_marine_upper_v98.py
python3 qa/audit_marine_right_v99.py
python3 qa/audit_marine_cargo_v100.py
python3 qa/audit_marine_pan_v100.py
python3 qa/audit_marine_v102.py
python3 qa/audit_marine_v104.py
python3 qa/audit_marine_v105.py
python3 qa/audit_marine_v106.py
python3 qa/audit_marine_v107.py
python3 qa/audit_marine_v108.py
python3 qa/audit_marine_v110.py
python3 qa/audit_marine_v111.py
python3 qa/audit_marine_v112.py
python3 qa/audit_marine_ridge_v163_assets.py
python3 qa/audit_marine_ship_v165_assets.py
python3 qa/audit_earlier_tower_v165_assets.py
python3 qa/audit_marine_graphics_v165_source.py
python3 qa/audit_marine_v113.py
python3 qa/audit_marine_v114.py
python3 qa/audit_boss_v118.py
python3 qa/audit_boss_v119.py
python3 qa/audit_boss_v120.py
python3 qa/audit_boss_v121.py
python3 qa/audit_boss_v123_audio.py
python3 qa/audit_boss_v124.py
python3 qa/audit_v125.py
python3 qa/audit_boss_v126.py
python3 qa/audit_boss_v127.py
python3 qa/audit_boss_v128.py
python3 qa/audit_boss_v129.py
python3 qa/audit_boss_v131.py
python3 qa/audit_boss_v132.py
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_boss_v133_contact.c -o build/audit-boss-v133-contact
build/audit-boss-v133-contact
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_boss_v134_contact.c -o build/audit-boss-v134-contact
build/audit-boss-v134-contact
python3 qa/audit_boss_v135.py
python3 qa/audit_boss_v136.py
python3 qa/audit_boss_v138_source.py
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_boss_v135_contact.c -o build/audit-boss-v135-contact
build/audit-boss-v135-contact
python3 qa/audit_static_cards_v122.py
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_boss_v120_save.c -o build/audit-boss-v120-save
build/audit-boss-v120-save
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_marine_v104_geometry.c -o build/audit-marine-v104-geometry
build/audit-marine-v104-geometry
echo "PASS: host C audit audit-marine-v104-geometry"
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_marine_chase_v160.c -o build/audit-marine-chase-v161
build/audit-marine-chase-v161
python3 qa/audit_marine_chase_v160_track.py
python3 qa/audit_menu_index_v90.py
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_marine_tray_state.c -o build/audit-marine-tray-state
build/audit-marine-tray-state
echo "PASS: host C audit audit-marine-tray-state"
python3 qa/audit_v86_hut.py
python3 qa/audit_v87_boat.py
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_marine_boat_state.c -o build/audit-marine-boat-state
build/audit-marine-boat-state
echo "PASS: host C audit audit-marine-boat-state"
cc -std=c11 -O2 -Wall -Wextra -Werror qa/audit_marine_boat_save.c -o build/audit-marine-boat-save
build/audit-marine-boat-save
echo "PASS: host C audit audit-marine-boat-save"
python3 qa/audit_bayou_v83.py
cc -std=c11 -O2 -Wall -Wextra qa/audit_marine_save_layout.c -o build/audit-marine-save
build/audit-marine-save
echo "PASS: host C audit audit-marine-save"
python3 qa/audit_mountain_v71_pack.py
python3 qa/audit_mountain_v72.py
python3 qa/audit_mountain_v73_fog.py
python3 qa/audit_mountain_v74_far.py
python3 qa/audit_mountain_v76_sky.py
python3 qa/audit_mountain_v84.py
python3 qa/audit_mountain_v75_audio.py
python3 - <<'PY'
from pathlib import Path
import hashlib
raw=Path("build/rom-unpadded.gba").read_bytes()
rom=Path("lady-sia-2-pilot.gba").read_bytes()
assert 192 <= len(raw) <= 32*1024*1024
assert len(rom) == 32*1024*1024
assert rom[0xbd] == (-sum(rom[0xa0:0xbd])-0x19)&255
for data in (raw,rom):
    marker=data.find(b"SRAM_V113")
    assert marker>=0 and marker%4==0
print("Native ROM SHA-256:", hashlib.sha256(rom).hexdigest())
PY
# Link earned gameplay segments in an isolated workspace; each stage produces
# the next genuine save. Then test alternate paths, recovery and Level 1.
bash qa/run_bayou_v45_chain.sh
python3 qa/audit_mountain_v77_chain.py start
tests=(
  # Historical red-check regressions on the current native reconstruction.
  test_intro_full_v45
  test_menu_save
  test_bridge
  test_level1_v155_opening
  test_legacy_save
  test_energy
  test_climb
  test_checkpoint
  test_summit
  test_bayou_v33_lifecycle
  test_bayou_v45_maps
  test_bayou_v45_miss_one
  test_bayou_v45_23_finale
  test_bayou_v45_optional
  test_bayou_v45_25_finale
  test_bayou_v45_finale
  test_bayou_v45_journal
  test_bayou_v42_statue_retry
  test_bayou_v43_lifecycle
  test_bayou_v44_lily_retry
  test_finish_all22_v43
  test_finish_variant_v26
  test_finish_slots
  test_level1_v140_continue
  test_ridge
  test_skyway
  test_skyway_busy
  test_cliffhigh
  test_cliffhigh_water
  test_finalcliff_contact
  test_finish_tree
  test_level1_v155_stride
  test_mountain_v47
  test_mountain_v47_lifecycle
  test_mountain_v48_flight
  test_mountain_v49_lower
  test_mountain_v50_ladder
  test_mountain_v51_arch
  test_mountain_v52_bridge
  test_mountain_v53_slope
  test_mountain_v54_death
  test_mountain_v55_cave
  test_mountain_v56_upper
  test_mountain_v57_checkpoint
  test_mountain_v58_board
  test_mountain_v154_board
  test_mountain_v59_arch
  test_mountain_v60_lifts
  test_mountain_v62_skull
  test_mountain_v63_bridge
  test_mountain_v64_lift
  test_mountain_v65_anchor
  test_mountain_v66_cable
  test_mountain_v67_cave
  test_mountain_v154_stride
  test_mountain_v68_upper
  test_mountain_v69_final_cables
  test_mountain_v70_early
  test_mountain_v70_continue
  test_bayou_v139_continue
  test_marine_v139_continue
  test_mountain_v71_lower
  test_mountain_v72_pursuit
  test_mountain_v77_magic
  test_mountain_v77_magic_results
  test_v78_title
  test_v78_zoom
  test_marine_v79_opening
  test_marine_v79_slot3
  test_marine_v79_retry
  test_marine_v80_scroll
  test_marine_v89_tray
  test_map_cadence_v90
  test_marine_v90_upper
  test_marine_v91_tower
  test_marine_v92_second
  test_marine_v93_third
  test_marine_v94_creature
  test_marine_v95_fourth
  test_marine_v96_route
  test_marine_v97_hanging
  test_marine_v98_upper
  test_marine_v99_right
  test_marine_v100_cargo
  test_marine_v101_opening
  test_marine_v102_dock
  test_marine_v104_guard
  test_marine_v105_high_board
  test_marine_v106_checkpoint
  test_marine_v107_chase
  test_marine_v108_boards
  test_marine_v110_net
  test_marine_v111_cargo
  test_marine_v112_late
  test_marine_v113_final
  test_marine_v114_hut
  test_marine_v160_chase
  test_marine_v160_chase_exit
  test_bayou_v153_stride
  test_bayou_v153_raft
  test_marine_v152_stride
  test_boss_v118_entry
  test_boss_v119_fight
  test_boss_v120_reward
  test_boss_v121_chief
  test_boss_v123_audio
  test_boss_v124_sequences
  test_boss_v125_rising
  test_boss_v126_sia
  test_boss_v127_running
  test_boss_v128_dual
  test_boss_v129_sia
  test_boss_v130_transitions
  test_boss_v131_leap
  test_boss_v132_hurt
  test_boss_v133_contact
  test_boss_v134_ground
  test_boss_v135_offense
  test_boss_v136_master
  test_boss_v137_damage
  test_boss_v138_ready
  test_boss_v139_continue
  test_boss_v141_loss
  test_boss_v141_win
  test_boss_v142_chain
  test_boss_v144_camera
  test_boss_v145_locomotion
  test_boss_v146_apex
  test_boss_v147_jump
  test_boss_v148_ground_alignment
  test_boss_v149_kick_anchor
  test_boss_v150_sword_chronology
  test_boss_v151_sword_root
  test_overlay_warm_v143
  test_bayou_v83_mist
  test_mountain_v84_flock
  test_bayou_v158_air
  test_mountain_v158_air
  test_marine_v158_air
)
mkdir -p build/ci-logs
for t in "${tests[@]}"; do
  echo "=== $t ==="
  python3 qa/audit_mountain_v77_chain.py before "$t"
  if ! python3 "qa/$t.py" > "build/ci-logs/$t.log" 2>&1; then
    tail -100 "build/ci-logs/$t.log"
    exit 1
  fi
  python3 qa/audit_mountain_v77_chain.py after "$t"
  # Preserve detailed audit metrics in the hosted CI log.
  grep -E "^(INTRO_PIXELS|LOADING_)" "build/ci-logs/$t.log" || true
  tail -3 "build/ci-logs/$t.log"
done
python3 qa/audit_mountain_v77_chain.py finish
bash qa/run_v159_direct.sh
python3 qa/audit_marine_v85_native.py
python3 qa/audit_foliage_v98_native.py
python3 qa/audit_cloud_v99_native.py
python3 qa/audit_mountain_v74_native.py build/ci-logs/test_mountain_v69_final_cables.log
python3 qa/audit_mountain_v76_native.py build/ci-logs/test_mountain_v69_final_cables.log
python3 qa/audit_mountain_v109_native.py
python3 qa/audit_contact_v115.py
python3 qa/audit_visual_v116.py
python3 qa/audit_boss_v118_hud_native.py
python3 qa/audit_static_cards_v122_native.py
python3 qa/audit_v125_native.py
python3 qa/audit_boss_v128_native.py
python3 qa/audit_boss_v129_native.py
python3 qa/audit_boss_v130_native.py
python3 qa/audit_boss_v131_native.py
python3 qa/audit_boss_v132_native.py
python3 qa/audit_boss_v133_native.py
python3 qa/audit_boss_v134_native.py
python3 qa/audit_boss_v135_native.py
python3 qa/audit_boss_v136_native.py
python3 qa/audit_boss_v137_native.py
python3 qa/audit_boss_v138_native.py
python3 qa/audit_continue_v139_native.py
python3 qa/audit_level1_v140_native.py
python3 qa/audit_boss_v141_native.py
python3 qa/audit_boss_v142_native.py
python3 qa/audit_boss_v144_native.py
python3 qa/audit_boss_v145_movement.py
python3 qa/audit_boss_v145_native.py
python3 qa/audit_boss_v146_apex.py
python3 qa/audit_boss_v146_native.py
python3 qa/audit_boss_v147_jump.py
python3 qa/audit_boss_v147_holdout.py
python3 qa/audit_boss_v147_native.py
python3 qa/audit_boss_v148_ground_alignment.py
python3 qa/audit_boss_v148_native.py
python3 qa/audit_boss_v149_kick_anchor.py
python3 qa/audit_boss_v149_native.py
python3 qa/audit_boss_v150_sword.py
python3 qa/audit_boss_v150_native.py
python3 qa/audit_boss_v151_sword_root.py
python3 qa/audit_boss_v151_native.py
python3 qa/audit_marine_v152_stride.py
python3 qa/audit_marine_v152_native.py
python3 qa/audit_bayou_v153_stride.py
python3 qa/audit_bayou_v153_native.py
python3 qa/audit_mountain_v154_stride.py
python3 qa/audit_mountain_v154_native.py
python3 qa/audit_level1_v155_stride.py
python3 qa/audit_level1_v155_native.py
python3 qa/audit_stride_v156_source.py
python3 qa/audit_stride_v156_rom.py
python3 qa/audit_stride_v156_direct.py
python3 qa/audit_stride_v156_regression.py
python3 qa/audit_stride_v157_source.py
python3 qa/audit_stride_v157_rom.py
python3 qa/audit_stride_v157_direct.py
python3 qa/audit_stride_v157_regression.py
python3 qa/audit_ordinary_air_v158_source.py
python3 qa/ordinary_air_v158_rom.py
python3 qa/audit_ordinary_air_v158_native.py
python3 qa/audit_ordinary_air_v158_regression.py
python3 qa/audit_ordinary_land_v159_source.py
python3 qa/ordinary_land_v159_previous_rom.py
python3 qa/audit_ordinary_land_v159_native.py
python3 qa/audit_ordinary_land_v159_regression.py
python3 qa/audit_marine_wreck_v160.py
python3 qa/audit_marine_wreck_v160_native.py
python3 qa/audit_marine_chase_v160_native.py
python3 qa/audit_marine_chase_v161_regression.py
python3 qa/audit_marine_companion_v162_history.py
bash qa/run_v162_companion.sh
python3 qa/audit_marine_ridge_v163_native.py
python3 qa/audit_marine_ship_v165_native.py
python3 qa/audit_earlier_tower_v165_native.py
python3 qa/audit_marine_graphics_v165_history.py
python3 qa/audit_crosslevel_companion_v164_source.py
python3 qa/audit_crosslevel_companion_v164_history.py
bash qa/run_v164_companion.sh
python3 qa/audit_pirate_v166_assets.py
python3 qa/test_pirate_v166_history.py
python3 qa/audit_pirate_v167_assets.py
python3 qa/test_pirate_v167_history.py
python3 qa/audit_pirate_v169_history_assets.py
python3 qa/test_pirate_v169_history.py
python3 qa/audit_pirate_v169_native.py
python3 qa/audit_pirate_v170_history_assets.py
python3 qa/test_pirate_v170_prior_current.py
python3 qa/audit_pirate_v170_native.py
python3 qa/test_pirate_v170_history.py
python3 qa/audit_pirate_v171_assets.py
python3 qa/test_pirate_v171_fifth_hull.py
python3 qa/audit_pirate_v171_native.py
echo "PASS: current native GBA reconstruction and save regressions"
