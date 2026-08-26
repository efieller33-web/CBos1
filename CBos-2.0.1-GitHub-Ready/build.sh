#!/usr/bin/env bash
set -euo pipefail
mkdir -p outputs
docker build -t cbos-builder -f Dockerfile.builder .
docker run --rm --privileged -v "$PWD:/src" cbos-builder
