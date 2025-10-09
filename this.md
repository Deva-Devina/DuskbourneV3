# Duskbourne Divide

## Overview

This document outlines the design for a 2D top-down life survival simulation game. The game features procedural world generation, detailed biome definitions, complex agent mechanics, and a rich crafting system. The simulation is built using Python and TypeScript, with Pygame and PyBox2D for physics and rendering.

### Tectonic Plates and Elevation

- **Tectonic Plates**: Represented as polygons with velocity vectors.
  - Each plate has an ID, polygon shape, velocity vector, and type (continental or oceanic).
  - Collisions between plates result in subduction, ridge formation, or transform boundaries.
  - Elevation is updated based on collision intensity and height factors.
- **Elevation Map**: Influences the formation of mountain ranges, valleys, basins, and continental shapes.
  - Elevation is calculated using Perlin noise and tectonic interactions.
  - Temperature is influenced by latitude, elevation, and seasonal variations.

### Climate and Environment

- **Polar Ice Caps**: Distribution and melting patterns based on temperature and latitude.
  - Ice caps form in polar latitudes (>60°) with temperatures below 0°C.
  - Ice melts and fills rivers based on temperature changes.
- **Wind Currents and Temperature Gradients**: Affect climate and weather patterns.
  - Wind currents influence temperature gradients and weather patterns.
  - Temperature gradients affect biome placement and resource distribution.
- **Water Flow**: Simulate river pathing from mountain runoff, lake formation in basins, and overall water flow.
  - Rivers flow downhill based on elevation maps.
  - Flow volume is proportional to rainfall and upstream contributions.

### Biome Definitions

Biomes are procedurally placed based on temperature, latitude, moisture, and elevation. Each biome has specific characteristics and resources.

| Biome              | Temp Range (°C) | Latitude Range | Moisture Range | Elevation Range (m) | Notes |
|--------------------|-----------------|----------------|----------------|---------------------|-------|
| Boreal Forest 🌲   | -10 to 15       | 50 to 70       | 0.40 to 0.60   | 200 to 1500         | Cold, wet, low to mid elevations |
| Deciduous Forest 🍂 | 0 to 25         | 30 to 60       | 0.50 to 0.80   | Up to 1200          | Mild, moderately wet lowlands |
| Rainforest 🌴      | 24 to 30        | 0 to 15        | 0.80 to 1.00   | Under 1000          | Hot, very wet lowlands |
| Tundra ❄️          | -30 to 5        | 60 to 80       | 0.20 to 0.50   | Up to 1000          | Cold, sparse moisture, low to mid elevations |
| Steppe 🌾          | -5 to 25        | 40 to 60       | 0.20 to 0.40   | 200 to 1500         | Temperate grasslands with seasonal extremes |
| Savanna 🦒         | 20 to 30        | 10 to 20       | 0.30 to 0.60   | Up to 1200          | Hot grasslands with seasonal rains |
| Polar Desert 🏔️    | -50 to 0        | 70 to 90       | 0.00 to 0.20   | Up to 3000          | Frozen barren, very dry, low to mid elevations |
| Semi-Arid Desert   | -5 to 20        | 30 to 50       | 0.10 to 0.30   | 500 to 2000         | Hot, dry with more moisture than typical deserts |
| Sand Desert 🏜️     | 20 to 45        | 15 to 30       | 0.00 to 0.15   | Under 1000          | Hot, dry with minimal moisture |
| Heaths             | 5 to 20         | 45 to 60       | 0.40 to 0.70   | 100 to 1000         | Moderate moisture, mid elevations |
| Chaparrals         | 10 to 30        | 30 to 40       | 0.30 to 0.50   | 100 to 1200         | Dry, Mediterranean-like climate |
| Swamps 🌿          | 5 to 30         | 0 to 50        | 0.70 to 1.00   | 0 to 200            | Hot, waterlogged lowlands with high humidity |
| Oceans             | -2 to 30        | N/A            | 1.00           | 200 to 10,000       | Marine environments with varying depths |
| Coastal Areas      | 0 to 30         | 0 to 60        | 0.50 to 1.00   | 0 to 200            | Dunes, cliffs, beaches, estuaries, and tidal patterns shaped by wind |

### Biome Groups

- **Forests**: Boreal, Deciduous, Rainforest
- **Grasslands**: Steppe, Savanna
- **Deserts**: Polar, Semi-Arid, Sand
- **Wetlands**: Swamp
- **Highlands**: Tundra, Heath
- **Rocklands**: Chaparral
- **Coastal**: Ocean, Coastal

### Biome Details

#### Boreal Forest 🌲

- **Tree**:
  - Height: 48–80px
  - Density: Medium-high
  - Bloom: Spring
  - Edible Yield: Low
  - Yield: Hard Pine Wood, Amber Resin, Frost Needles
  - Magic Affinity: ❄️ Frost, 🛡️ Endurance
  - Hardness: 7
  - Regrowth: 120–180 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate–Wet
  - Elevation: Lowland to Highland
  - Temperature: -20°C to 10°C
  - Crafting: Structure frames, tool wood, resin for potions, incense
- **Bush**:
  - Height: 8–12px
  - Density: High
  - Bloom: Early Summer
  - Edible Yield: Medium
  - Yield: Snow Berries, Shadowfruit, Knotted Twigs
  - Magic Affinity: 🌘 Shadows, 👁️ Clarity
  - Hardness: 2
  - Regrowth: 45–60 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland–Highland
  - Temperature: -10°C to 12°C
  - Crafting: Dyes, preserves, elixirs
- **Flower**:
  - Height: 10–16px
  - Density: Sparse
  - Bloom: Mid Summer
  - Edible Yield: Low
  - Yield: Ice Petals, Dream Blooms
  - Magic Affinity: 🌙 Dreams, 🔮 Insight
  - Hardness: 1
  - Regrowth: 30–50 days
  - Rarity: Uncommon
  - Toxicity: Mild
  - Soil Moisture: Dry–Moderate
  - Elevation: Highland–Alpine
  - Temperature: -5°C to 10°C
  - Crafting: Dream potions, oils
- **Vegetable**:
  - Height: 12–24px
  - Density: Medium
  - Growth Cycle: 60 days
  - Edible Yield: Root
  - Yield: Root Tubers, Winter Greens
  - Magic Affinity: ❄️ Frost, 🌱 Growth
  - Hardness: 3
  - Regrowth: Multiple Harvests
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: -10°C to 10°C
  - Crafting: Food, medicine
- **Vine / Fiber Plant**:
  - Length: 20–30px
  - Spread: Climbing
  - Growth Cycle: 45 days
  - Edible Yield: None
  - Fiber Yield: Medium
  - Yield: Frost Vines, Snowflax
  - Magic Affinity: ❄️ Frost, 🌱 Growth
  - Flexibility: 7
  - Regrowth: 30 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: -10°C to 10°C
  - Crafting: Rope, cloth

#### Deciduous Forest 🍂

- **Tree**:
  - Height: 64–96px
  - Density: Medium
  - Bloom: Spring/Fall
  - Edible Yield: Medium
  - Yield: Maple Wood, Sweet Sap, Autumn Leaves
  - Magic Affinity: 🛡️ Protection, 🌀 Memory
  - Hardness: 8
  - Regrowth: 200–300 days
  - Rarity: Common
  - Toxicity: Mild
  - Soil Moisture: Moderate
  - Elevation: Lowland–Highland
  - Temperature: 5–25°C
  - Crafting: Furniture, leather prep, food, memory rituals
