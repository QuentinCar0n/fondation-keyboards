#!/bin/sh
# Native tests, no board needed.
set -e
cd "$(dirname "$0")"
out="${TMPDIR:-/tmp}/test_dial_$$"
cc -std=c11 -Wall -Wextra -Werror -fsanitize=address,undefined -o "$out" test_dial.c ../drivers/dial/dial_logic.c
rc=0; "$out" || rc=$?
rm -rf "$out" "$out.dSYM"
exit $rc
