# Tamil Text Masking

A simple Python script to mask Tamil text (and other Unicode text), correctly handling complex grapheme clusters (where multiple Unicode code points represent a single visual character).

## Prerequisites

You need [uv](https://github.com/astral-sh/uv) installed on your system.
If you don't have it, you can install it via:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
*(On macOS/Linux. For Windows, check the uv documentation).*

## Running the Script

`uv` handles the virtual environment and dependencies for you automatically.

### Option 1: The easiest way
Just run the script with `uv run`. `uv` will automatically read the dependencies from `pyproject.toml`, set up a virtual environment if needed, and execute the code.

```bash
uv run main.py
```

### Option 2: Using the virtual environment explicitly

If you prefer to activate the virtual environment and run python directly:

1. Create/sync the virtual environment and install dependencies:
   ```bash
   uv sync
   ```
2. Activate the virtual environment:
   ```bash
   # On macOS/Linux:
   source .venv/bin/activate
   
   # On Windows:
   # .venv\Scripts\activate
   ```
3. Run the script:
   ```bash
   python main.py
   ```
4. When you are done, you can deactivate the virtual environment:
   ```bash
   deactivate
   ```