- **Bush**:
  - Height: 16–24px
  - Density: Medium
  - Bloom: Late Spring
  - Edible Yield: High
  - Yield: Plump Berries, Amberfruit, Fragrant Twigs
  - Magic Affinity: 🧠 Wisdom, 🔆 Energy
  - Hardness: 3
  - Regrowth: 90–120 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: 8–24°
  - Crafting: Food, stimulant teas, carved charms
- **Flower**:
  - Height: 12–20px
  - Density: Moderate
  - Bloom: Spring
  - Edible Yield: Low
  - Yield: Velvet Petals, Healing Blooms
  - Magic Affinity: 💖 Restoration, 🍃 Nature
  - Hardness: 1
  - Regrowth: 50–80 days
  - Rarity: Uncommon
  - Toxicity: Mild
  - Soil Moisture: Moist
  - Elevation: Lowland–Highland
  - Temperature: 7–22°C
  - Crafting: Healing salves, antiseptics, rituals
- **Vegetable**:
  - Height: 12–24px
  - Density: Medium
  - Growth Cycle: 60 days
  - Edible Yield: Leaf
  - Yield: Forest Squash, Wild Root
  - Magic Affinity: 🍃 Nature, 🌱 Growth
  - Hardness: 4
  - Regrowth: Multiple Harvests
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: 5–25°C
  - Crafting: Food, medicine
- **Vine / Fiber Plant**:
  - Length: 20–30px
  - Spread: Climbing
  - Growth Cycle: 60 days
  - Edible Yield: None
  - Fiber Yield: Medium
  - Yield: Woodland Vines, Leaffiber
  - Magic Affinity: 🍃 Nature, 🌱 Growth
  - Flexibility: 8
  - Regrowth: 30 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: 5–25°C
  - Crafting: Rope, cloth

#### Tropical Rainforest 🌴

- **Tree**:
  - Height: 128–160px
  - Density: High
  - Bloom: Spring
  - Edible Yield: Medium
  - Yield: Jungle Hardwood, Sun Sap, Mist Leaves
  - Magic Affinity: 🌞 Sunlight, 🌱 Growth
  - Hardness: 9
  - Regrowth: 180–240 days
  - Rarity: Uncommon
  - Toxicity: Mild
  - Soil Moisture: Wet
  - Elevation: Lowland
  - Temperature: 20–30°C
  - Crafting: Furniture, exotic wood, potion bases, clothing
- **Bush**:
  - Height: 16–24px
  - Density: Medium
  - Bloom: Year-round
  - Edible Yield: High
  - Yield: Exotic Berries, Spiked Pods, Fragrant Shoots
  - Magic Affinity: 🧠 Focus, 🧘 Balance
  - Hardness: 4
  - Regrowth: 90–120 days
  - Rarity: Uncommon
  - Toxicity: None
  - Soil Moisture: High
  - Elevation: Lowland
  - Temperature: 18–28°
  - Crafting: Beverages, trade goods
- **Flower**:
  - Height: 6–10px
  - Density: Low
  - Bloom: Spring
  - Edible Yield: Low
  - Yield: Radiant Blooms, Serenity Blossoms
  - Magic Affinity: 🌙 Serenity, 💫 Beauty
  - Hardness: 1
  - Regrowth: 45–60 days
  - Rarity: Rare
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: 20–30°C
  - Crafting: Elixirs, exotic dyes, perfumes
- **Vegetable**:
  - Height: 12–24px
  - Density: Medium
  - Growth Cycle: 60 days
  - Edible Yield: Root
  - Yield: Rainroot, Jungle Greens
  - Magic Affinity: 🌱 Growth, 🌞 Sunlight
  - Hardness: 4
  - Regrowth: Multiple Harvests
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: High
  - Elevation: Lowland
  - Temperature: 20–30°C
  - Crafting: Food, medicine
- **Vine / Fiber Plant**:
  - Length: 30–40px
  - Spread: Climbing
  - Growth Cycle: 60 days
  - Edible Yield: None
  - Fiber Yield: High
  - Yield: Lianas, Silkgrass
  - Magic Affinity: 🌱 Growth, 🌞 Sunlight
  - Flexibility: 9
  - Regrowth: 30 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: High
  - Elevation: Lowland
  - Temperature: 20–30°C
  - Crafting: Rope, cloth

#### Tundra ❄️

- **Tree**:
  - Height: 48–72px
  - Density: Sparse
  - Bloom: Summer
  - Edible Yield: Low
  - Yield: Coldwood, Ice Sap, Snow Bark
  - Magic Affinity: ❄️ Frost, 🛡️ Endurance
  - Hardness: 6
  - Regrowth: 100–140 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland–Highland
  - Temperature: -15°C to 10°C
  - Crafting: Resin, firewood, tools
- **Bush**:
  - Height: 8–12px
  - Density: Medium
  - Bloom: Late Spring
  - Edible Yield: Low
  - Yield: Frozen Berries, Hard Pods, Low Twigs
  - Magic Affinity: ❄️ Frost, 🌬️ Wind
  - Hardness: 3
  - Regrowth: 45–60 days
  - Rarity: Common
  - Toxicity: Mild
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: -10°C to 15°C
  - Crafting: Medicinal oils, dyes
- **Flower**:
  - Height: 8–12px
  - Density: Sparse
  - Bloom: Early Spring
  - Edible Yield: Low
  - Yield: Frost Blooms, Wind Petals
  - Magic Affinity: 🌙 Dreaming, ❄️ Cold
  - Hardness: 1
  - Regrowth: 30–50 days
  - Rarity: Uncommon
  - Toxicity: Mild
  - Soil Moisture: Moist–Wet
  - Elevation: Highland–Alpine
  - Temperature: -5°C to 10°C
  - Crafting: Medicinal teas, healing potions
- **Vegetable**:
  - Height: 12–24px
  - Density: Medium
  - Growth Cycle: 60 days
  - Edible Yield: Root
  - Yield: Arctic Root, Tundra Greens
  - Magic Affinity: ❄️ Frost, 🌱 Growth
  - Hardness: 4
  - Regrowth: Multiple Harvests
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: -15°C to 10°C
  - Crafting: Food, medicine
- **Vine / Fiber Plant**:
  - Length: 20–30px
  - Spread: Climbing
  - Growth Cycle: 60 days
  - Edible Yield: None
  - Fiber Yield: Medium
  - Yield: Snowvines, Coldflax
  - Magic Affinity: ❄️ Frost, 🌱 Growth
  - Flexibility: 8
  - Regrowth: 30 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: -15°C to 10°C
  - Crafting: Rope, cloth

#### Steppe 🌾

- **Tree**:
  - Height: 48–72px
  - Density: Sparse
  - Bloom: Summer
  - Edible Yield: Low
  - Yield: Windwood, Grass Sap, Dry Bark
  - Magic Affinity: 🌪️ Wind, 🔥 Heat
  - Hardness: 6
  - Regrowth: 100–140 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland–Highland
  - Temperature: 10–30°C
  - Crafting: Crafting wood, fuel, herbal medicine
