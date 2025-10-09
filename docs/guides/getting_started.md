# Getting Started

## Prerequisites

- Python 3.12+
- Git (optional, for cloning)

## Setup

1. Clone the repository:

```bash
git clone https://github.com/yourusername/duskbourne-division.git
cd duskbourne-division
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running

```bash
python run.py
```

## Testing

```bash
pytest -v
```

## Project Structure (brief)

- `src/` - game code (core, components, systems, utils)
- `data/` - game data manifests
- `docs/` - documentation
- `tests/` - test suite
- `scripts/` - helper scripts

## Troubleshooting

- Ensure the virtual environment is activated before running commands.
- Use `pip install -r requirements.txt --upgrade` if dependencies change.
