# Minijmp
![Main Screenshot](docs/images/main.png "Screenshot")

Minijmp is a free, open-source program that works like Minitab Express but comes with extra tools you'd usually find in JMP or Minitab. In early 2024, I couldn't find a free program that could do what JMP and Minitab do, so I decided to build one myself while working on statistics in Python.


## Current Features
The software is built on [PandasTable](https://github.com/dmnfarrell/pandastable) (by D. Farrell), utilizing its spreadsheet UI and DataFrame backend. Minijmp replicates approximately 70% of Minitab Express's statistical functions (version 0.2) and adds features like orthogonal regression, GRR, and Cpk calculations. It also includes JMP features I appreciate, such as mean comparison under JMP ANOVA and Hoeffding's D correlation.

All mathematical calculations have been calibrated against both Minitab and JMP. Since these software packages sometimes produce different results (e.g., in variance tests), Minijmp either:
- Provides options to choose between different algorithms, or
- Follows one package's approach and notes which one it follows

A quick overview of available functions (as of version 0.2) is shown below. More functions will be added after documentation and help files are completed.

![Menu Screenshot](docs/images/menu.gif)

## Documentation

For installation instructions, see below. For usage guidelines, please refer to [the manual](https://minijmp.readthedocs.io/en/latest/) (currently under construction).

Much more information is available at [https://minijmp.readthedocs.io](https://minijmp.readthedocs.io).

![Read the docs](docs/images/readthedocs.png)

## Download and Run

Ready-to-run programs are on the [Releases page](https://github.com/garrydu/Minijmp/releases). They include Python and every library, so nothing else needs to be installed.

| System | Processor | File |
|---|---|---|
| Windows | Intel / AMD (x64); also runs on ARM (e.g. Snapdragon) through emulation | [Minijmp-windows-x64.zip](https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-windows-x64.zip) |
| macOS | Apple Silicon (M1 and later) | [Minijmp-macos-arm64.zip](https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-macos-arm64.zip) |
| macOS | Intel | [Minijmp-macos-x64.zip](https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-macos-x64.zip) |
| Linux | x64 | [Minijmp-linux-x64.tar.xz](https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-linux-x64.tar.xz) |
| Linux | ARM64 | [Minijmp-linux-arm64.tar.xz](https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-linux-arm64.tar.xz) |

The links above download the latest stable release. The **nightly** pre-release on the same page is rebuilt from every change to the code and may contain untested features.

### Windows

1. Unzip the file and open the `Minijmp` folder.
2. Double-click `Minijmp.exe`. Example data files are in the `sample_data` folder next to it.
3. The program is not code-signed, so Windows may show "Windows protected your PC". Click **More info**, then **Run anyway**. This is needed only the first time.

### macOS

1. Unzip the file. The `Minijmp` folder holds `Minijmp.app` and a `sample_data` folder of example data files.
2. Move `Minijmp.app` to the Applications folder (keep `sample_data` wherever you like).
3. Double-click `Minijmp.app`. The program is not signed by Apple, so macOS says it cannot verify the developer. Click **Done**.
4. Open **System Settings > Privacy & Security**, scroll down to the message about Minijmp and click **Open Anyway**, then confirm with your password. This is needed only the first time.

Alternatively, in Terminal:

```
xattr -dr com.apple.quarantine /Applications/Minijmp.app
```

### Linux

```
tar -xJf Minijmp-linux-x64.tar.xz
./Minijmp/Minijmp
```

Example data files are in `Minijmp/sample_data`.

The packaged program keeps its settings in `~/.minijmp`.

## Run from Source

Running from the source code works on all major platforms (**Linux, Windows, and macOS**) with Python 3.13 (the tested version), and is the way to go for development.

It is highly recommended to run Minijmp in a **virtual environment** (`.venv` in the Minijmp folder is picked up automatically by `start.py`). The software requires specific NumPy versions compatible with SciPy.

```
cd Minijmp
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt      # Windows: .venv\Scripts\pip install -r requirements.txt
python3 start.py
```

On macOS with Homebrew Python, first run `brew install python-tk` so that Tk is 8.6 or newer; older Tk fails with `couldn't recognize image data`. The python.org installer already includes a suitable Tk.

### Dependencies

Python 3.13 is the tested version (the standalone builds use it). PandasTable is included in the source code: it has been modified heavily, so it is kept inside the package. The other dependencies are listed in requirements.txt.