- **Bush**:
  - Height: 12–20px
  - Density: High
  - Bloom: Late Spring
  - Edible Yield: Low
  - Yield: Tart Berries, Season Pods, Knotted Twigs
  - Magic Affinity: 🌿 Renewal, ⚡ Energy
  - Hardness: 3
  - Regrowth: 50–80 days
  - Rarity: Common
  - Toxicity: Mild
  - Soil Moisture: Low
  - Elevation: Lowland–Highland
  - Temperature: 15–25°C
  - Crafting: Medicine, aromatic oils, rituals
- **Flower**:
  - Height: 16–32px
  - Density: Low
  - Bloom: Summer
  - Edible Yield: High
  - Yield: Vital Blooms, Sun Petals
  - Magic Affinity: ☀️ Vitality, 🍃 Growth
  - Hardness: 2
  - Regrowth: 40–60 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: 10–30°C
  - Crafting: Cooking oils, potions, dyes

#### Savanna 🦒

- **Tree**:
  - Height: 96–128px
  - Density: Sparse
  - Bloom: Summer
  - Edible Yield: Medium
  - Yield: Heatwood, Golden Sap, Thorn Bark
  - Magic Affinity: 🔥 Endurance, 💨 Winds
  - Hardness: 9
  - Regrowth: 180–240 days
  - Rarity: Uncommon
  - Toxicity: Mild
  - Soil Moisture: Moderate
  - Elevation: Lowland
  - Temperature: 25–40°C
  - Crafting: Wood for crafting, food
- **Bush**:
  - Height: 12–16px
  - Density: High
  - Bloom: Spring
  - Edible Yield: Low
  - Yield: Spiny Berries, Season Pods, Low Shoots
  - Magic Affinity: 🌀 Memory, 🌞 Growth
  - Hardness: 3
  - Regrowth: 90–120 days
  - Rarity: Common
  - Toxicity: Mild
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 25–40°C
  - Crafting: Herbal medicine, fibers
- **Flower**:
  - Height: 8–12px
  - Density: Moderate
  - Bloom: Spring
  - Edible Yield: Medium
  - Yield: Vital Blooms, Summer Petals
  - Magic Affinity: 🌞 Vitality, 🛡️ Protection
  - Hardness: 1
  - Regrowth: 50–70 days
  - Rarity: Common
  - Toxicity: Mild
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 20–35°C
  - Crafting: Healing salves, decorative items

#### Polar Desert 🏔️

- **Tree**:
  - Height: 48–80px
  - Density: Sparse
  - Bloom: Spring
  - Edible Yield: High
  - Yield: Glacier Wood, Clear Sap, Frost Bark
  - Magic Affinity: ❄️ Frost, 🛡️ Endurance
  - Hardness: 7
  - Regrowth: 120–150 days
  - Rarity: Uncommon
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Food, ropes, shelter materials
- **Bush**:
  - Height: 12–16px
  - Density: Medium
  - Bloom: Summer
  - Edible Yield: High
  - Yield: Ice Berries, Hard Pods, Short Shoots
  - Magic Affinity: 🌬️ Wind, ❄️ Frost
  - Hardness: 5
  - Regrowth: 80–120 days
  - Rarity: Common
  - Toxicity: Mild (spines)
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Food, medicinal potions, trade goods
- **Flower**:
  - Height: 8–12px
  - Density: Sparse
  - Bloom: Spring
  - Edible Yield: Low
  - Yield: Snow Petals, Crystal Blooms
  - Magic Affinity: ❄️ Frost, 🌌 Illusion
  - Hardness: 1
  - Regrowth: 30–60 days
  - Rarity: Rare
  - Toxicity: None
  - Soil Moisture: Very Low
  - Elevation: Lowland
  - Temperature: 25–40°C
  - Crafting: Herbal teas, medicinal potions
- **Vegetable**:
  - Height: 12–24px
  - Density: Medium
  - Growth Cycle: 60 days
  - Edible Yield: Root
  - Yield: Frozen Root, Cold Greens
  - Magic Affinity: ❄️ Frost, 🌱 Growth
  - Hardness: 4
  - Regrowth: Multiple Harvests
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Food, medicine
- **Vine / Fiber Plant**:
  - Length: 20–30px
  - Spread: Climbing
  - Growth Cycle: 60 days
  - Edible Yield: None
  - Fiber Yield: Medium
  - Yield: Frost Vines, Iceflax
  - Magic Affinity: ❄️ Frost, 🌱 Growth
  - Flexibility: 8
  - Regrowth: 30 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Rope, cloth

#### Desert 🏜️

- **Tree**:
  - Height: 48–80px
  - Density: Sparse
  - Bloom: Spring
  - Edible Yield: High
  - Yield: Sandwood, Cactus Sap, Dry Bark
  - Magic Affinity: 🔥 Heat, 💨 Wind
  - Hardness: 7
  - Regrowth: 120–150 days
  - Rarity: Uncommon
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Food, ropes, shelter materials
- **Bush**:
  - Height: 12–16px
  - Density: Medium
  - Bloom: Summer
  - Edible Yield: High
  - Yield: Spiny Pods, Desert Berries, Low Shoots
  - Magic Affinity: 🌞 Vitality, 🌵 Resilience
  - Hardness: 5
  - Regrowth: 80–120 days
  - Rarity: Common
  - Toxicity: Mild (spines)
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Food, medicinal potions, trade goods
- **Flower**:
  - Height: 8–12px
  - Density: Sparse
  - Bloom: Spring
  - Edible Yield: Low
  - Yield: Heat Blooms, Dust Petals
  - Magic Affinity: 🌞 Vitality, 🔮 Focus
  - Hardness: 1
  - Regrowth: 30–60 days
  - Rarity: Rare
  - Toxicity: None
  - Soil Moisture: Very Low
  - Elevation: Lowland
  - Temperature: 25–40°C
  - Crafting: Herbal teas, medicinal potions
- **Vegetable**:
  - Height: 12–24px
  - Density: Medium
  - Growth Cycle: 60 days
  - Edible Yield: Root
  - Yield: Cactus Flesh, Desert Root
  - Magic Affinity: 🔥 Heat, 🌵 Resilience
  - Hardness: 4
  - Regrowth: Multiple Harvests
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Food, medicine
- **Vine / Fiber Plant**:
  - Length: 20–30px
  - Spread: Climbing
  - Growth Cycle: 60 days
  - Edible Yield: None
  - Fiber Yield: Medium
  - Yield: Dune Vines, Sandflax
  - Magic Affinity: 🔥 Heat, 🌵 Resilience
  - Flexibility: 7
  - Regrowth: 30 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Low
  - Elevation: Lowland
  - Temperature: 30–50°C
  - Crafting: Rope, cloth

#### Swamp 🌿

- **Tree**:
  - Height: 64–96px
  - Density: Medium
  - Bloom: Spring
  - Edible Yield: Low
  - Yield: Wetwood, Bog Sap, Moss Bark
  - Magic Affinity: 🌙 Divination, 💧 Water
  - Hardness: 7
  - Regrowth: 120–180 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Very Wet
  - Elevation: Lowland
  - Temperature: 10–25°C
  - Crafting: Baskets, water-ritual charms, medicine (salicin bark)
