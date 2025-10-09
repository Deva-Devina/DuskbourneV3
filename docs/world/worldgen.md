# World Generation

**Description:** Comprehensive documentation of the procedural world generation system
**Last Updated:** 2025-09-01

---

## Overview

The world generation system creates diverse, realistic worlds using procedural generation techniques. It combines multiple layers of simulation—tectonics, terrain shaping, erosion, climate, and biomes—to produce coherent landscapes that respond naturally to geographic and environmental factors.

> All generated worlds follow a strict 2:1 width-to-height ratio. The `world_size` parameter must always satisfy `width = 2 × height`.

---

## Input Parameters

| Parameter      | Type  | Description                      | Default / Range          |
| -------------------------- | ----------- | ----------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| **seed**       | int   | Random seed for deterministic generation              | N/A             |
| **world\_size**   | tuple (w,h) | Dimensions of the world in tiles (width = 2 × height; each array element corresponds to a tile) | Min: 512×256, Max: 2048×1024, Recommended: 1024×512 |
| **continents**    | int   | Number of continents to generate                | 3-4             |
| **plate\_count**     | int   | Number of tectonic plates                    | 5-10            |
| **perlin\_octaves**  | int   | Number of Perlin noise octaves for terrain               | 4-8             |
| **erosion\_steps**   | int   | Number of hydraulic/thermal erosion iterations              | 1000            |
| **temp\_gradient**   | float    | Base temperature gradient by latitude                 | 0.0-1.0            |
| **moisture\_bias**   | float    | Adjustment of moisture based on wind/terrain             | 0.0-1.0            |
| **biome\_weights**   | dict  | Weight of temperature, moisture, elevation               | {"temp":0.4,"moist":0.3,"elev":0.3}     |
| **polar\_ice**    | bool  | Whether to generate polar ice caps                 | True            |
| **ice\_extent**   | float    | Fraction of world height covered by ice at poles            | 0.1 (10% of height)         |
| **ice\_temp**     | float    | Temperature value for ice-covered tiles               | 0.0             |
| **ice\_influence\_radius** | int   | Number of tiles from ice edge affecting surrounding biome & moisture       | 10-50              |

---

## Generation Steps

### 1. Continent & Ocean Layout

* Generate a base mask of land vs. water using Voronoi diagrams or stochastic placement.
* Defines where continents and oceans are, without assigning elevation yet.

### 2. Tectonic Simulation

* Generate tectonic plates with movement vectors and boundaries.
* Interactions create major elevation features:

  * Convergent boundaries → mountains
  * Divergent boundaries → rifts and valleys
  * Transform boundaries → faults
* Produces coarse elevation arrays forming the "skeleton" of the world.

### 3. Coarse Terrain Shaping

* Apply multi-octave Perlin or Simplex noise modulated by tectonic elevations.
* Adds surface variation such as hills, plateaus, and minor valleys.
* Smooths jagged tectonic features without overriding realism.

### 4. Polar Ice Cap Placement

* Ice caps occupy northernmost and southernmost tiles based on `ice_extent`.
* Temperature clamped to `ice_temp` within ice-covered tiles.
* Surrounding tiles have modified moisture and biome influence according to `ice_influence_radius`.
* Sets the stage for tundra, boreal, and glacial zones.

### 5. Hydraulic & Thermal Erosion

* Simulate rivers, deltas, and sediment deposition.
* Ice caps influence erosion:

  * Glacial movement carves U-shaped valleys.
  * Runoff from ice sheets feeds rivers and lakes.

### 6. Climate & Moisture Simulation

* Calculate temperature and moisture arrays using latitude, elevation, wind, proximity to water, and ice influence.
* Ensures realistic climate zones and moisture gradients.

### 7. Fine Terrain Shaping

* Minor noise perturbations added for realism.
* Small hills, dunes, or rocky outcrops applied without breaking tectonic or ice features.

### 8. Biome Assignment

* Assign biomes based on weighted blending of:

  * Temperature
  * Moisture
  * Elevation
  * Slope

* Ice adjacency influences nearby biomes for smooth transitions.

* Weighted formula:

  ```text
  biome_score = w_temp * f(temp) + w_moisture * f(moisture) + w_elevation * f(elevation)
  ```

* Highest-scoring biome assigned per tile.

* Optional Perlin perturbation for natural irregularity.

---

## Step Dependencies

1. World Generation
   1. Overview
   2. Input Parameters
   3. Generation Steps
      1. Continent \& Ocean Layout
      2. Tectonic Simulation
      3. Coarse Terrain Shaping
      4. Polar Ice Cap Placement
      5. Hydraulic \& Thermal Erosion
      6. Climate \& Moisture Simulation
      7. Fine Terrain Shaping
      8. Biome Assignment
   4. Step Dependencies
   5. Technical Implementation
      1. Dependencies
      2. Data Structures
         1. World Map
         2. Tectonic Plates
   6. Output
   7. Optimization Notes
   8. Example Usage

> Each step produces arrays or metadata that feed into the next, ensuring a coherent, realistic world.

---

## Technical Implementation

### Dependencies

* `numpy`: array operations and random number generation
* `noise`: Perlin noise generation
* `opensimplex`: Simplex noise generation
* `world_constants`: game-specific constants and parameters
* `utils/progressbar`: progress tracking

### Data Structures

#### World Map

* 2D array of tiles; each element corresponds to a single tile.
* Each tile contains:

  * Elevation (-1.0 to 1.0)
  * Temperature (0.0 to 1.0)
  * Moisture (0.0 to 1.0)
  * Biome type
  * Metadata (fertility, resources, rivers, etc.)

#### Tectonic Plates

* List of plate objects, each with:

  * Boundary vertices
  * Movement vector
  * Elevation bias
  * Age

---

## Output

* `elevation_map`: 2D array of elevation values
* `temperature_map`: 2D array of temperature values
* `moisture_map`: 2D array of moisture values
* `biome_map`: 2D array of biome IDs
* `rivers`: list of river paths
* `settlement_locations`: potential settlement sites

---

## Optimization Notes

* Spatial partitioning for large worlds
* Level-of-detail for distant terrain
* Noise caching where possible
* Parallel processing for expensive operations

---

## Example Usage

```python
from world_generator import WorldGenerator
import matplotlib.pyplot as plt

# Enforce 2:1 aspect ratio
height = 512
width = height * 2
world_size = (width, height)

generator = WorldGenerator()
world = generator.generate(
 seed=42,
 world_size=world_size,
 polar_ice=True,
 ice_extent=0.1,
 ice_temp=0.0,
 ice_influence_radius=20
)

# Access arrays
elevation = world['elevation_map']
temperature = world['temperature_map']
moisture = world['moisture_map']
biomes = world['biome_map']
rivers = world['rivers']
settlements = world['settlement_locations']

# Optional: Apply ice cap effects explicitly
world = generator.apply_polar_ice(world)

# Visualize
plt.figure(figsize=(12,6))
plt.subplot(1,2,1)
plt.title("Temperature (with Ice Caps)")
plt.imshow(temperature, cmap='coolwarm')
plt.subplot(1,2,2)
plt.title("Biome Map")
plt.imshow(biomes)
plt.show()
```

---

This Markdown fully reflects a realism-first, 2:1 world generator with weighted biome blending, tectonics-first terrain, ice caps, erosion, and climate. Each step is logically connected, arrays correspond to tiles, and parameters are clearly documented for reproducible, coherent worlds.
