# API Documentation

This section indexes the public-facing modules and data contracts. Expand each section with detailed pages as APIs stabilize.

## Modules

- `src/core/ecs.py` — ECS orchestration, entity registry, component management
- `src/core/entity.py` — Entity model and lifecycle
- `src/utils/constants.py` — Global constants and configuration values

## Data Manifests

- `data/biomes/*.json` — Biome definitions
- `data/world/*.json` — World and weather configs
- `data/entities/*.json` — Entity and species manifests
- `data/resources/*.json` — Resource, materials, metals, stones

## Conventions

- All coordinates and sizes are in engine units unless noted.
- Time is measured in simulation ticks.
- JSON manifests must remain backward compatible within a minor version.

## Stability

- Alpha: APIs may change without deprecation.
- Beta: Changes require deprecation notice.
- Stable: SemVer, documented migration steps.
