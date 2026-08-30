# joseh_diagnostic

A modular, terminal-based (TUI) system diagnostics tool for Linux, built with [Textual](https://github.com/Textualize/textual).

joseh_diagnostic is designed around independent, self-contained modules — each one tests a specific part of your system (CPU thermals, memory, file integrity, etc.) without depending on the others.

## Features

- **Modular architecture** — each diagnostic lives in its own folder with its own tester and screen, so modules can be added or removed independently.
- **TUI interface** — clean, keyboard-driven terminal UI via Textual.
- **CPU thermal throttle detection** *(current module)*
  - Reads live temperature and clock speed via `psutil`
  - Generates CPU load using `stress-ng`
  - Auto-detects CPU vendor (AMD/Intel) and applies the correct Tjmax threshold
  - Prefers die temperature sensors (e.g. `Tccd1`) over package temp (`Tctl`) when available
  - Configurable stress test duration and core count

## Status

🚧 Early stage. The **CPU thermal throttle module** is functional. Memory and file integrity modules are planned but not yet implemented.

## Requirements

- Linux (developed/tested on Fedora, AMD Ryzen)
- Python 3.10+
- [`stress-ng`](https://github.com/ColinIanKing/stress-ng) installed and available on `PATH`

## Installation

```bash
git clone https://github.com/<your-username>/joseh_diagnostic.git
cd joseh_diagnostic
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

This launches the TUI. From there, select the **CPU Thermal Throttle** test, configure the stress duration and core count, and run it. Results (max temperature and clock speed reached) are shown at the end.

## Project structure

```
joseh_diagnostic/
├── main.py                # Entry point, launches the Textual App
├── mainApp.py              # JosehApp — the single Textual App subclass
├── common/                 # Shared, reusable data readers (e.g. cpu_temp.py, cpu_clock.py)
├── logging/                # Per-module logging setup (file + stream handlers)
├── errors/                 # Shared error handling
└── modules/
    └── cpu_thermal/
        ├── tester.py        # cpuTester — runs stress-ng, polls temp/clock via threading
        └── screen.py        # ConfigScreen, TestScreen, ResultScreen
```

Each module follows the same pattern:
- **`tester.py`** — the actual test logic; imports raw data readers from `common/`
- **`screen.py`** — the Textual screens for that module's UI

`common/` and `logging`/`errors` are imported by modules, never the other way around, to avoid circular dependencies.

## Adding a new module

1. Create a folder under `modules/<your_module>/`
2. Add a `tester.py` (test/diagnostic logic) and `screen.py` (Textual UI)
3. Reuse data readers from `common/` where possible, or add new ones there if they're likely to be shared
4. Register the module's screens in `mainApp.py`

## License

Project licensed under the MIT licensing. 

## Contributing

Issues and PRs welcome once the project is public. Please open an issue first for larger changes.
