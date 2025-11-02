# Duskbourne Life Survival Simulation - Construction Guide

## Overview

This is a comprehensive guide for setting up, understanding, and developing the Duskbourne 2D top-down life survival simulation. This project implements a sophisticated Entity Component System (ECS) architecture with procedural world generation, complex agent mechanics, and detailed crafting systems.

## Project Architecture

The project uses a modular ECS architecture organized into several key modules:

- **Archives**: Data persistence and state management
- **Components**: Modular pieces that define entity capabilities
- **Entities**: Game objects composed of components
- **Environment**: World simulation and physics
- **Systems**: Logic processors that operate on entities
- **Utilities**: Helper functions and configuration
- **Visuals**: Rendering and UI systems

## Prerequisites

- **Python 3.12** (as specified in user requirements)
- **Windows 11** (as specified in user requirements)
- **Visual Studio Code** (recommended IDE)
- **Git** for version control

## Step 1: Environment Setup

### 1.1 Install Python 3.12

```bash
# Download and install Python 3.12 from python.org
# Ensure it's added to PATH during installation
python --version  # Should show Python 3.12.x
```

### 1.2 Install Visual Studio Code

```bash
# Download from code.visualstudio.com
# Install Python extension
# Install Pylint extension for code quality
```

### 1.3 Set Up Git

```bash

git --version  # Verify installation
# Clone the repository or initialize in your project directory
```

## Step 2: Project Installation

### 2.1 Navigate to Project

```bash
cd "c:\Users\Devin\Documents\Lesssons\Duskbourne"
```

### 2.2 Create Virtual Environment

```bash
python -m venv venv
# Activate virtual environment
venv\Scripts\activate  # Windows
```

### 2.3 Install Dependencies

```bash
# Install from requirements.txt
pip install -r requirements.txt

# Or install individual key packages:
pip install pygame pymunk simpy mesa shapely numpy pandas
pip install pydantic py_trees transitions
pip install scikit-learn spacy networkx
```

### 2.4 Verify Installation

```python
# Test key imports
python -c "import pygame, pymunk, simpy, mesa; esper; print('Core dependencies installed successfully')"
```

## Step 3: Understanding the Project Structure

### 3.1 Key Directories

```files
source/
├── archives/       # Data persistence modules
├── components/     # ECS component definitions
├── entities/       # Entity compositions
├── environment/    # World simulation
├── systems/        # Game logic processors
├── utilities/      # Helper functions
└── visuals/        # Rendering systems
```

### 3.2 Component System Architecture

The project uses a modular component system where entities are composed of:

- **Agent Components**: Physical, mental, and social aspects
- **Flora Components**: Plant life and growth
- **Item Components**: Tools, resources, and objects
- **Liquid Components**: Water, potions, and fluids
- **Mineral Components**: Rocks, ores, and geological materials

## Step 4: Running the Simulation

### 4.1 Basic Execution

```python
# Run the main simulation
python source/main.py
```

### 4.2 Configuration

Edit `source/utilities/tome.py` to modify:

- World size and parameters
- Simulation speed and tick rate
- Initial agent and resource counts

### 4.3 Development Mode

```python
# Run with debug output
python source/main.py --debug

# Run with specific configuration
python source/main.py --config custom_config.json
```

## Step 5: Development Workflow

### 5.1 Code Organization

Each module follows a consistent pattern:
```python
# Example component structure
class ExampleComponent:
    def __init__(self, entity_id, parameter):
        self.entity_id = entity_id
        self.parameter = parameter

    def update(self, delta_time):
        # Component-specific logic
        pass
```

### 5.2 Adding New Components

1. Create component file in appropriate `source/components/` subdirectory
2. Define component class with required methods
3. Add to `__init__.py` exports
4. Register with entity factory

### 5.3 Creating New Systems

1. Create system file in `source/systems/`
2. Implement system class inheriting from base system
3. Add to main game loop in `main.py`

### 5.4 Testing Components

```python
# Create test script
import unittest
from source.components.agent.corpus import Corpus

class TestAgentComponents(unittest.TestCase):
    def test_agent_creation(self):
        # Test component functionality
        pass
```

## Step 6: Key Concepts and Mechanics

### 6.1 Entity Component System (ECS)

- **Entities**: Unique identifiers for game objects
- **Components**: Data and behavior containers
- **Systems**: Logic that processes entities with specific components

### 6.2 Agent Life Cycle

1. **Birth**: Agent created with initial DNA and traits
2. **Growth**: Trait evolution through life stages
3. **Interaction**: Social dynamics and relationship building
4. **Death**: Legacy system and reincarnation

### 6.3 World Simulation

1. **Tectonic Generation**: Procedural continent formation
2. **Climate Modeling**: Temperature, rainfall, and biome distribution
3. **Resource Distribution**: Plant, mineral, and water placement

### 6.4 Crafting System

- **Stations**: Anvil, Loom, Altar, Kiln, Mortar & Pestle, Crafting Table
- **Recipes**: Hierarchical crafting trees with dependencies
- **Materials**: Wood, stone, metal, fiber, clay, and magical components

## Step 7: Debugging and Development Tools

### 7.1 Logging System

```python
# Enable detailed logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Use project logging utilities
from source.utilities.scrying import debug_print
```

### 7.2 Visualization Tools

```python
# Access debugging visualization
from source.visuals.veil import render_debug_overlay
from source.visuals.focus import set_camera_position
```

### 7.3 Performance Monitoring

```python
# Monitor system performance
from source.utilities.ledger import get_system_stats
stats = get_system_stats()
```

## Step 8: Extension and Modification

### 8.1 Adding New Biomes

1. Define biome parameters in `source/environment/expanse.py`
2. Add flora/mineral resources to component definitions
3. Update rendering in `source/visuals/visage.py`

### 8.2 Implementing New Skills

1. Add skill definition to `source/components/agent/callings.py`
2. Create skill progression system in `source/systems/ascendance.py`
3. Add skill usage logic to `source/systems/praxis.py`

### 8.3 Creating New Items

1. Define item components in `source/components/item/`
2. Add crafting recipes to `source/utilities/grimoire.py`
3. Implement item behavior in `source/systems/concord.py`

## Step 9: Deployment and Distribution

### 9.1 Packaging

```bash
# Create standalone executable (if needed)
pip install pyinstaller
pyinstaller --onefile source/main.py
```

### 9.2 Documentation

- Update `this.md` for design changes
- Maintain `construction.md` for setup instructions
- Document APIs in component files

## Step 10: Troubleshooting

### 10.1 Common Issues

- **Import Errors**: Ensure virtual environment is activated
- **Performance Issues**: Adjust simulation parameters in `tome.py`
- **Rendering Problems**: Check Pygame installation and display settings

### 10.2 Getting Help

- Review `source/utilities/scrying.py` for debugging tools
- Check `source/archives/ledger.py` for system statistics
- Examine logs for detailed error information

## Advanced Development

### Modular Design Benefits

- **Maintainability**: Each system is isolated and testable
- **Extensibility**: New features can be added as new components
- **Performance**: Systems can be optimized independently

### Best Practices

- Follow existing naming conventions (snake_case for files/modules)
- Maintain component interfaces in `__init__.py` files
- Write tests for new components and systems
- Update documentation for public APIs

This construction guide provides a comprehensive foundation for understanding and developing the Duskbourne life survival simulation. The modular architecture allows for complex behaviors to emerge from simple, well-defined components working together.
