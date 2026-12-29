#!/bin/sh
# Local build. Usage: ZK=<folder made by setup.sh> ./build.sh
# Extra arguments go to CMake: "./build.sh -DSHIELD=settings_reset" builds the firmware that clears the settings.
set -e
here=$(cd "$(dirname "$0")" && pwd)
: "${ZK:?folder of the build workspace}"
ZK=$(cd "$ZK" && pwd -P)
. "$ZK/venv/bin/activate"
export ZEPHYR_TOOLCHAIN_VARIANT=zephyr ZEPHYR_SDK_INSTALL_DIR="$ZK/zephyr-sdk-0.16.9"
export CCACHE_DISABLE=1 XDG_CACHE_HOME="$ZK/cache" HOME="$ZK/home"
mkdir -p "$HOME"
cd "$ZK/ws/zmk"
west zephyr-export >/dev/null
west build --cmake-only -p -s app -d "$ZK/build" -b fondation78 -S studio-rpc-usb-uart -- \
    -DZMK_EXTRA_MODULES="$here" -DCONFIG_ZMK_STUDIO=y "$@"
# Under macOS /tmp only: CMake says /tmp and west says /private/tmp for the same folder, so
# the Studio message files land in the wrong place. Use one spelling.
case "$ZK" in /private/tmp/*) sed -i '' '/generator\/protoc /s#/private/tmp/#/tmp/#g' "$ZK/build/build.ninja";; esac
west build -d "$ZK/build" -o=-j2
mkdir -p "$here/out"
cp "$ZK/build/zephyr/zmk.uf2" "$here/out/DRAFT-fondation78.uf2"
cp "$ZK/build/zephyr/zmk.hex" "$here/out/DRAFT-fondation78.hex"
cp "$ZK/build/zephyr/.config" "$here/out/DRAFT-build.config"
cp "$ZK/build/zephyr/zephyr.dts" "$here/out/DRAFT-zephyr.dts"
