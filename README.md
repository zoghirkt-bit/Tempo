# Tempo

**A lightweight Windows workday progress tracker.**

Tempo turns the workday into a live, at-a-glance dashboard. It shows the current time, the percentage of the scheduled workday that has elapsed, a visual progress bar with time milestones, and a short status message. A rotating daily line adds a little commentary to the proceedings.

![Tempo application icon](Tempo.png)

## Features

- Live 12-hour clock and weekday display.
- Workday completion percentage, updated every 50 milliseconds.
- Visual progress bar and milestone labels.
- Different schedules for standard days and Thursdays.
- Friday is treated as a day off.
- A deterministic daily phrase, so the phrase stays consistent throughout the day.
- Dark interface with green accents.
- GitHub Actions automatically builds the Windows executable for each published release.
- Registers itself to launch at Windows sign-in for the current Windows user.
- Standalone Windows executable; Python does not need to be installed to run the packaged build.

## Work schedule

| Day | Schedule |
| --- | --- |
| Monday–Wednesday | 09:00–17:00 |
| Thursday | 09:00–13:00 |
| Friday | Day off |
| Saturday–Sunday | 09:00–17:00 |

The schedule is currently defined in `Tempo.py`. Times use the computer's local clock. The progress display is clamped between 0% and 100%.

## Download and run

1. Open the latest GitHub Release.
2. Download `Tempo.exe`.
3. Run it on Windows 10 or Windows 11.

The executable is built as a single-file, windowed application and includes the application icon assets. No installer is required.

## Build from source

Requirements:
- Windows 10 or Windows 11
- Python 3.10 or newer (the current build was produced with Python 3.14)
- PyInstaller 6.22.3 or compatible

```powershell
py -m pip install pyinstaller
py -m PyInstaller --clean --noconfirm Tempo.spec
```

The resulting executable is written to `dist\Tempo.exe`.

## Startup behavior and uninstalling

On launch, Tempo creates or updates the `Tempo` value under:

`HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run`

This makes Tempo start when the current Windows user signs in. It does not require administrator privileges. To disable automatic startup, remove the `Tempo` value from that registry key using Registry Editor. This does not uninstall or delete the application.

## Project files

- `Tempo.py` — application source code.
- `Tempo.spec` — PyInstaller build configuration.
- `Tempo.ico` and `Tempo.png` — application icon assets.
- `.github/workflows/build.yml` — automated Windows release build and asset upload.
- `dist/Tempo.exe` — local build output; the published executable is attached to the latest Release.

## Credits

Created by **A.Z. (Arash Zoghi)**. The project was developed by its creator with AI assistance from **ChatGPT**. There are no other human contributors.

## License

Released under the MIT License. See [LICENSE](LICENSE).
