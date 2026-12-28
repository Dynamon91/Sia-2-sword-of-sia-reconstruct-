#!/bin/sh
set -eu
cd "$(dirname "$0")"
TOOL="${ARM_TOOLCHAIN:-../tooling/arm/usr/bin}"
mkdir -p build
CC="$TOOL/arm-none-eabi-gcc"
OBJ="$TOOL/arm-none-eabi-objcopy"
"$CC" -mcpu=arm7tdmi -marm -ffreestanding -fno-builtin -ffunction-sections -fdata-sections -nostdlib -O2 -Wall -Wextra -Wl,-T,gba.ld,-Map,build/rom.map,--gc-sections,--print-gc-sections src/start.s src/main.c src/assets.c src/obj_assets.c src/intro.c src/intro_data.s src/bridge.c src/bridge_data.s src/save.c src/menu.c src/menu_data.s src/game_audio.c src/game_audio.s src/bayou_data.s src/bayou_decode.s src/memory.c -o build/rom.elf
"$OBJ" -O binary build/rom.elf build/rom-unpadded.gba
bytes=$(wc -c < build/rom-unpadded.gba)
limit=33554432
if [ "$bytes" -gt "$limit" ]; then
  echo "ERROR: unpadded ROM is $bytes bytes (32 MiB limit: $limit)" >&2; exit 1
fi
printf 'Unpadded ROM: %s bytes; cartridge headroom: %s bytes\n' "$bytes" "$((limit-bytes))"
cp build/rom-unpadded.gba build/lady-sia-2-candidate.gba
python3 fix_header.py build/lady-sia-2-candidate.gba
mv build/lady-sia-2-candidate.gba lady-sia-2-pilot.gba