- **Bush**:
  - Height: 12–20px
  - Density: High
  - Bloom: Summer
  - Edible Yield: Medium
  - Yield: Bogfruit, Swamp Pods, Mire Shoots
  - Magic Affinity: 🌱 Growth, 🛡️ Shelter
  - Hardness: 2
  - Regrowth: 30–50 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Very Wet
  - Elevation: Lowland
  - Temperature: 10–25°C
  - Crafting: Fibers, food, padding materials
- **Flower**:
  - Height: 16–24px
  - Density: Low
  - Bloom: Summer
  - Edible Yield: Low
  - Yield: Flow Blooms, Mire Petals
  - Magic Affinity: 👁️ Wisdom, 🌊 Flow
  - Hardness: 1
  - Regrowth: 40–60 days
  - Rarity: Uncommon
  - Toxicity: Mild
  - Soil Moisture: Wet
  - Elevation: Lowland
  - Temperature: 12–25°C
  - Crafting: Dyes, divination inks

#### Coral Reef 🪸

- **Structure**:
  - Height: 16–48px
  - Density: High
  - Growth: Year-Round
  - Edible Yield: None
  - Yield: Reef Stone, Sea Pods
  - Magic Affinity: 🌀 Memory, 🌊 Flow
  - Hardness: 7
  - Regrowth: Slow (200–400 days)
  - Rarity: Common
  - Toxicity: None (some species sting)
  - Soil Moisture: Marine
  - Elevation: Shallow Sea
  - Temperature: 20–30°C
  - Crafting: Pigments, alchemical reagents, jewelry
- **Bush-Analogue**:
  - Height: 32–64px
  - Density: High
  - Bloom: Year-Round
  - Edible Yield: High
  - Yield: Ocean Shoots, Wave Grass
  - Magic Affinity: 🌱 Renewal, 🏊 Agility
  - Hardness: 1
  - Regrowth: 20–40 days
  - Rarity: Common
  - Toxicity: None
  - Soil Moisture: Marine
  - Elevation: Shallow Sea
  - Temperature: 15–25°C
  - Crafting: Food, fibers, potion thickener
- **Flower-Analogue**:
  - Height: 8–16px
  - Density: Medium
  - Bloom: Year-Round
  - Edible Yield: None
  - Yield: Pearl Blooms, Tide Petals
  - Magic Affinity: 🌌 Illusion, 🌀 Charm
  - Hardness: 1
  - Regrowth: 60–90 days
  - Rarity: Rare
  - Toxicity: Mild sting
  - Soil Moisture: Marine
  - Elevation: Shallow Sea
  - Temperature: 20–30°C
  - Crafting: Illusion charms, ritual toxins

## Agent Mechanics

### DNA and Traits

- **DNA**: Determines physical stats and modular visual appearance.
  - Body type, facial structure, tail and ear types, hairstyle and color, skin tone, and layered clothing.
  - DNA affects physical stats such as height, build, limb length, tail length, skin color, hair color, eye color, strength, stamina, speed, and perception.
- **Traits**: Influence behavior and interactions.
  - Traits evolve across ten life stages: temperament, interaction, emotion, cognition, socialization, identity, purpose, morals, perspective, and legacy.
  - Each life stage has specific trait groups that define the agent's behavior and interactions.

### Emotional and Behavioral Systems

- **Visible Needs**: Health, Thirst, Hunger, Energy, Bladder, Mana, Hygiene, Social
  - Each need has min/max values, decay rates, urgency priorities, and specific consequences when unmet.
  - Example: Thirst decays fastest, Mana fuels spellcraft, Stress reduces focus, Social affects morale.
- **Hidden Needs**: Temperature, Pain, Sanity, Stress, Morale, Motivation, Focus, Enjoyment
  - Hidden needs affect the agent's overall well-being and behavior.
- **Emotional System**: Uses the PAD model (Valence, Arousal, Dominance) to simulate emotions and moods.
  - Emotions are short-term spikes influenced by drives and events.
  - Mood is the rolling average of emotions, providing inertia and modulating how events are interpreted.
  - Personality defines baselines and biases for emotional responses.

### Stats and Skills

- **Core Stats**: Stamina, Strength, Dexterity, Perception, Willpower
  - Stamina: Slows hunger decay.
  - Strength: Affects physical power and carrying capacity.
  - Dexterity: Influences agility and precision.
  - Perception: Affects sensory acuity and awareness.
  - Willpower: Buffers stress and influences mental fortitude.
- **Advanced Stats**: Endurance, Prowess, Finesse, Conviction, Vitality
  - Endurance: Strength + Stamina
  - Prowess: Strength + Dexterity
  - Finesse: Dexterity + Perception
  - Conviction: Willpower + Perception
  - Vitality: Stamina + Willpower
- **Derived Stats**: Health, Mana, Vigilance, Intuition, Resilience
  - Health: (Endurance + Vitality) × 10
  - Mana: (Conviction + Finesse) × 10
  - Vigilance: Vitality + Finesse
  - Intuition: Conviction + Finesse
  - Resilience: Endurance + Vitality
- **Skills**: Farming, Mining, Charisma, Logging, Foraging, Combat, Smithing, Cooking, Healing, Carpentry, Taming, Tracking, Tailoring, Crafting, Engineering, Spellcraft, Alchemy, Navigation, Negotiation, Leadership, Deception, Bartering, Observation, Design, Tactics, Stealth, Performance, Communication, Earthwork, Masonry, Architecture, Accounting, First Aid, Spiritual Healing
  - Each skill has a primary stat, decay rate, XP tiers (0→100), synergies with others, and actions that improve them.

### Social Dynamics

- **Relationships**: Parent, friend, rival, mentor, betrayer
  - Relationships are shaped by memory, gossip, and observed behavior.
  - Relationships are dynamic and can change over time.
  - Each relationship has a level of closeness and a level of trust, each of which can be either positive or negative.
  - Relationships can be romantic, familial, or social.
  - Agents form and break relationships based on compatibility and shared experiences.
- **Reputation**: Influences how agents are perceived by others.
  - Gossip spreads information about an agent's actions and interact
  - Reputation is affected by actions, interactions, and observed behavior.
- **Reproduction**: Offspring inherit DNA and traits from parents.
  - If two agents of opposite sex share a strong bond, they can declare their bond publicly and reproduce.
  - Children inherit DNA from both parents and are raised by their parents and other agents.
  - Children are taught by parents and other agents via direct instruction and observation.

## Crafting System

### Crafting Stations

- **Anvil**: For metalworking and forging tools, weapons, and armor.
- **Loom**: For weaving fibers into cloth, cords, and magical fabrics.
- **Altar**: For magical crafting, potion brewing, enchanting, and rituals.
- **Kiln/Furnace**: For pottery and metal smelting.
- **Mortar & Pestle**: For grinding ingredients for potions, dyes, and powders.
- **Crafting Table**: Central station for combining raw materials into tools, furniture, weapons, clothing, and simple magical items.

### Crafting Recipes

#### Wood & Plant Family

- **Stick**:
  - +Sharp Stone → Sharpened Stick (crude weapon)
  - +Resin → Crude Torch
  - +Cord → Crude Handle
  - +String → Bow Shaft
  - +Twist → Whip / Binding Strap
- **Twigs / Bark Strips**:
  - +Twist → Fiber Bundle
  - +Resin → Herbal Poultice Base
- **Log**:
  - +Axe → Split Log / Firewood
  - +Saw → Plank
  - +Fire → Charcoal
  - +Fiber → Rope Reinforced Beam
