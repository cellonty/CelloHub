# CellHub Quick Start

No Steam account is needed — everything works with the Epic Games Store version.
English is the default language; Russian can be selected in Settings.

## 1. Install

Double-click **`install.bat`**. It installs dependencies and verifies imports.

Manual:

```bash
python -m pip install -r requirements.txt
```

Python 3.10+ is required (tested on 3.14).

## 2. Launch

**`run.bat`** or:

```bash
python main.py
```

The app finds Rocket League automatically on first start.

## 3. Download a map

1. Open the **Workshop** tab — the catalog is built from open sources.
2. Search by name or pick a sort order.
3. Click a card to open the map page (description, author, rating, gallery).
4. Press **Download** — progress appears in the card.
5. The map appears in the **Library** tab.

If a map is missing from the open sources, the app tells you so. In that case use
**Add .upk file** in the Library tab.

## 4. Use the map in game

1. **Library** → **Activate**.
2. Press **▶ Play** (or start the game from Epic).
3. In game choose free play or training.

The original file returns automatically after you exit the game, or when CellHub is closed.
Manual option: **Restore original file**.

Do not use custom maps in online matches (Easy Anti-Cheat).

## 5. Troubleshooting

| Symptom | Fix |
|---|---|
| Empty catalog | check your connection; Steam sometimes returns 429, wait a minute |
| "not found on open sources" | add the `.upk` manually via the Library tab |
| "Rocket League was not detected" | pick the folder manually in Settings (it must contain `TAGame\CookedPCConsole`) |
| Custom map still active | Library → **Restore original file** |

Logs: `%APPDATA%\CellHub\app.log`
