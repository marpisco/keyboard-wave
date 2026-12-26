<picture><source media="(max-width: 767px)" srcset=".github/banner-narrow.svg"><img src=".github/banner.svg" alt="keyboard-wave banner" width="100%"></picture>

# keyboard-wave

A slow purple, pink, orange and cyan wave for the per-key keyboard in MSI laptops and the SteelSeries Apex 3 on Linux.

[![CI](https://github.com/marpisco/keyboard-wave/actions/workflows/ci.yml/badge.svg)](https://github.com/marpisco/keyboard-wave/actions/workflows/ci.yml)
[![License: GPL-3.0](https://img.shields.io/github/license/marpisco/keyboard-wave)](LICENSE)

## What it is

One Python script with no dependencies, started at login by a systemd user service. It runs without root and uses about 2% of one CPU core.

| Keyboard | USB ID | Lighting |
|---|---|---|
| MSI laptop, SteelSeries KLC | `1038:1122` | Every key |
| SteelSeries Apex 3 | `1038:161a` | 10 zones |

Either one works alone. Check yours with `lsusb`.

**Tested on:** an MSI GP75 Leopard 10SDK and an Apex 3, on Kubuntu 26.04. Other MSI laptops with the same USB ID may have a different key layout, so the wave can look uneven there.

## Quick start

```bash
git clone https://github.com/marpisco/keyboard-wave.git
cd keyboard-wave
./install.sh
```

If your user can't reach the keyboards yet, the installer adds a udev rule and asks for your password.

## Change the look

Edit the top of `~/.local/bin/keyboard-wave`:

| Setting | Meaning |
|---|---|
| `PALETTE` | The colours, as red, green and blue from 0 to 255. The last one blends back into the first |
| `SECONDS_PER_LOOP` | Seconds for one full loop. Higher is calmer |
| `FPS` | Updates per second |

Then restart it:

```bash
systemctl --user restart keyboard-wave
```

Running `./install.sh` again overwrites your changes with the version in this folder.

## Good to know

- **Other colour apps:** the wave overwrites colours set in OpenRGB and similar apps. Stop it first with `systemctl --user stop keyboard-wave`.
- **Nothing is saved to the keyboards.** The script never sends the Apex 3's save command.
- **Laptop keyboard dark?** Turn its brightness up with the keyboard's own keys. The script doesn't change it.
- **No lights on one keyboard?** Run `~/.local/bin/keyboard-wave --check`. If it says "no access", run `./install.sh` again. This can happen after you remove OpenRGB, whose own udev rule may have been giving you access.

## Undo

```bash
./install.sh undo
```

## How it works

Both keyboards are driven through `/dev/hidraw*`:

- **MSI laptop:** a 525-byte feature report starting `0c 00 66 00`, then up to 64 entries of key code, red, green and blue. Two reports cover the whole keyboard.
- **Apex 3:** `0a` sets the brightness once, then `0b` sends the 10 zone colours.

The commands and the key layout come from [OpenRGB](https://gitlab.com/CalcProgrammer1/OpenRGB) (GPL-2.0-or-later).

### OpenRGB on the GP75 Leopard

OpenRGB only accepts MSI laptops on its list, and the GP75 Leopard 10SDK wasn't on it at commit `be4e3c0` (December 2026). [`patches/openrgb-gp75-leopard.patch`](patches/openrgb-gp75-leopard.patch) adds it. You only need this to use OpenRGB itself, not for the wave.

## Development

```bash
shellcheck install.sh
python3 tests/test_keyboard_wave.py
```

The tests check the data that would be sent, so they need no keyboard.

## Security

See [SECURITY.md](SECURITY.md).

## License

GNU GPL v3, see [LICENSE](LICENSE).