- **Plank**:
  - +Carving Tool → Handle / Pole / Board
  - +Cord / Nails → Furniture, Shield, Chest
  - +Resin + Fire → Waterproofed Plank (Boat Frame)
  - +Metal + Oil → Mechanized Door / Trap Components
- **Resin / Sap**:
  - +Fire → Pitch (adhesive / sealant)
  - +Stick → Torch Fuel
  - +Plank / Cloth → Waterproofing
  - +Oil → Long-Burning Lamp / Torch Enhancer
  - +Fiber → Resin-Bound Rope
- **Leaves / Flowers / Fruits / Nuts**:
  - +Twist → Herbal Cord / Dye
  - +Oil → Medicinal Poultice / Lamp Oil
  - +Clay → Natural Dye Pottery
- **Saplings**:
  - +Plant → Regrowable Resource / Hedge / Decorative Tree

#### Fiber & Cord Path

- **Plant Fiber + Hand / Twist → Twine**
- **Twine + Twist → Cord**
- **Braid Cord → Rope**

#### Stone & Toolcraft

- **Loose Stone**:
  - +Hand → Throwing Stone (crude weapon)
  - +Knapping → Sharp Stone
  - +Fiber → Sling Ammo
- **Sharp Stone**:
  - +Stick → Crude Knife
  - +Cord + Stick → Crude Saw
  - +Stick → Stone Head (Axe / Hammer / Pick)
- **Rock**:
  - +Hammer → Stone Shards
  - +Large Rock → Crude Anvil
  - +Fire + Sand → Glass Shards
- **Bridging Tools**:
  - Stone Head + Cord + Stick → Reinforced Tool Handle
  - Chisel (Stone + Handle) → Carving / Joinery
  - Charcoal + Rock → Furnace Core (stone furnace lining)
  - Smooth Stone (Grinding Stone + Loose Stone) → Better Tool Handles / Decorative Stonework

#### Ore & Metal

- **Raw Ore**:
  - +Furnace → Metal Ingot
- **Metal Ingot**:
  - +Hammer + Anvil → Nails / Blades / Frames / Hinges
  - +Saw Forge → Metal Saw Blade
  - +Knife Forge → Carving Tool
  - +Blade Forge → Forged Weapon Head
  - +Slag / Dust → Primitive Ornaments / Explosives
- **Metal Products**:
  - Forged Blade + Handle → Sword / Dagger
  - Metal Head + Handle → Axe / Pick / Hammer
  - Frame + Oil + Cloth → Lantern
  - Ingot Block → Metal Anvil
  - Nail + Frame → Reinforced Door / Trap

#### Tool Components

- **Handles**: Stick + Cord → Tool Handle (upgradeable)
- **Frames**: Wood / Metal + Nails → Structural Component
- **Mechanized Devices**: Metal Frame + Oil + Moving Parts → Lift / Trap / Lantern

#### Clay & Earth

- **Clay Lump**:
  - +Hand → Clay Ball / Crude Shape
  - +Kiln → Pottery / Brick / Crucible
  - +Fiber → Reinforced Clay Wall / Mudbrick
- **Pottery**:
  - +Water → Storage Vessel
  - +Oil → Oil Lamp
  - +Seeds → Planter Pot
  - +Charcoal + Fire → Kiln-Enhanced Ceramic (Heat Resistant / Durable)
- **Brick**:
  - +Mortar (Clay + Sand + Water) → Wall / Furnace Body
  - +Metal Frame → Chimney / Furnace Stack
- **Alchemical / Magical Vessels**:
  - Clay + Fire + Charcoal → Alchemical Pot / Magical Vessel

#### Fiber & Cloth

- **Fiber Bundle**:
  - +Hand → String
  - +Twist Again → Cord
  - +Braid Cord → Rope
- **String**:
  - +Bow Shaft → Bowstring
  - +Cloth → Stitching
  - +Stick → Fishing Line
- **Cord**:
  - +Stick → Crude Handle Binding
  - +Plank → Joinery
  - +Oil → Sling / Primitive Projectile Launcher
- **Cloth**:
  - +Torch → Refined Torch Wrap
  - +Oil → Oil Lamp Wick
  - +Wearables → Clothing / Bandages
  - +Dye (Leaves / Flowers / Fruits) → Colored Garments / Banners

#### Fire & Fuel

- **Sticks + Stones → Temporary Campfire**
- **Logs + Stones → Sturdy Campfire (Long Burn)**
- **Campfire**:
  - +Clay → Primitive Oven
- **Stick + Resin → Crude Torch**
- **Refined Handle + Cloth + Resin → Refined Torch**
- **Torch**:
  - +Oil → Long-Burning / Brighter Torch
  - +Metal Frame + Oil + Wick → Lantern
  - +Resin + Oil + Charcoal → Alchemical Fire Torch (long-lasting / magical variants)
- **Furnace / Forge**:
  - +Clay + Stone + Fire → Furnace (Ore Smelting)
  - +Furnace + Charcoal → Forge
  - +Metal → Smeltery / Advanced Forge

#### Structures & Utilities

- **Logs + Cord → Hut Frame**
- **Planks + Nails → Cabin / Chest / Table**
- **Bricks + Mortar → House / Furnace / Kiln**
- **Planks + Resin → Boat Frame**
- **Metal Frame + Glass → Windows / Lanterns**
- **Rope + Pulley (Stick / Stone / Fiber) → Lift Mechanism**
- **Bricks + Metal Frame → Chimney / Furnace Stack**
- **Frames + Oil + Moving Parts → Mechanized Devices (Carts)**

#### Loom

- **Fiber Bundle + Loom → Cloth**
- **String + Loom → Twisted Cord / Reinforced String**
- **Fiber + Resin → Resin-Bound Cloth (fire / magical resistant)**
- **Special**:
  - Dream Blooms / Radiant Blooms + Cloth → Magical Garments (Insight / Beauty boost)
  - Jungle Greens / Snow Vines + Loom → Patterned Cloth (regional camouflage)
- **Upgrades**:
  - Loom + Oil → Smooth Loom (faster weaving)
  - Loom + Fire → Heated Loom (durable cloth)

#### Altar

- **Clay Alchemical Pot + Altar → Magical Potion (Healing, Insight, Frost, Fire, etc.)**
- **Resin + Oil + Altar → Alchemical Fire / Illuminated Torch**
- **Velvet Petals / Dream Blooms + Altar → Elixirs of Calm / Insight**
- **Amberfruit + Altar → Energy Draught / Stimulant Potion**
- **Pearl Blooms / Tide Petals + Altar → Illusion / Charm Items**
- **Rare Crystals + Altar → Enchanted Trinkets / Magical Components**
- **Upgrades**:
  - Altar + Metal Frame → Mechanized Altar (faster crafting / enhanced magical potency)
  - Altar + Fire → Heated Ritual Table (potions with better shelf-life)

#### Mortar & Pestle

- **Herbs / Flowers + Pestle → Ground Herbs / Powder**
- **Roots + Pestle → Medicinal Paste / Dye Base**
- **Resin + Pestle → Sticky Powder / Adhesive Component**
- **Frozen Berries / Snow Berries + Pestle → Preserves / Potion Ingredient**
- **Vital Blooms + Pestle → Rejuvenation Powder / Cooking Oil Enhancer**
- **Upgrades**:
  - Mortar + Fire → Heated Mortar (extracts stronger magical essences)
  - Mortar + Loom → Herb-Infused Fiber (cloth with magical properties)

