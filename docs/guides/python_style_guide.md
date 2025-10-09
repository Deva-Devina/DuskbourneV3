# 🐍 Python Style Guide

A set of conventions to ensure readability, consistency, and elegance in Python code.

## General Principles

Code should be readable first, clever second.

Prefer explicit over implicit; never hide meaning in obscurity.

Strive for simplicity with precision—brevity without mutilating clarity.

Follow PEP 8
 as foundation, extending where necessary.

## Naming Conventions

Ensure all names are meaningful and unique.

Modules & Packages: lowercase or lowercase_with_underscores

Classes: Capitalized if single word, otherwise PascalCase

Functions & Methods: lowercase if single word, otherwise snake_case

Variables: lowercase if single word, otherwise snake_case

Constants: UPPERCASE if single word, otherwise ALL_CAPS

Private members: _name or _snake_case

Internal use only (name-mangling): __name or __snake_case

Example (covering all cases):

```python
# Constants
PI = 3.14159
MAX_MANA = 100
# Module-level variable
mana_pool = 50
# Private variable
_private_counter = 0
# Strongly private (name-mangled)
__internal_secret = "forbidden knowledge"
# Class
class DarkWizard:
	"""Represents a wielder of the forbidden arts."""
	# Constant inside a class
	TITLE = "Archmage"
	# Variable inside a class
	spellbook = []
	# Private member
	_familiar = "Crow"
	# Strongly private member
	__soul_stone = None
	def cast_spell(self, spell_name: str, target: str) -> str:
		"""Cast a spell at the given target."""
		return f"{self.TITLE} casts {spell_name} at {target}!"
	def _prepare_ritual(self):
		"""Private helper method."""
		return "Chanting begins..."
```

## Code Layout

### Indentation

Only use tabs.

Never use spaces for indentation.

### Line Length

Max line length: 88 characters (Black-compatible).

### Blank Lines

Two blank lines between top-level definitions (classes, functions).

One blank line between methods.

No blank lines between variables, constants, and private members.

Two blank lines between imports and code.

One blank line between import groups.

### Imports

Always at the top of the file.

Group in order:

Standard library

Third-party libraries

Local application imports

Use absolute imports, not relative ones.

```python
import os
import sys
import numpy as np
import requests
from myproject.module import DarkWizard
```

### Strings

Use double quotes (") for consistency.

Use single quotes only if it improves readability.

Use triple double quotes for docstrings.

```python
spell = "Necromantic surge"
doc = """This function summons forth shadow and flame."""
```

### Comments & Documentation

#### Inline Comments

Be concise and meaningful.

mana -= cost  # reduce mana after casting

#### Docstrings

Use """triple double quotes""".

Follow PEP 257.

Always describe purpose, parameters, and return values.


```python
def raise_dead(count: int) -> list[str]:
	"""
	Raise undead minions from the abyss.
	Args:
		count (int): Number of corpses to reanimate.
Returns:
	list[str]: List of summoned undead minions.
"""
return ["Skeleton" for _ in range(count)]```

### Type Hints

Always use type hints.

Use Optional[] for nullable types.

Use Union[] when multiple types possible.

Prefer modern style: list[str] over List[str].

### Error Handling

Use exceptions for exceptional conditions only.

Never silence errors.

```python
try:
	ritual.start()
except RitualError as e:
	log.error(f"Failed to complete ritual: {e}")
```

### Code Style Tools

Black – auto-formatting.

isort – import sorting.

flake8 or ruff – linting.

mypy – type checking.

### Testing

Use pytest.

Test functions should be named: test_function_behavior.

Keep tests simple and deterministic.

```python
def test_raise_dead_creates_skeletons():
	undead = raise_dead(3)
	assert undead == ["Skeleton", "Skeleton", "Skeleton"]
```

### Project Structure

```
project/
├── src/
│   └── package/
│	   ├── __init__.py
│	   └── module.py
├── tests/
│   └── test_module.py
├── pyproject.toml
└── requirements.txt
```