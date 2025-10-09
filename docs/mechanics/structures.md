# Structures System

**Description:** Comprehensive documentation of the structures and building system in Duskbourne Heir
**Last Updated:** 2025-10-04

---

# Structures and Construction System

This system manages the creation, maintenance, and functionality of all built structures in the game world, from simple shelters to complex settlements.

## Structure Categories

### Basic Structures
- **Tents & Lean-tos**: Temporary shelter providing minimal protection
- **Huts**: Simple one-room dwellings made from local materials
- **Storage Pits**: Underground storage for food preservation
- **Fire Pits**: Basic cooking and warmth sources

### Residential Structures
- **Cabins**: Multi-room wooden dwellings for families
- **Longhouses**: Communal living spaces for extended families
- **Mansions**: Large, elaborate homes for wealthy or high-status agents
- **Apartments**: Multi-family urban dwellings

### Production Structures
- **Workshops**: General crafting and tool maintenance spaces
- **Forges**: Metalworking and blacksmithing facilities
- **Kitchens**: Food preparation and preservation areas
- **Laboratories**: Alchemical and magical research spaces

### Agricultural Structures
- **Barns**: Livestock housing and feed storage
- **Granaries**: Crop storage and seed preservation
- **Greenhouses**: Controlled environment growing spaces
- **Apiaries**: Bee housing for honey and wax production

### Defensive Structures
- **Walls**: Perimeter defenses made from various materials
- **Watchtowers**: Elevated observation and ranged defense posts
- **Gates**: Controlled access points with defensive features
- **Fortifications**: Military-grade defensive constructions

### Infrastructure
- **Bridges**: River and chasm crossing structures
- **Roads**: Improved travel surfaces between locations
- **Wells**: Water collection and distribution systems
- **Sewers**: Waste management and sanitation systems

## Construction Mechanics

### Material Requirements
```python
def calculate_material_cost(structure_type, quality_level):
    base_costs = structure_type.base_materials

    # Quality modifiers
    quality_multipliers = {
        'crude': 0.7,
        'standard': 1.0,
        'fine': 1.3,
        'masterwork': 2.0
    }

    total_cost = {}
    for material, amount in base_costs.items():
        total_cost[material] = amount * quality_multipliers[quality_level]

    return total_cost
```

### Construction Process
1. **Planning Phase**: Design structure and calculate material needs
2. **Foundation**: Prepare building site and establish base structure
3. **Framing**: Construct skeletal framework
4. **Enclosure**: Add walls, roof, and weatherproofing
5. **Finishing**: Interior work, fixtures, and aesthetic details

### Construction Time Calculation
```python
def calculate_construction_time(structure_type, worker_skill, team_size):
    base_time = structure_type.base_construction_time

    # Skill modifier (higher skill = faster construction)
    skill_modifier = max(0.5, 1.0 - (worker_skill - 10) * 0.05)

    # Team size efficiency (diminishing returns)
    team_efficiency = min(team_size, 5) * 0.8 + max(0, team_size - 5) * 0.6

    total_time = base_time * skill_modifier / team_efficiency

    return total_time
```

## Structure Functionality

### Environmental Protection
- **Weather Resistance**: Protection from rain, wind, and temperature extremes
- **Insulation**: Thermal regulation for occupant comfort
- **Ventilation**: Air quality management and humidity control
- **Light Management**: Natural lighting optimization and artificial lighting

### Production Bonuses
```python
def calculate_production_bonus(structure, activity_type):
    base_bonus = structure.get_activity_bonus(activity_type)

    # Condition modifier (damaged structures are less effective)
    condition_modifier = structure.current_durability / structure.max_durability

    # Upgrade bonuses
    upgrade_bonus = sum(upgrade.get_bonus(activity_type) for upgrade in structure.upgrades)

    total_bonus = (base_bonus + upgrade_bonus) * condition_modifier

    return total_bonus
```

### Social Features
- **Capacity**: Maximum number of occupants or users
- **Privacy Levels**: Acoustic and visual separation options
- **Comfort Rating**: Overall habitability and aesthetic appeal
- **Status Symbol**: Social prestige value for owners

## Structure Lifecycle

### Construction Phase
1. **Site Preparation**: Clear land and establish foundation
2. **Material Gathering**: Collect required resources
3. **Active Construction**: Progressive building with worker assignment
4. **Quality Assurance**: Final inspection and habitability verification

### Operational Phase
1. **Daily Use**: Regular occupation and utilization
2. **Maintenance**: Ongoing repairs and upkeep activities
3. **Upgrades**: Enhancement and expansion projects
4. **Adaptation**: Modifications for changing needs or occupants

### Degradation Phase
1. **Wear Accumulation**: Gradual damage from use and environment
2. **Major Damage**: Structural failures requiring significant repairs
3. **Abandonment**: Deserted structures decay over time
4. **Demolition**: Deliberate removal or replacement

## Advanced Structure Features

### Modular Construction
- **Expandable Design**: Structures that can be added to or modified
- **Component System**: Standardized parts that can be swapped or upgraded
- **Customization Options**: Aesthetic and functional personalization

### Environmental Integration
- **Biome Adaptation**: Structure designs optimized for local conditions
- **Resource Utilization**: Use of local materials and environmental features
- **Ecological Impact**: Effects on surrounding ecosystem and resources

### Magical Enhancement
- **Enchanted Structures**: Buildings with magical properties or effects
- **Warded Buildings**: Protective magical fields and barriers
- **Mana Generation**: Structures that produce or channel magical energy

### Economic Systems
- **Property Value**: Market worth based on location, condition, and features
- **Rental Income**: Revenue generation from leasing space
- **Maintenance Costs**: Ongoing expenses for upkeep and operation

## Settlement Development

### Growth Mechanics
```python
def can_expand_settlement(current_structures, available_resources):
    # Check if settlement meets expansion requirements
    residential_capacity = sum(s.capacity for s in current_structures if s.is_residential)
    production_capacity = sum(s.production_bonus for s in current_structures if s.is_production)

    # Require minimum infrastructure for expansion
    has_basic_infrastructure = any(s.category == 'infrastructure' for s in current_structures)
    has_storage = any(s.category == 'storage' for s in current_structures)

    return (residential_capacity >= 10 and
            production_capacity >= 5 and
            has_basic_infrastructure and
            has_storage and
            check_resource_availability(available_resources))
```

### Settlement Types
- **Hamlets**: Small clusters of basic residences (5-15 structures)
- **Villages**: Organized communities with mixed structure types (16-50 structures)
- **Towns**: Economic centers with specialized districts (51-150 structures)
- **Cities**: Major population centers with complex infrastructure (150+ structures)

## Performance Optimization

### Structure Management
- **Spatial Partitioning**: Efficient collision detection and rendering
- **LOD System**: Detail reduction for distant or unimportant structures
- **Component Pooling**: Reuse of common structure components
- **Async Updates**: Background processing for non-critical structure changes

### Simulation Efficiency
- **Activity Batching**: Group similar structure activities for processing
- **Event-Driven Updates**: Only update structures when significant events occur
- **Caching**: Store calculated values to avoid redundant computation

This structures system creates a rich building and settlement development experience, allowing players to shape their environment while maintaining performance for large-scale construction projects. 
 