# VIC — NBA Rebounds Data Entry Automation

This repository contains a small automation tool originally implemented in a
single script to extract NBA games and rebounds info and assist with data
entry.

**What's changed**
- The original script has been preserved as `vic_legacy.py`.
- A minimal package structure was added at `src/vic` with a clean entrypoint.
- A lightweight launcher `vic.py` at the repository root runs the packaged code.

**Run**
- Run the packaged entrypoint:

```bash
python vic.py
# or
python -m src.vic
```

**Files**
- `vic.py`: Launcher (entrypoint).
- `vic_legacy.py`: The original legacy implementation (unchanged).
- `src/vic`: Packaged entrypoint and helpers.
- `requirements.txt`: External Python dependencies.

**Notes**
- The legacy script interacts with web drivers and GUI automation (`selenium`,
  `pyautogui`). Review and test locally before running; ensure required
  drivers and permissions are available.
