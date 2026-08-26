#!/usr/bin/env bash
set -euo pipefail
cd /src
rm -rf .build
mkdir .build
cp -a config .build/
cd .build
lb config \
  --mode debian \
  --distribution bookworm \
  --architectures amd64 \
  --archive-areas "main contrib non-free-firmware" \
  --binary-images iso-hybrid \
  --image-name CBos \
  --iso-application "CBos" \
  --iso-publisher "CBos Open Source Project" \
  --iso-volume "CBos" \
  --bootappend-live "boot=live components quiet loglevel=3 username=cbos hostname=cbos security=apparmor apparmor=1 vt.global_cursor_default=0"
lb build
iso_files=( *.hybrid.iso )
[[ -f "${iso_files[0]}" ]] || { echo "No hybrid ISO was produced." >&2; exit 5; }
install -m 0644 "${iso_files[0]}" /src/outputs/CBos-amd64.iso
cd /src/outputs
sha256sum CBos-amd64.iso > CBos-amd64.iso.sha256
