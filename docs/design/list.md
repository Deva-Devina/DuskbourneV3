# **Duskbourne Divide / Duskbourne Heir Simulation Overview**
## **1. Programming & Architecture**
* **Languages**:
  * Python 3.12
  * Typescript
* **Architecture**:
  * Entity-Component-System (ECS) for game objects
  * Service Locator for global systems
  * Observer pattern for event handling
  * Command pattern for undo/redo functionality
  * Event-driven architecture for system communication
  * Async processing for non-critical operations
  * Memory pooling and predictive loading
  * Spatial partitioning and LOD systems
  * Component hot-reloading for modular behavior
---
## **2. Rendering & Physics**
* **Rendering**:
  * 2D, top-down, pixel art
  * Minimap system with POIs and quest tracking
  * Character info display with stats, inventory, relationships, and history
* **Physics**:
  * Reverse kinematics
  * Environmental interactions and hazards
  * Status effects and conditions
---
## **3. Simulation Runtime Features**
* Grouping/factions, spatial awareness
* AI systems: learning, memory, multi-step planning, decision-making, survival drives
* Jobs and social roles
* Inventory and crafting management
* Dialogue trees and persuasion mechanics
* Networking of Pulse/event nodes across simulation shards
* Dynamic world simulation:
  * Living, breathing world with persistent changes
  * Complex character relationships and social hierarchies
  * Reputation systems and historical memory
  * Branching narrative with meaningful choices
  * Faction standing and interaction networks
---
## **4. Clans / Faction System**
* **Named Clans**:
  1. **Karnaveth** — The Disciplined Dominion: “Order wields the chain; power shapes the realm.”
  2. **Nyrralune** — The Devoted Dependency: “In bound hearts, life and death entwine.”
  3. **Skarathis** — The Dreaming Dissolution: “From chaos, creation; from self, surrender.”
  4. **Auralith** — The Discerned Desolation: “Through cold sight, truth’s ruin is revealed.”
  5. **Nexariel** — The Determined Delirium: “Will unbroken, even when madness calls.”
  6. **Vetharos** — The Deferred Disdain: “Secrets kept in shadow; scorn held in silence.”
  7. **(Unnamed)** — Pending
---
## **5. Procedural Sprite & Character Generation**
* **Sprite Generation**:
  * Symmetry tightening and silhouette smoothing
  * Defined head shapes, torsos, and connected limbs
  * Cohesive palettes, hue shifting, outline pass
  * Directional variation for side views, pivot flipping, pose rotation
* **Facial Feature Variation**:
  * Mouth: lip thickness and width
  * Nose: nostril size, tilt, dorsum protrusion
  * Eyes: size, iris color, angle, lid coverage
* **Procedural DNA-driven animation & behavior**
* **Body Part Parameters**: head, eyes, mouth, hair, ears, torso, arms, legs, extras
---
## **6. Entities & Character System**
* **Modular Components**
  * Core stats: Stamina, Strength, Dexterity, Perception, Willpower, Endurance, Prowess, Finesse, Conviction, Vitality
  * Skills progression: use-based advancement, specialization trees
  * Aging mechanics: physical/mental changes over lifespan
  * Inheritance: DNA-based, starting personality, physical traits, base stats
* **Personality System**
  * Traits evolve with age, emotion, and experiences
  * Domains: Temperament, Interaction, Emotion, Cognition, Socialization, Identity, Purpose, Perspective, Legacy
  * Trait polarities: Positive / Neutral / Negative
  * Evolution mechanics: weighted by emotional history
* **Needs Management**: Hunger, thirst, rest, social, hygiene, bladder, stress, morale
* **Mana Addiction System**:
  * Mana drawn from personal reserves, environment, spells, **and potions**
  * Addiction risk increases with frequent high-mana use and potion consumption
  * Severity: Mild → Moderate → Severe → Critical
  * Consequences: stat degradation, compulsive behavior, withdrawal, physical/mental effects, social stigma
  * NPCs can also develop addiction, influencing economy and social dynamics