#### Crafting Table

- **Planks + Nails → Furniture / Chest / Table / Door**
- **Stick + Cord + Table → Tool Handle / Weapon Shaft**
- **Fiber + Table → Twine / Cord / Rope**
- **Plank + Resin + Table → Boat Frame / Waterproof Containers**
- **Clay + Charcoal + Table → Pottery / Alchemical Pot**
- **Metal Head + Handle + Table → Weapon / Tool Assembly**
- **Cloth + Dye + Table → Garments / Banners**
- **Upgrades**:
  - Table + Oil → Smooth Work Surface (faster crafting)
  - Table + Metal Frame → Reinforced Workbench (allows larger / more complex items)
  - Table + Loom / Mortar → Hybrid Station (craft combined textile/magical items)

#### Cross-Family Synergies & Philosophy

- **Primitive / Crude Path**: Hand → Stone → Stick → Fire → Survival, quick but fragile
- **Refined / Artisan Path**: Tool → Plank → Forge → Joinery → Durable & complex
- **Advanced / Magical Path**: Fiber + Resin + Oil → Composite Tools / Weapons; Clay + Fire + Charcoal + Altar → Magical Vessel / Potion Station; Metal + Frame + Oil → Mechanized / Magical Devices
- **Interconnected Families**: Every branch feeds another—wood binds metal, fire tempers clay, fibers tie structure, resin preserves essence
  - Fiber + Resin + Oil → Composite Tools / Weapons
  - Clay + Fire + Charcoal + Altar → Magical Vessel / Potion Station
  - Metal + Frame + Oil → Mechanized / Magical Devices
  - Loom + Magical Flowers → Enchanted Cloth / Garments
  - Mortar & Pestle + Herbs → Powdered Ingredients → Potions / Dyes

## Professions and Skills

### Professions

- **Survivalists**: Hunter, Forager, Fisher, Tracker, Guide, Pathfinder
- **Craftsmen**: Smith, Carpenter, Mason, Potter, Weaver, Leatherworker, Enchanter
- **Domestic**: Cook, Caretaker, Child-Minder, Medic, Herbalist
- **Scholars**: Teacher, Scribe, Alchemist, Ritualist, Astronomer
- **Artisans**: Painter, Musician, Performer, Storyteller
- **Laborers**: Farmer, Herdsman, Miner, Gatherer, Builder
- **Protectors**: Warrior, Scout, Guard, Watcher, Beastmaster
- **Leaders**: Clan Head, Coordinator, Negotiator, Strategist
- **Mystics**: Shaman, Seer, Diviner, Binder, Ritual Keeper

### Skills

- **Survival & Gathering**: Foraging, Hunting, Fishing, Trapping, Navigation, Sheltercraft
- **Crafting & Industry**: Toolmaking, Weaving, Smithing, Carpentry, Stoneworking, Alchemy, Runecrafting
- **Social & Cultural**: Teaching, Leadership, Bargaining, Performance, Storytelling, Healing, Animal Handling
- **Combat & Tactics**: Melee Combat, Archery, Shield Use, Tactics, Ambush
- **Knowledge & Mysticism**: Lore, Divination, Ritual Practice, Mana Channeling, Astronomy

### Skill Details

- **Farming**: Primary Stat: Stamina, Endurance
- **Mining**: Primary Stat: Strength, Endurance
- **Charisma**: Primary Stat: Charisma, Wisdom
- **Logging**: Primary Stat: Strength, Endurance
- **Foraging**: Primary Stat: Perception, Endurance
- **Combat**: Primary Stat: Strength, Agility
- **Smithing**: Primary Stat: Strength, Dexterity, Arcana
- **Cooking**: Primary Stat: Wisdom, Perception
- **Healing**: Primary Stat: Wisdom, Perception, Willpower
- **Carpentry**: Primary Stat: Strength, Dexterity, Wisdom
- **Taming**: Primary Stat: Wisdom, Charisma
- **Tracking**: Primary Stat: Perception, Wisdom
- **Tailoring**: Primary Stat: Dexterity, Wisdom
- **Crafting**: Primary Stat: Dexterity, Wisdom
- **Engineering**: Primary Stat: Wisdom, Perception
- **Spellcraft**: Primary Stat: Arcana, Willpower
- **Alchemy**: Primary Stat: Arcana, Wisdom, Perception
- **Navigation**: Primary Stat: Wisdom, Perception
- **Negotiation**: Primary Stat: Charisma, Wisdom
- **Leadership**: Primary Stat: Charisma, Wisdom
- **Deception**: Primary Stat: Charisma, Perception
- **Bartering**: Primary Stat: Charisma, Wisdom
- **Observation**: Primary Stat: Perception, Wisdom
- **Design**: Primary Stat: Wisdom, Dexterity
- **Tactics**: Primary Stat: Wisdom, Perception
- **Stealth**: Primary Stat: Agility, Perception
- **Performance**: Primary Stat: Charisma, Dexterity
- **Communication**: Primary Stat: Charisma, Wisdom
- **Earthwork**: Primary Stat: Strength, Endurance
- **Masonry**: Primary Stat: Strength, Dexterity
- **Architecture**: Primary Stat: Wisdom, Dexterity
- **Accounting**: Primary Stat: Wisdom, Perception
- **First Aid**: Primary Stat: Wisdom, Perception
- **Spiritual Healing**: Primary Stat: Arcana, Willpower

## Game Mechanics

### Actions

- **Movement**: Walk, Run, Jump, Climb, Crouch
- **Interaction**: Inspect, Pick Up, Use, Speak, Trade
- **Combat**: Attack, Defend, Dodge, Special Ability, Equip/Swap
- **Utility**: Craft, Heal, Rest, Signal
- **Social**: Befriend, Intimidate, Persuade, Lie
- **Tactical**: Wait, Scout, Prepare, Distract, Camouflage
- **Construction**: Build, Repair, Survey, Excavate
- **Resource**: Plant, Harvest, Tame, Hunt, Fish, Mine, Chop

### Combat and Tactics

- **Combat Actions**: Attack, Defend, Dodge, Special Ability, Equip/Swap
- **Tactical Actions**: Wait, Scout, Prepare, Distract, Camouflage

### Trait Evolution and Inheritance

- **Trait Domains & Progression**:
  - **Infant**: Temperament (1 trait)
  - **Toddler**: Temperament + Socialization (2 traits)
  - **Child**: (Temperament→Emotional) + Socialization + Cognition (3 traits)
  - **Teenager**: Emotional + (Socialization→Interaction) + Cognition + Identity (4 traits)
  - **Young Adult**: Emotional + Interaction + (Cognition→Purpose) + Identity + Morals (5 traits)
  - **Adult**: Emotional + Interaction + Purpose + (Identity→Perspective) + Morals (5 traits)
  - **Elder**: Emotional + Interaction + (Purpose→Legacy) + Perspective + Morals (5 traits)
- **Trait Types**:
  - Positive: +2 to related stat or behavior.
  - Neutral: No modifier, or situational.
  - Negative: -2 to related stat or behavior.
