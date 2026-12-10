**Language:** English | [Русский](README.ru.md)

# Ulanzi D200X — CareUEyes Direct Control

Direct brightness and color temperature control plugin for **Ulanzi D200X** via Win32 API (without hotkeys).

## Features
- **Encoder 1 (`CareUEyes Brightness`):** Brightness (`10% - 100%`, step `5%`, push to reset `100%`)
- **Encoder 2 (`CareUEyes Temperature`):** Color Temperature (`1200K - 6500K`, step `200K`, push to reset `6500K`)
- **Encoder 3 (`CareUEyes Sync`):** Adjust Brightness & Temperature together (`±5%` / `±250K`), push to toggle **Pause** / **Custom** preset

## Requirements
- Windows 10 / 11
- Ulanzi Studio (v2.1.0+) & Ulanzi D200X
- CareUEyes
- Python 3 (added to `PATH`)

## Installation
1. Download `com.custom.careueyes.ulanziPlugin.zip` from **Releases**.
2. Extract `com.custom.careueyes.ulanziPlugin` to `AppData\Roaming\Ulanzi\UlanziDeck\Plugins\` (or `%APPDATA%\Ulanzi\UlanziDeck\Plugins\`).
3. Restart **Ulanzi Studio**.