---
## **7. Combat System**
* Turn-based tactical combat
* Action point system for movement and abilities
* Environmental hazards & interactions
* Weapon systems: quality tiers, durability, skill requirements, special abilities
* Injury simulation: wounds, recovery, permanent effects
* Status effects: conditions, buffs, debuffs
---
## **8. Magic System**
* Mana mechanics: personal, environmental, stored in items/potions
* Spell schools: elemental, arcane, natural
* Ritual magic: group casting, sustained effects, sacrifices
* Artifact creation: enchantment, power binding
* Magical consequences: mana pollution, spell backlash, addiction
* Integration with potion crafting: mana-infused consumables feed addiction system
---
## **9. Economy & Crafting**
* **Dynamic Supply & Demand**
  * Prices fluctuate based on scarcity, faction control, consumption, production
  * Trade networks: caravans, faction monopolies, black market
  * Currency: standard coinage + barter, inflation/deflation mechanics
* **Property & Business Management**: ownership, rental, production
* **Comprehensive Crafting System**
  * Primitive → Advanced paths
  * Tool systems: quality, durability, maintenance
  * Resource gathering: skill-based, environmental interaction, depletion
  * Shelter building, medical systems, agricultural systems, mineral processing
  * Potion crafting: tied to mana, integrated with addiction mechanics
**Grand Unified Crafting Compendium** (summary)
* **Wood & Plant**: sticks, logs, twigs, planks, resin, leaves, fiber → weapons, torches, ropes, structures
* **Stone & Toolcraft**: loose stone, sharp stones, anvils → tools, projectile ammo, carving/joinery
* **Ore & Metal**: raw ore → ingots → weapons, frames, mechanized devices
* **Clay & Earth**: clay lumps → pottery, bricks, alchemical vessels
* **Fiber & Cloth**: fibers, strings, cords, cloth → clothing, ropes, stitching
* **Fire & Fuel**: sticks, resin, charcoal, oil → campfires, torches, furnaces, forges
* **Structures & Utilities**: huts, cabins, chimneys, boats, carriages, lifts, furnaces
* **Cross-Family Synergies**: primitive → refined paths, interconnection of families
---
## **10. Environment & Biomes**
* Biomes determined by Temperature, Moisture, Altitude
* **Biomes & Subtypes**:
  * Forest: Rainforest, Deciduous, Boreal
  * Highland: Tundra, Alpine
  * Grassland: Savanna, Steppe
  * Desert: Polar, Semi-arid, Sand
  * Wetland: Mangrove, Swamp
  * Rockland: Badlands, Cliffside
  * Coastal: Dunes, Beaches, Ocean
* Procedural generation: climate modeling, water flow, ecological distribution
* Weather systems: dynamic atmospheric effects
* Day/night cycles: behavioral and visibility changes
* Geological activity: earthquakes, volcanoes, mineral deposits
* Ecological simulation: predator-prey, resource competition, succession
* Plant & resource categories: grasses, herbs, shrubs, trees, crops, fungi, aquatic plants
---
## **11. Creatures & Morphotypes**
* All sentient species are **human-derived hybrids** of five archetypes: Mammal, Reptile, Insect, Arachnid, Fish
* Morphotypes:
  * **Humanoid**: nearly human, subtle animal features
  * **Hybridiod**: human upper, non-human lower body
* Traits: digitigrade legs, claws, tails, special limbs
* AI-driven behavior systems, ecosystem roles, social interactions
* Personality and DNA integration, generational mechanics
---
## **12. Simulation Mechanics**
* Procedural algorithms: noise, cellular automata, hydraulic erosion
* Settlement generation: organic towns, roads, trade routes
* Resource placement: ecological & mineral appropriateness
* Entity management: high-performance lifecycle and memory management
* Event system: asynchronous communication, priority queuing
* Predictive and background computation
---
## **13. Displays & Interfaces**
* **Minimap**: navigation, POIs (settlements, natural wonders, hubs, cultural sites)
* **Character Info Display**:
  * Status indicators: health, mana, needs, reputation, stats, skills, traits, history, relationships
  * Inventory: drag-and-drop, filtering/sorting, equipment, tools/weapons, consumables
