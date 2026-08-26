# CBos

CBos is an open-source live operating system that boots directly
into a full-screen Chromium web desktop. It is designed for legitimate security
learning, privacy work, and everyday browsing—not unauthorized access.

## What is included

- BIOS and UEFI bootable amd64 live ISO
- Browser-first neon "operator" desktop
- Chromium, NetworkManager, a terminal, and common defensive network tools
- A first-run welcome screen that downloads the newest CBos ISO into `Downloads`
- SHA-256 verification before a downloaded image is accepted
- Default-deny inbound firewall, AppArmor, audit logging, and kernel hardening
- Hardened Chromium policy and a loopback-only, origin-checked control service
- Hyper-V-safe graphics startup with a self-recovering browser shell
- Standard XFCE graphical fallback underneath the full-screen CBos dashboard
- Automated virtual-machine boot test before GitHub publishes any ISO
- A safe installer launcher; disk changes remain interactive and never happen
  silently
- Reproducible Docker/live-build configuration
- GitHub Actions release pipeline for tagged versions

## Build an ISO

On Linux with Docker installed:

```bash
./build.sh
```

On Windows with Docker Desktop installed:

```powershell
.\build.ps1
```

The result is written to `outputs/CBos-amd64.iso`, with a matching `.sha256`
file. Building downloads Debian packages and normally takes 15–40 minutes.

## Publish an update

1. Put this project in a GitHub repository.
2. Replace `OWNER/REPO` in `config/includes.chroot/etc/cbos-release`.
3. Commit and push your changes.
4. Open **Actions → Build and release CBos → Run workflow**. GitHub builds and
   publishes an ISO even without a tag. Version tags such as `v0.2.0` work too.

The included workflow builds the ISO, generates its checksum, and attaches both
files to a GitHub Release. Existing CBos installations can run:

```bash
cbos-update
```

The updater downloads the latest verified ISO. It does not overwrite a disk.
Use the **Install CBos** desktop action to start the graphical installer and
confirm the target drive yourself.

## Test safely

Boot the ISO in VirtualBox, VMware, or QEMU before using real hardware. Back up
important data before installing any operating system.

## Branding

The supplied image is used as `logo.png`. Confirm that you own or have permission
to redistribute the artwork before publishing releases.

## License

Project code is MIT licensed. Upstream packages and the supplied logo retain
their respective licenses. Required license records remain installed even when
upstream branding is not shown in the normal CBos interface.