- **Trait Evolution Rules**:
  - Neutral → Positive/Neutral/Negative (weighted by emotional history).
  - Positive → Positive/Neutral.
  - Negative → Negative/Neutral.
- **Transition Tables**: Define how traits evolve between domains.
- **Trait Inheritance**:
  - If parents share the same trait, increase chance of inheriting it.
  - If no temperament traits exist, pick a random one.
  - Babies are born with one trait (in the Temperament domain).
  - Both parents’ traits influence the baby’s trait, but only one is selected (with possible blending or mutation).

### Reincarnation and Legacy

- **Reincarnation Bonuses**:
  - Cap stat bonuses at a reasonable limit (e.g., +10 max).
  - Consider diminishing returns after 3-4 stacked bonuses.
- **Family Tree**:
  - Handle cases where parents/children are missing (e.g., orphans, first agent).
  - Babies are born with one trait (in the Temperament domain).
  - Both parents’ traits influence the baby’s trait, but only one is selected (with possible blending or mutation).
- **Legacy System**:
  - Players control a single agent per life, with permadeath.
  - Inherited DNA, traits, and skills from parents (and past lives if mastered).
  - Descendants, built structures, and reputations persist.
  - Memory: Vague goals or bonuses from past lives.

### Stats vs. Skills

- **Stats**:
  - Innate attributes (inherited from parents, fixed or slow-growing).
  - Affect how fast skills improve and how effective they are.
  - Example: Strength, Agility, Intellect, Perception, Willpower.
- **Skills**:
  - Learned abilities (start at 0, improve with use).
  - Not inherited (only stats/traits are).
  - Example: Foraging, Smithing, Combat, Teaching.
- **How Stats Affect Skills**:
  - Strength: +Melee damage, +Carrying capacity, +Mining speed
  - Agility: +Ranged accuracy, +Dodge chance, +Crafting precision
  - Intellect: +XP gain for complex skills (e.g., Alchemy, Teaching)
  - Perception: +Foraging yield, +Tracking, +Avoiding traps
  - Willpower: +Resistance to stress, +Mana regen, +Learning speed
- **Stat Growth**:
  - Stats grow very slowly (e.g., +1 every 10 levels in a related skill).
  - Reincarnation bonuses are the main way to permanently improve stats.
- **Skill Mastery**:
  - Make maxing a skill challenging but rewarding.
  - Example: Require 100,000 XP to max a skill, with diminishing returns.
  - If a skill reaches max level (e.g., 100) in a past life:
    - Next life gets a permanent bonus to the primary stat for that skill.
    - Example: Maxing Smithing (primary stat: Strength) → Next life gets +2 Strength.
  - No direct skill inheritance (only stat bonuses).

### Actions, Comminication, and Thinking

Manual Information Sharing

Critical: agents must share discoveries explicitly, meaning no invisible knowledge propagation. Learning is constrained to  observations and communications, routed through messages/events.This affects:
Skills:
Seeing another agent perform a skill does not automatically grant you that skill. But can increase your chance of learning it. The agent must explicitly teach you the skill.
Traits:
Agents do not automatically know social or magical traits of others, they are learned through observation and communication.
Other knowledge:
Agents do not automatically know other knowledge, they are learned through observation and communication.

This ensures emergent learning is social, or manualy done by the agent themself, not omniscient.

## Implementation Framework

### Backend (Python)

- **World Simulation**: Tectonic plates, climate, biome placement
  - Represent plates as polygons with velocity vectors.
  - Update collisions each tick.
  - Elevation update formula.
  - Randomly generate 2–8 plates per continent at world generation.
- **Agent Mechanics**: DNA, traits, needs, emotions, skills
  - DNA class with physical traits and base stats.
  - Trait class with domain and state.
  - Agent class with needs, relationships, and legacy.
- **Crafting System**: Recipes, stations, item durability
  - Crafting functions with success chances based on materials and stats.
  - Item decay and durability management.
- **WebSocket API**: Real-time updates for the frontend
  - FastAPI WebSocket endpoint for simulation updates.

### Frontend (TypeScript)

- **Simulation View**: Renders the world and agents using PixiJS or Phaser
  - Connects to WebSocket, renders world/agents.
- **UI Components**: Reincarnation screen, family tree, mobile adaptations
  - ReincarnationScreen.tsx for life recap and new life preview.
  - FamilyTreeScreen.tsx for visualizing lineage and legacy.

## Advanced Technical Systems

### Emotional and Behavioral Architecture

#### Drives (Primal Motivations)

- **Hunger/Thirst**: Basic survival needs
- **Fatigue/Rest**: Energy management
- **Safety/Pain**: Protection and healing
- **Social/Bonding**: Relationships and community
- **Curiosity/Stimulation**: Learning and exploration
- **Lust/Reproduction**: Family building

Each drive ranges from 0.0–1.0, with low values causing satisfaction and high values demanding action.

#### PAD Emotional Model Implementation

Emotions use the PAD (Pleasure-Arousal-Dominance) model:

- **Pleasure (Valence)**: Positive to negative emotional state
- **Arousal**: Energy level from calm to excited
- **Dominance**: Feeling of control vs helplessness

```python
class EmotionState:
    def __init__(self, valence=0.0, arousal=0.0, dominance=0.0):
        self.valence = valence  # -1.0 to +1.0
        self.arousal = arousal
        self.dominance = dominance
        self.mood = [0.0, 0.0, 0.0]  # Rolling average

    def update(self, dv, da, dd, baseline, decay=0.05):
        # Apply event + drive deltas
        self.valence = max(-1, min(1, self.valence + dv + baseline[0]))
        self.arousal = max(-1, min(1, self.arousal + da + baseline[1]))
        self.dominance = max(-1, min(1, self.dominance + dd + baseline[2]))

        # Decay toward baseline
        self.valence *= (1 - decay)
        self.arousal *= (1 - decay)
        self.dominance *= (1 - decay)

        # Mood drift (0.8 current + 0.2 new)
        self.mood[0] = 0.8 * self.mood[0] + 0.2 * self.valence
        self.mood[1] = 0.8 * self.mood[1] + 0.2 * self.arousal
        self.mood[2] = 0.8 * self.mood[2] + 0.2 * self.dominance
```

#### Personality Baselines

Personality defines emotional baselines and biases:

- **Optimism**: Baseline valence (positive outlook)
- **Boldness**: Baseline dominance (confidence)
- **Volatility**: Event intensity scaling
- **Resilience**: Emotional decay speed

#### Trait Evolution System

Traits progress through life stages:

- **Infant**: Temperament (1 trait)
- **Toddler**: Temperament + Socialization (2 traits)
- **Child**: Emotional + Socialization + Cognition (3 traits)
- **Teenager**: Emotional + Interaction + Cognition + Identity (4 traits)
- **Young Adult**: Emotional + Interaction + Purpose + Identity + Morals (5 traits)
- **Adult**: Emotional + Interaction + Purpose + Perspective + Morals (5 traits)
- **Elder**: Emotional + Interaction + Legacy + Perspective + Morals (5 traits)

Trait evolution follows these rules:

- Neutral → Positive/Neutral/Negative (weighted by emotional history)
- Positive → Positive/Neutral
- Negative → Negative/Neutral

Each domain has 6 positive, 6 neutral, and 6 negative traits

Emotional history biases evolution toward appropriate trait types

#### Behavior Generation

