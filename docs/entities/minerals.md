# Minerals

**Description:** Comprehensive documentation of mineral resources and geological materials in Duskbourne Heir
**Last Updated:** 2025-10-04

---

# Minerals and Geological Resources System

This system manages all mineral deposits, ores, gems, and geological materials that form the foundation of crafting, construction, and magical systems in the game world.

## Mineral Categories

### Metallic Ores

- **Iron Ore**: Common metal used in tools, weapons, and construction
- **Copper Ore**: Conductive metal essential for electrical and magical devices
- **Gold Ore**: Precious metal valued for currency, jewelry, and magical conductivity
- **Silver Ore**: Antimicrobial metal used in medicine and magical wards
- **Tin Ore**: Soft metal used in alloys and soldering applications

### Precious Metals

- **Platinum**: Rare, high-value metal resistant to corrosion
- **Mithril**: Legendary metal with exceptional strength-to-weight ratio
- **Adamantine**: Extremely hard metal used in masterwork items
- **Orichalcum**: Magical metal with innate supernatural properties

### Gemstones

- **Diamonds**: Hardest natural material, used in cutting and magical focuses
- **Rubies**: Red gems associated with fire magic and vitality
- **Sapphires**: Blue gems linked to water magic and mental clarity
- **Emeralds**: Green gems connected to earth magic and growth
- **Amethysts**: Purple gems used in divination and spiritual magic

### Industrial Minerals

- **Coal**: Fuel source for forges and thermal energy generation
- **Limestone**: Used in construction, cement, and soil amendment
- **Salt**: Essential for food preservation and chemical processes
- **Sulfur**: Used in explosives, medicine, and alchemical preparations
- **Niter**: Potassium nitrate essential for gunpowder and fertilizers

### Construction Materials

- **Granite**: Durable stone used in buildings and monuments
- **Marble**: Beautiful stone prized for sculpture and fine architecture
- **Sandstone**: Sedimentary rock used in desert and arid construction
- **Basalt**: Volcanic rock valued for road construction and armor
- **Slate**: Layered stone used for roofing and writing tablets

### Magical Crystals

- **Quartz Crystals**: Clear crystals that amplify and store magical energy
- **Mana Crystals**: Naturally occurring crystals that generate magical power
- **Void Crystals**: Dark crystals that absorb magical energy
- **Prism Crystals**: Multi-faceted crystals that split magical spectra
- **Resonance Crystals**: Crystals that vibrate at magical frequencies

## Geological Formation

### Ore Deposit Types

- **Veins**: Narrow deposits following rock fractures and faults
- **Lodes**: Larger, more concentrated ore bodies
- **Placers**: Secondary deposits formed by erosion and concentration
- **Pegmatites**: Coarse-grained igneous rocks containing rare minerals
- **Skarns**: Contact metamorphic deposits rich in metals and gems

### Mining Mechanics

```python
def calculate_mining_yield(deposit, miner_skill, tool_quality):
    # Base yield from deposit richness
    base_yield = deposit.richness * deposit.accessibility

    # Skill modifier (experienced miners extract more)
    skill_multiplier = 1.0 + (miner_skill - 10) * 0.05

    # Tool effectiveness
    tool_multiplier = get_tool_effectiveness(tool_quality)

    # Environmental factors
    environmental_modifier = calculate_environmental_factors(deposit.location)

    # Depletion factor (deposits become less rich over time)
    depletion_penalty = 1.0 - (deposit.extracted / deposit.total_reserve) * 0.3

    total_yield = (base_yield * skill_multiplier * tool_multiplier *
                   environmental_modifier * depletion_penalty)

    return total_yield
```

### Prospecting System

- **Surface Signs**: Visual indicators of underground deposits
- **Geological Survey**: Systematic exploration and mapping
- **Dowsing**: Magical detection of mineral deposits
- **Remote Sensing**: Advanced detection using specialized equipment

## Mineral Processing

