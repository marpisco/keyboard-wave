# keyboard-wave

AGENTS.md is a symlink to this file. Edit CLAUDE.md only.

A Python script that sends a moving colour wave to the MSI laptop keyboard (SteelSeries KLC, `1038:1122`) and the SteelSeries Apex 3 (`1038:161a`) through hidraw.

## Commands

- `shellcheck install.sh`
- `python3 tests/test_keyboard_wave.py` (needs no keyboard)
- `./keyboard-wave --check` shows which keyboards are reachable

## Rules

- Standard library only, and no root at runtime.
- Never send the Apex 3's save commands (`0x06`, `0x09`). Saving on every frame would wear out its memory.
- Keep report sizes exact: 525 bytes for the laptop, 33 for the Apex 3. The tests check this.
- A keyboard that is missing, asleep or unplugged must not stop the other one.
- Only list a keyboard or laptop as tested in the README once it was tried.
- Conventional Commits. No personal or machine details in the repo.
