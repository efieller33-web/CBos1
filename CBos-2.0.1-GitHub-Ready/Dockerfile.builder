FROM debian:bookworm
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    live-build ca-certificates xorriso isolinux syslinux-efi squashfs-tools dosfstools mtools \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /src
CMD ["bash", "./scripts/build-iso.sh"]
