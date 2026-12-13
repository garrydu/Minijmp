# PyInstaller build recipe for Minijmp. Used by .github/workflows/build.yml.
# Local build (in a clean virtual environment with requirements.txt and pyinstaller):
#     pyinstaller minijmp.spec --noconfirm
# Output: dist/Minijmp/ (Windows, Linux) or dist/Minijmp.app (macOS).
import os
import sys

ROOT = os.path.abspath(SPECPATH)
CODE = os.path.join(ROOT, 'code')
sys.path.insert(0, CODE)
from version import __version__  # noqa: E402

IS_MAC = sys.platform == 'darwin'
IS_WIN = sys.platform == 'win32'

# Data files read next to the modules at run time (paths built from __file__).
datas = [
    (os.path.join(CODE, 'help.json'), '.'),
    (os.path.join(CODE, 'tooltips.json'), '.'),
    (os.path.join(CODE, 'icon.png'), '.'),
]

# Packages the program never uses. Some get pulled in through optional imports
# of pandas, matplotlib or statsmodels and would add tens of MB.
excludes = [
    'pyarrow', 'IPython', 'jupyter', 'notebook', 'nbformat', 'ipykernel',
    'PyQt5', 'PyQt6', 'PySide2', 'PySide6', 'qtpy', 'wx', 'gi',
    'cv2', 'skimage', 'sklearn', 'torch', 'tensorflow', 'numba', 'llvmlite',
    'sqlalchemy', 'psycopg2', 'pymysql', 'tables', 'h5py', 'xarray', 'dask',
    'streamlit', 'pydeck', 'altair', 'bokeh', 'plotly',
    'sphinx', 'docutils', 'pytest', '_pytest', 'black', 'jedi', 'tornado',
    'matplotlib.backends.backend_qtagg', 'matplotlib.backends.backend_qt5agg',
    'matplotlib.backends.backend_wxagg', 'matplotlib.backends.backend_gtk3agg',
    'matplotlib.backends.backend_gtk4agg', 'matplotlib.backends.backend_webagg',
    'matplotlib.backends.backend_nbagg',
    'tkinter.test', 'lib2to3', 'pydoc_data',
]

a = Analysis(
    [os.path.join(CODE, 'MiniJMP.py')],
    pathex=[CODE],
    datas=datas,
    hiddenimports=['matplotlib.backends.backend_tkagg', 'PIL._tkinter_finder'],
    excludes=excludes,
    noarchive=False,
    optimize=1,  # drop asserts; keep docstrings (statsmodels/scipy read them)
)
pyz = PYZ(a.pure)

icon = os.path.join(ROOT, 'icon', 'icon_big.ico' if IS_WIN else 'icon_big.png')

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Minijmp',
    console=False,          # GUI program: no terminal window
    strip=False,            # strip breaks the patchelf-edited .so files of numpy/scipy wheels
    upx=False,              # releases are zipped anyway; UPX saves little and can break numpy/scipy libraries
    icon=icon,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name='Minijmp',
)

if IS_MAC:
    app = BUNDLE(
        coll,
        name='Minijmp.app',
        icon=icon,
        bundle_identifier='io.github.garrydu.minijmp',
        version=__version__,
        info_plist={
            'CFBundleShortVersionString': __version__,
            'NSHighResolutionCapable': True,
        },
    )