### Smelting & Refining

- **Ore Preparation**: Crushing and concentration before processing
- **Smelting**: High-temperature extraction of metals from ores
- **Refining**: Purification and alloy creation processes
- **Alloying**: Combining metals for enhanced properties

### Gem Cutting & Polishing

- **Rough Cutting**: Initial shaping to reveal gem quality
- **Facet Cutting**: Precision cutting to maximize brilliance
- **Polishing**: Surface finishing to enhance clarity and shine
- **Setting**: Mounting gems in jewelry or magical items

### Crystal Attunement

- **Resonance Tuning**: Aligning crystals with specific magical frequencies
- **Energy Charging**: Infusing crystals with magical power
- **Network Formation**: Linking crystals for enhanced effects
- **Stabilization**: Preventing crystal degradation or magical backlash

## Economic Mineral Systems

### Market Value Calculation

```python
def calculate_mineral_value(mineral, quality, quantity, market_conditions):
    # Base value per unit
    base_value = mineral.base_market_value

    # Quality multiplier
    quality_multipliers = {
        'poor': 0.5,
        'fair': 0.8,
        'good': 1.0,
        'excellent': 1.5,
        'flawless': 2.5
    }
    quality_value = base_value * quality_multipliers[quality]

    # Quantity discount (bulk sales are slightly less per unit)
    quantity_discount = min(1.0, 0.95 ** (quantity / 10))

    # Market conditions
    supply_demand_modifier = calculate_supply_demand(mineral, market_conditions)

    # Rarity bonus
    rarity_bonus = 1.0 + (mineral.rarity_score * 0.1)

    total_value = (quality_value * quantity * quantity_discount *
                   supply_demand_modifier * rarity_bonus)

    return total_value
```

### Trade Networks

- **Mining Guilds**: Organizations controlling mineral extraction and distribution
- **Merchant Caravans**: Transportation of minerals between regions
- **Black Market**: Illegal trade in rare or restricted minerals
- **Inter-Faction Trade**: Diplomatic mineral exchanges between clans

### Resource Scarcity

- **Depletion Mechanics**: Deposits become exhausted over time
- **Conservation Efforts**: Sustainable mining practices and regulations
- **Alternative Sources**: Recycling, deep mining, or magical creation
- **Technological Solutions**: More efficient extraction methods

## Advanced Mineral Features

### Magical Mineral Properties

- **Mana Conduction**: Ability to channel and amplify magical energy
- **Spell Storage**: Capacity to hold prepared spells for later use
- **Elemental Affinity**: Natural alignment with specific magical schools
- **Resonance Effects**: Interactions between different mineral types

### Technological Applications

- **Alloy Development**: Creating new metal combinations for specific purposes
- **Crystal Technology**: Using crystals in mechanical and electrical devices
- **Mineral Composites**: Combining minerals with other materials
- **Synthetic Minerals**: Laboratory-created minerals with unique properties

### Geological Events

- **Mineral Vein Discovery**: Random events revealing new deposits
- **Cave-Ins**: Mining accidents that can create or destroy access
- **Volcanic Activity**: Creation of new mineral deposits through eruptions
- **Earthquakes**: Structural changes affecting existing mines

## Performance Optimization

### Mineral Management

- **Spatial Indexing**: Efficient storage and retrieval of mineral locations
- **Procedural Generation**: Dynamic creation of mineral deposits
- **Caching**: Store calculated mineral properties and values
- **Lazy Loading**: Only load mineral data when needed

### Processing Efficiency

- **Batch Processing**: Handle multiple mineral operations simultaneously
- **Predictive Calculation**: Anticipate future mineral needs and values
- **Memory Pooling**: Reuse mineral data structures
- **Background Updates**: Process mineral changes during idle time

This minerals system creates a rich geological foundation for crafting, magic, and economic systems, with realistic mining mechanics and valuable resources that drive player progression and world-building.
 
 
