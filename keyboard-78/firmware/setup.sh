#!/bin/sh
# Makes the build workspace for build.sh. macOS or Linux, about 2 GB.
# Usage: ZK=<new folder> ./setup.sh
# Needs git, curl, tar with xz, and uv (https://docs.astral.sh/uv/). Run it again after a failed download.
set -e
here=$(cd "$(dirname "$0")" && pwd)
: "${ZK:?new folder for the build workspace}"
mkdir -p "$ZK"
ZK=$(cd "$ZK" && pwd -P)

SDK=0.16.9
case "$(uname -s)-$(uname -m)" in
Darwin-arm64) os=macos-aarch64
    sdk_sum=acf582d5eb994e515107384fc59313b0737253a9d64f7b3dc6057b7491caae60
    arm_sum=0bb79308920b8449fd307664790ebfefa94dd9700bd5d746bf4d466b756b089e ;;
Darwin-x86_64) os=macos-x86_64
    sdk_sum=9d1c7153aa851d9fe86831577e6795e4b1a22894eff145c08317f1bacb793814
    arm_sum=4f516ee9891f3706af4778ebbd79ce2558cbe97ea507c695bfa2d9c0e78fe01b ;;
Linux-x86_64) os=linux-x86_64
    sdk_sum=b433f19b334cd15f4d7696a958dda214a7737cf41432900d076adce4253782a5
    arm_sum=81162a8326e3cb82fcc53f20528aa7abec29a0bf8376fa009e0c887ba864aaf8 ;;
Linux-aarch64) os=linux-aarch64
    sdk_sum=e6b1f22a9727c4e5322676d9c18d95f7bd881218795f9e08ca4ef25e8f5d1551
    arm_sum=f21b0c5b45cd05c5cd7cb46fcf5ae27a0eeca73c18633706b790708110893ba0 ;;
*) echo "No pinned toolchain for this computer: $(uname -sm)" >&2; exit 1 ;;
esac

sha256() { if command -v sha256sum >/dev/null; then sha256sum "$1"; else shasum -a 256 "$1"; fi | cut -d' ' -f1; }

# get <file> <SHA-256> <folder to unpack in>
get() {
    curl -fL --retry 3 -o "$ZK/$1" \
        "https://github.com/zephyrproject-rtos/sdk-ng/releases/download/v$SDK/$1"
    [ "$(sha256 "$ZK/$1")" = "$2" ] || { echo "Wrong SHA-256: $1" >&2; exit 1; }
    tar -xJf "$ZK/$1" -C "$3"
    rm "$ZK/$1"
}

echo "1/3 Python tools"
[ -d "$ZK/venv" ] || uv venv -q --python 3.11 "$ZK/venv"
# The date freezes the packages that these ones ask for.
uv pip install -q --python "$ZK/venv/bin/python" --exclude-newer 2026-12-29 \
    west==1.5.0 cmake==3.31.10 ninja==1.13.2 pyelftools==0.33 pyyaml==6.0.5 pykwalify==1.8.0 \
    protobuf==7.37.1 grpcio-tools==1.86.1 setuptools==79.0.1

echo "2/3 Zephyr SDK $SDK, minimal, with the Arm compiler"
sdk="$ZK/zephyr-sdk-$SDK"
[ -f "$sdk/sdk_version" ] || get "zephyr-sdk-${SDK}_${os}_minimal.tar.xz" "$sdk_sum" "$ZK"
[ -x "$sdk/arm-zephyr-eabi/bin/arm-zephyr-eabi-gcc" ] ||
    get "toolchain_${os}_arm-zephyr-eabi.tar.xz" "$arm_sum" "$sdk"

echo "3/3 ZMK and Zephyr sources"
commit=$(sed -n 's/^ *revision: *//p' "$here/config/west.yml")
zmk="$ZK/ws/zmk"
[ -d "$zmk/.git" ] || git init -q "$zmk"
git -C "$zmk" fetch -q --depth 1 https://github.com/zmkfirmware/zmk "$commit"
git -C "$zmk" checkout -q --detach FETCH_HEAD
. "$ZK/venv/bin/activate"
cd "$zmk"
[ -d "$zmk/.west" ] || west init -l app
# Only what this board needs. Without the filter, west fetches the files of every chip maker.
west config manifest.project-filter -- \
    '-.*,+zephyr,+cmsis,+hal_nordic,+tinycrypt,+lvgl,+nanopb,+zmk-studio-messages'
west update --narrow -o=--depth=1

echo "Ready. Now run: ZK=\"$ZK\" \"$here/build.sh\""
