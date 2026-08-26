$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force -Path outputs | Out-Null
docker build -t cbos-builder -f Dockerfile.builder .
docker run --rm --privileged -v "${PWD}:/src" cbos-builder
