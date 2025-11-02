# Basic Application

## Setup

    .
    ├── justfile
    ├── pyproject.toml
    ├── README.md
    ├── src
    │   └── basic-app
    │       ├── constants.py
    │       ├── forms
    │       │   ├── application.tcss
    │       │   ├── frm_main.py
    │       └── main.py
    └── uv.lock


```bash
uv add textual && uv add textual-dev
```

## justfile

```bash
list:
    just --list

run:
    uv run src/rota/main.py

dev:
    uv run textual run --dev src/rota/main.py

console:
    uv run textual console

serve:
    uv run textual serve src/rota/main.py


test:
    uv run -m pytest
```

## main.py

```python
from rota.forms.frm_main import MainFrame


def main() -> None:
    app = MainFrame()
    app.run()


if __name__ == "__main__":
    main()
```

## frm_main.py

```python
from textual.app import App
from textual.widgets import Static, Label

from rota.constants import CSS_FILE


class MainFrame(App):
    CSS_PATH = CSS_FILE

    def compose(self):
        yield Static(
            "Directors' Rota",
            classes="banner")
```

## css

```css
Screen {
    background: #ccc;
}

Static {
    border: solid white;
    padding: 1 1;
    margin: 2 2;
    text-align: center;
}

.banner {
    color: black;
    border: #ccc;
}
```
