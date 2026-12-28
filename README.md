# Space Shooter

A hand-coded arcade shooter made with Python and Pygame. Pilot your ship with the mouse, fire at incoming enemies, and see how long you can hold out.

<p align="center">
  <img src="screenshots/main-menu.png" width="48%" alt="Space Shooter main menu">
  <img src="screenshots/gameplay.png" width="48%" alt="Space Shooter gameplay">
</p>

## Requirements

- Python 3.11 or newer (tested with Python 3.14)
- A desktop session with a mouse and audio output
- [pygame-ce](https://pyga.me/) 2.5.9, pinned in `requirements.txt`

## Run locally

**1. Clone the repository and enter its folder.**

```bash
git clone https://github.com/Siddhesh249/Space-Shooter.git
cd Space-Shooter
```

**2. Create a virtual environment and install the dependency.**

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows (PowerShell):

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**3. Start the game from the project root.**

```bash
python src_code.py
```

The game loads its sprites, fonts, and sounds from the relative `assets/` folder, so keep running it from the project root. When you open a new terminal later, activate the environment again with `source .venv/bin/activate` (macOS/Linux) or `.venv\Scripts\Activate.ps1` (Windows) before starting the game.

## Controls

| Action | Control |
| --- | --- |
| Move the ship | Move the mouse left or right |
| Shoot | Left-click during a round |
| Pause or resume | Click the pause button, then **Resume** |
| Navigate menus | Click **Play**, **Retry**, **Main Menu**, or **Quit** |
| Exit | Close the window or click **Quit** on the main menu |

There are no keyboard controls. Each enemy has 5 health, and you start with 15 health.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'pygame'`** — Activate `.venv` and run `python -m pip install -r requirements.txt` again.
- **`pygame.error: Couldn't open assets/...`** — You are not in the project root. Run `cd Space-Shooter` first, then `python src_code.py`.
- **`python3 -m venv` fails on Debian/Ubuntu with a missing `ensurepip`** — Install the venv package first: `sudo apt install python3-venv`.
- **`pygame-ce` will not install** — Check that you are using Python 3.11 or newer (`python --version`).

## Project layout

```text
assets/           Sprites, background, fonts, sounds, icon, and cursor
screenshots/      Images used in this README
src_code.py       The complete game, intentionally kept in one file
requirements.txt  Pinned Python dependency
```

## Credits

Artwork, fonts, and sound effects come from **Space Shooter (Redux, plus fonts and sounds)** by Kenney (www.kenney.nl), released under CC0. See [`assets/license.txt`](assets/license.txt).
