"""
To add to docs projects:

copy this link in Kate /home/jeff/.local/share/psi-docs/projects.json
"""


# -- Imports -----------------------------------------------------------------
import sphinx_bootstrap_theme
import os
import re
import clipboard
from datetime import datetime

# -- Version -------------------------------------------------------------
version_string = '0.0.0'
VERSION_FILE = '../versions.md'
with open(VERSION_FILE, 'r') as f_version:
    version_string = f_version.read()
version_re = r"^__version__ = ['\"]([^'\"]*)['\"]"
match = re.search(version_re, version_string, re.M)
if match:
    version_string = match.group(1)

# -- Project information -----------------------------------------------------
project = 'Textual'
year = datetime.now().strftime("%Y")
author = 'Jeff Watkins'
copyright = f'{year}, {author}. Version: {version_string}'
html_favicon = 'favicon.ico'


# -- General configuration ---------------------------------------------------
html_path = os.sep.join(['build', 'html', 'index.html'])
local_index_page = os.getcwd().replace('source', html_path)
html_favicon = 'favicon.ico'

## -- Output local path ---------------------------------------------------
print('-'*len(local_index_page))
print(local_index_page)
clipboard.copy(local_index_page)
print('-'*len(local_index_page))

## -- Parsers and extensions ---------------------------------------------------
extensions = [
    'recommonmark',
    'sphinx_markdown_tables',
    'sphinx_copybutton',
]

source_parsers = {'.md': 'recommonmark.parser.CommonMarkParser',}
source_suffix = {
    '.rst': 'restructuredtext',
    '.txt': 'markdown',
    '.md': 'markdown',
}

numfig = True
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
html_theme = 'bootstrap'
html_theme_path = sphinx_bootstrap_theme.get_html_theme_path()

html_static_path = ['_static']

html_css_files = [
    'css/custom.css',
]
