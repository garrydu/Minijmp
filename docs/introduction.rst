Minijmp
=======

.. image:: images/main.png
   :alt: Main Screenshot
   :align: center

.. raw:: html

   <br><br>


Minijmp is a free, open-source program that functions similarly to Minitab Express but includes additional tools typically found in JMP or Minitab. As of early 2024, I was unable to find any free programs that matched the capabilities of JMP and Minitab, so I decided to create one myself while working on statistics with Python. `Github repo LINK <https://github.com/garrydu/Minijmp>`_


Current Features
----------------

The software was developed based on `PandasTable <https://github.com/dmnfarrell/pandastable>`_ (by D. Farrell), utilizing its spreadsheet UI and DataFrame backend. Minijmp replicates approximately 70% of Minitab Express's statistical functions (Ver. |version|) and includes features like orthogonal regression, GRR, and Cpk calculations. It also has JMP features I like, such as the comparison of means under JMP ANOVA, and Hoeffding's D correlation.

All mathematical calculations have been calibrated against both Minitab and JMP. Since these software packages sometimes produce different results (e.g., in variance tests), Minijmp either:

- Provides options to choose between different algorithms, or
- Follows one software's approach and notes which one it follows

A quick overview of available functions (as of version |version|) is shown below. More functions will be added after documentation and help files are completed.

.. image:: images/menu.gif
   :alt: Menu Screenshot
   :align: center

Documentation
-------------

For installation instructions, see below. For usage guidelines, please refer to `the manual <https://minijmp.readthedocs.io/en/latest/>`_ (currently under construction).

Download and Run
----------------

Ready-to-run programs are on the `Releases page <https://github.com/garrydu/Minijmp/releases>`_. They include Python and every library, so nothing else needs to be installed.

.. list-table::
   :header-rows: 1

   * - System
     - Processor
     - File
   * - Windows
     - Intel / AMD (x64); also runs on ARM (e.g. Snapdragon) through emulation
     - `Minijmp-windows-x64.zip <https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-windows-x64.zip>`_
   * - macOS
     - Apple Silicon (M1 and later)
     - `Minijmp-macos-arm64.zip <https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-macos-arm64.zip>`_
   * - macOS
     - Intel
     - `Minijmp-macos-x64.zip <https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-macos-x64.zip>`_
   * - Linux
     - x64
     - `Minijmp-linux-x64.tar.xz <https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-linux-x64.tar.xz>`_
   * - Linux
     - ARM64
     - `Minijmp-linux-arm64.tar.xz <https://github.com/garrydu/Minijmp/releases/latest/download/Minijmp-linux-arm64.tar.xz>`_

The links above download the latest stable release. The **nightly** pre-release on the same page is rebuilt from every change to the code and may contain untested features.

Windows
~~~~~~~

1. Unzip the file and open the ``Minijmp`` folder.
2. Double-click ``Minijmp.exe``.
3. The program is not code-signed, so Windows may show "Windows protected your PC". Click **More info**, then **Run anyway**. This is needed only the first time.

macOS
~~~~~

1. Unzip the file.
2. Move ``Minijmp.app`` to the Applications folder.
3. Double-click ``Minijmp.app``. The program is not signed by Apple, so macOS says it cannot verify the developer. Click **Done**.
4. Open **System Settings > Privacy & Security**, scroll down to the message about Minijmp and click **Open Anyway**, then confirm with your password. This is needed only the first time.

Alternatively, in Terminal::

    xattr -dr com.apple.quarantine /Applications/Minijmp.app

Linux
~~~~~

::

    tar -xJf Minijmp-linux-x64.tar.xz
    ./Minijmp/Minijmp

The packaged program keeps its settings in ``~/.minijmp``.

Run from Source
---------------

Running from the `source code <https://github.com/garrydu/Minijmp/tree/main>`_ works on all major platforms (**Linux, Windows, and macOS**) with Python 3.13 (the tested version), and is the way to go for development.

It is highly recommended to run Minijmp in a **virtual environment** (``.venv`` in the Minijmp folder is picked up automatically by ``start.py``). The software requires specific NumPy versions compatible with SciPy.

::

    cd Minijmp
    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt      # Windows: .venv\Scripts\pip install -r requirements.txt
    python3 start.py

On macOS with Homebrew Python, first run ``brew install python-tk`` so that Tk is 8.6 or newer; older Tk fails with ``couldn't recognize image data``. The python.org installer already includes a suitable Tk.

Dependencies
~~~~~~~~~~~~

Python 3.13 is the tested version (the standalone builds use it). PandasTable is included in the source code: it has been modified heavily, so it is kept inside the package. The other dependencies are listed in requirements.txt.
