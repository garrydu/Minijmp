import pathlib
import re

project = 'Minijmp'
copyright = '2024-, Garry Du'
author = 'Garry Du'

# Single source of the version: code/version.py. Parsed as text, not
# imported, so the docs build needs nothing from the program itself.
_version_file = pathlib.Path(__file__).resolve().parent.parent / 'code' / 'version.py'
release = re.search(r"__version__\s*=\s*['\"]([^'\"]+)['\"]",
                    _version_file.read_text(encoding='utf-8')).group(1)
version = '.'.join(release.split('.')[:2])

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
]

html_theme = 'sphinx_rtd_theme'
html_logo = 'logo.png'
html_theme_options = {
    'logo_only': True,
    'display_version': False,
}


#  def setup(app):
#      app.add_css_file('css/custom.css')