Behavior emerges from the combination of:

- **PAD emotions** + **mood** + **drives** (immediate state)
- **Personality** + **traits** (interpretation filter)
- **Output**: Action selection and decision-making

Example behavior patterns:

- High arousal + low valence + aggressive trait → Attack
- High arousal + low valence + timid trait → Flee
- High valence + strong social drive → Seek companionship

### Detailed Profession Progression Trees

#### Survivalist Professions

- **Wilding** → Tracker → Trapper → Hunter → Beastmaster → Master Hunter → **Wayfinder**
- **Wilding** → Scavenger → Forager → Gatherer → Harvester → Provisioner → Supply Master → **Wayfinder**
- **Wilding** → Firestarter → Flamekeeper → Emberfeeder → Pyromancer → Firewarden → Inferno Master → **Wayfinder**

#### Protector Professions

- **Wardkin** → Recruit → Militiaman → Cadet/Squire/Trainee → Swordsman/Knight/Fighter → Champion/Defender/Duelist → Swordmaster/Shieldlord/Warrior → **Provost**
- **Wardkin** → Seeker → Inquisitor → Enforcer → Constable → Justiciar → **Provost**
- **Wardkin** → Tribunal → Adjudicator → Magistrate → Governor → **Provost**
- **Wardkin** → Lookout → Sentry → Guard → Captain → Warden → **Provost**
- **Wardkin** → Arrowkin → Archer → Marksman → Hawkeye → Bowmaster → **Provost**

#### Caretaker Professions

- **Hearthling** → Attendant → Confidant → Guide → Counselor → Sage → **Heartsquire**
- **Hearthling** → Homemaker → Steward → Manager → Overseer → Patron → Arbiter → **Heartsquire**
- **Hearthling** → Attendant → Wardling → Guardian → Curator → Overseer → **Heartsquire**

#### Explorer Professions

- **Wayfarer** → Seeker → Ranger → Pathfinder → Trailblazer → **Pathwarden**
- **Wayfarer** → Guide → Caravan Leader → Scout Captain → **Pathwarden**
- **Wayfarer** → Mapmaker → Surveyor → Cartographer → **Pathwarden**

#### Scholar Professions

- **Inkling** → Researcher → Academic → Scholar → Councilor → Prefect → **Grand Sage**
- **Inkling** → Scribe → Librarian → Curator → **Grand Sage**
- **Inkling** → Tutor → Mentor → Instructor → **Grand Sage**

#### Merchant Professions

- **Barterkin** → Vendor → Trader → Merchant → Factor → **Guildmaster**
- **Barterkin** → Diplomat → Envoy → Ambassador → Syndic → **Guildmaster**
- **Barterkin** → Currier → Runner → Postman → Courier Master → **Guildmaster**

#### Farmer Professions

- **Seedling** → Planter → Sower → Agronomist → Farmstead Master → **Overseer**
- **Seedling** → Herder → Shepherd → Rancher → Livestock Master → **Overseer**
- **Seedling** → Fisher → Netsman → Fishermaster → Harbormaster → **Overseer**

#### Artisan Professions

**Metalcraft:** Forgehand → Smelter → Forger → Smith → Blacksmith/Whitesmith → Artificer → Mastersmith
**Fabriccraft:** Stitcher → Tailor → Seamster → Clothier → Outfitter → Fabricmaster
**Woodcraft:** Hewn → Carver → Joiner → Woodworker → Woodmaster

#### Healer Professions

- **Lifeward** → Apprentice → Healer → Physician → Surgeon → **Highhealer**
- **Lifeward** → Herbalist → Apothecary → Master Herbalist → **Highhealer**
- **Lifeward** → Caregiver → Field Healer → High Medic → **Highhealer**

#### Spiritual Professions

- **Neophyte** → Acolyte → Ritualist → Priest → **High Cleric**
- **Neophyte** → Meditant → Seeker → Enlightened → Sage Master → **High Cleric**
- **Neophyte** → Visionary → Prophet → Oracle → Hierarch → **High Cleric**

### Enhanced Biome System

#### Biome Resolution Algorithm

```python
for tile in map:
    potential_biomes = [
        b for b in BIOMES
        if (b.temp_range[0] <= tile.temp <= b.temp_range[1] and
            b.precipitation_range[0] <= tile.precipitation <= b.precipitation_range[1])
    ]
    tile.biome = resolve_conflict(potential_biomes)
```

#### Conflict Resolution

- Pick most common neighboring biome
- Weight by temperature/moisture proximity to ideal ranges
- Coastal vs inland determination by water adjacency

#### Environmental Disasters

- **Floods**: Triggered by heavy rainfall, spread downhill each tick
- **Wildfires**: Start from dry biomes + ignition source, spread to flammable neighbors
- **Plagues**: Disease spread through agent populations
- **Invasions**: External threats that reshape territories

### Technical Architecture Extensions

#### Agent Class Architecture

```python
class Agent:
    def __init__(self, dna: DNA, traits: List[Trait]):
        self.dna = dna
        self.traits = traits
        self.needs = Needs()
        self.emotions = EmotionState()
        self.skills = {}
        self.relationships = Relationships()

    def perceive_world(self) -> List[Tile]:
        # FOV-based perception with obstacle/light/weather effects
        return visible_tiles

    def decide_action(self) -> Action:
        # Combine emotions, needs, traits, and personality for decisions
        return chosen_action
```

#### World Simulation Class

```python
class World:
    def __init__(self, width: int, height: int):
        self.tiles = generate_world(width, height)
        self.agents = []
        self.family_tree = FamilyTree()

    def simulate_tick(self):
        # Update tectonics, weather, agents, ecosystems
        pass
```

#### Frontend Integration

```typescript
// React components for reincarnation and family tree
interface ReincarnationScreenProps {
  pastLife: Agent;
  newAgent: Agent;
  onStartNewLife: (location: string) => void;
}

export const ReincarnationScreen = ({ pastLife, newAgent, onStartNewLife }) => {
  return (
    <div>
      <h2>Life Recap</h2>
      <p>Achievements: {pastLife.achievements.join(', ')}</p>
      <h2>New Life Preview</h2>
      <p>Traits: {newAgent.traits.join(', ')}</p>
      <p>Skills: {Object.entries(newAgent.skills)
        .map(([name, skill]) => `${name} (Lv ${skill.level})`).join(', ')}</p>
      <button onClick={() => onStartNewLife('descendants')}>
        Start Near Descendants
      </button>
      <button onClick={() => onStartNewLife('random')}>
        Random Location
      </button>
    </div>
  );
};
```

### Performance and Optimization

- **Chunk-based simulation**: Only simulate visible/active areas
- **LOD rendering**: Distant agents use simplified sprites
- **Batch processing**: Group tile and agent updates
- **WebSocket communication**: Real-time state synchronization

### Ecosystem Evolution

- Plants grow, reproduce, and decay based on environmental conditions
- Species adapt to changing biomes over generations
- Extinction events create evolutionary pressures

### Cultural and Social Systems

- **Reputation**: How agents and clans are perceived by others
- **Memory & Learning**: Agents remember past events and relationships
- **Tool Familiarity**: Preference for familiar tools increases efficiency
- **Injuries & Conditions**: Physical trauma with treatment requirements
- **Cultural Knowledge**: Regional customs affecting social interactions
