# Comprehensive Guide to Plant & Mineral Systems  

*(Designed for Ecosystem Simulation and Resource Management Games)*  

---

## **I. Plant Types & Attributes**  

### **A. Trees**  

**Core Attributes**:  

- **Bark**:  
  - *Types*: Fibrous (high fire resistance), Smooth (prone to disease), Corky (insulation properties)  
  - *Game Impact*: Determines crafting material durability (e.g., corky bark → waterproof containers)  
- **Leaves**:  
  - *Shapes*: Needle (reduce water loss), Broad (maximize photosynthesis), Serrated (deter herbivores)  
  - *Seasonality*: Deciduous (seasonal resource drops) vs. Evergreen (year-round coverage)  
- **Roots**:  
  - *Depth*: Deep (drought-resistant) vs. Shallow (prone to uprooting in storms)  
  - *Symbiosis*: Nitrogen-fixing roots improve soil for nearby plants  
- **Height**:  
  - 5-10m (understory) → Block wind for smaller plants  
  - 30m+ (canopy) → Create shaded microclimates  
- **Wood Type**:  
  - Hardwood (slow growth, high durability) vs. Softwood (fast growth, flammable)  

---

### **B. Bushes**  

**Core Attributes**:  

- **Height**:  
  - Low (0.5-1m): Ground cover to prevent soil erosion  
  - Tall (2-3m): Visual barriers for stealth gameplay  
- **Leaf Type**:  
  - Waxy (retain moisture in arid biomes)  
  - Hairy (trap insects for nutrient-poor soils)  
- **Growth Rate**:  
  - Fast (3x/week): Temporary resource farms  
  - Slow (1x/season): Long-term strategic planning  
- **Flowering Period**:  
  - Spring-only blooms → Attract pollinators for orchard synergy  
  - Year-round flowers → Sustain bee colonies  

---

### **C. Vines**  

**Core Attributes**:  

- **Climbing Ability**:  
  - *Adhesive Pads*: Damage stone structures but stabilize soil  
  - *Twining*: Requires support structures (trees/player-built)  
- **Leaf Structure**:  
  - Compound leaves → Efficient light capture in dense forests  
  - Succulent leaves → Water storage for desert climates  
- **Growth Habits**:  
  - Invasive (spread 2m/day): Threat to player bases  
  - Controllable (spread 0.5m/day): Ideal for living architecture  

---

### **D. Flowers**  

**Core Attributes**:  

- **Color**:  
  - Red/Yellow → Attract birds for seed dispersal  
  - Blue/UV → Lure nocturnal insects  
- **Petal Shape**:  
  - Tubular (hummingbird pollination)  
  - Flat (butterfly landing pads)  
- **Size**:  
  - Large (20cm+): Block sunlight for fungal growth  
  - Tiny (5mm): Camouflage against herbivores  
- **Fragrance**:  
  - Sweet → Boost nearby plant growth rates  
  - Pungent → Repel pests from crops  

---

## **II. Mineral Types & Attributes**  

### **A. Gems**  

**Core Attributes**:  

- **Hardness** (Mohs Scale):  
  - 1-3 (e.g., Amber): Carvable for intricate jewelry but easily scratched  
  - 8-10 (e.g., Sapphire): Weapon edge reinforcement  
- **Brilliance**:  
  - High Refractive Index (Diamond): Trade value multiplier  
  - Low Brilliance (Jade): Cultural/ritual significance  
- **Color**:  
  - Stable (Ruby): Dye/pigment base  
  - Iridescent (Opal): Magic catalyst in crafting  
- **Fragility**:  
  - Cleavage Planes (Topaz): Shatter under precise strikes → Trap mechanics  

---

### **B. Rocks**  

**Core Attributes**:  

- **Composition**:  
  - Silicate (Granite): Heat-resistant building material  
  - Carbonate (Limestone): Weak to acid rain → Dynamic erosion  
- **Texture**:  
  - Porous (Pumice): Water filtration systems  
  - Glassy (Obsidian): Sharp tools but brittle  
- **Formation Process**:  
  - Volcanic (Basalt): Retain geothermal energy  
  - Sedimentary (Sandstone): Layer-dependent strength  

---

### **C. Ores**  

**Core Attributes**:  

- **Metal Content**:  
  - High-Purity (Native Copper): Direct crafting  
  - Low-Purity (Bauxite): Require smelting chains  
- **Hardness**:  
  - Malleable (Gold): Currency/decoration  
  - Rigid (Titanium): Armor plating  
- **Occurrence**:  
  - Veins (Iron): Predictable mining  
  - Placer Deposits (Gold): River panning mini-games  

---

## **III. Balance & Synergy Systems**  

### **A. Plant Ecosystem Design**  

| Combination | Mechanism | Gameplay Impact |  
|------------|-----------|-----------------|  
| **Canopy Trees + Ferns** | Trees block 70% light → Ferns thrive in low light | Creates stealth zones; reduces undergrowth fire risk |  
| **Nitrogen-Fixing Bushes + Crops** | Bushes add +2 soil fertility | 30% faster crop growth in 5m radius |  
| **Poisonous Flowers + Medicinal Vines** | Vines neutralize toxins → Craft antidotes | Risk-reward foraging gameplay |  

**Progression Balance**:  

- Early Game: Fast-growing bushes for quick resources  
- Late Game: Slow hardwood trees for permanent structures  

---

### **B. Mineral Complementarity**  

**Construction Synergies**:  

- **Foundation**: Porous limestone (drainage) + Non-porous granite (load-bearing)  
- **Defensive Walls**: Obsidian outer layer (sharp edges) + Basalt core (heat resistance)  

**Jewelry Crafting**:  

| Gem | Setting Material | Effect |  
|-----|------------------|-------|  
| Soft Amber (2.5 Mohs) | Hardened Steel (5.5 Mohs) | Prevents scratches; +20% durability |  
| Brittle Emerald (7.5 Mohs) | Flexible Silver Alloy | Absorbs impact; enables ring designs |  

**Economic Balance**:  

- Common Ores (Iron): Baseline currency  
- Rare Gems (Diamonds): Inflation-resistant trade tokens  

---

## **IV. Implementation Guidelines**  

1. **Procedural Generation Rules**:  
   - Biomes dictate *allowed combinations* (e.g., desert = waxy bushes + sedimentary rocks)  
   - Resource rarity inversely tied to utility (e.g., titanium ore ≤5% spawn rate)  

2. **Player Feedback Systems**:  
   - Soil analysis tools to predict plant synergies  
   - Mineral scanners showing hardness/durability stats  

3. **Anti-Exploit Measures**:  
   - Invasive vines spread 50% slower near player-built structures  
   - High-value gems attract aggressive wildlife  

---

# Procedural Generation Balance Framework  

**Core Philosophy:** *"Controlled Randomness"* – Ensure procedural worlds feel unique but never unfair. Below are systems to constrain randomization while preserving discovery.  

---

## **I. Survival-Critical Constraints**  

### **A. Biome Nutrition Thresholds**  

- **Rule:** Each biome must provide ≥100 "nutrition units" per 100m² (adjustable for difficulty).  
- **Implementation:**  

  ```python  
  def generate_biome_flora(seed):  
      total_nutrition = 0  
      flora = []  
      while total_nutrition < 100:  
          plant = select_plant(seed)  
          if (plant.nutrition + total_nutrition) <= 120:  # Max 20% overfill  
              flora.append(plant)  
              total_nutrition += plant.nutrition  
      return flora  
  ```  

- **Examples:**  
  - Desert Biome: Low-nutrition cacti (5 units) spawn in clusters of 20-25.  
  - Jungle Biome: High-nutrition fruit trees (30 units) limited to 3-4 per zone.  

### **B. Symbiotic Pair Requirements**  

- **Rule:** For every toxic plant, there must be 1 detoxifying counterpart within 50m.  
- **Mechanics:**  
  - Toxic Mushroom (Toxicity +3) ↔️ Purifier Moss (Toxicity -2)  
  - Balance Check: `∑Toxicity in 50m radius ≤ Player's max tolerance (default=5)`  

---

## **II. Progression-Balanced Randomization**  

### **A. Mineral Hardness Gradient**  

| Tier | Hardness Range | Required Tools | Spawn Depth |  
|------|----------------|----------------|-------------|  
| 1    | 1-3 (Gypsum)   | Bare hands     | 0-10m       |  
| 2    | 4-6 (Copper)   | Stone pick     | 10-30m      |  
| 3    | 7-9 (Diamond)  | Steel drill    | 30m+        |  

- **Constraint:** Higher-tier minerals never spawn above their depth tier.  

### **B. Crafting Material Ratios**  

- **Rule:** "Structural" vs. "Decorative" resources maintain 3:1 ratio.  
  - Example: If a biome has 12 units of iron (structural), it must have ≤4 units of gold (decorative).  
- **Player Impact:** Prevents "all-luxury" worlds that lack functional resources.  

---

## **III. Economic Balance Systems**  

### **A. Rare Material Caps**  

| Resource Type | Max % of Biome | Trigger Condition |  
|--------------|----------------|--------------------|  
| Precious Gems | 0.5%           | If trade hub exists within 2km |  
| Magic Crystals | 2%            | After player unlocks "Arcane Detection" skill |  

### **B. Dynamic Value Adjustment**  

- **Formula:** `ItemValue = BaseValue × (1 - (TotalFound / 1000))`  
  - First 100 gems found: Full value  
  - 500th gem: 50% value reduction  
  - Prevents farming exploits through inflation simulation  

---

## **IV. World Generation Algorithm**  

**Step-by-Step Constraints:**  

1. **Phase 1 – Survival Baseline**  
   - Generate 3 edible plant species meeting nutrition thresholds.  
   - Ensure water source within 800m of spawn point.  

2. **Phase 2 – Progression Gates**  
   - Lock T2 minerals until 2 T1 mines are established.  
   - Require 1 fuel source (oil/coal) per 5 mechanical blueprints.  

3. **Phase 3 – Aesthetic Variation**  
   - Randomize colors/textures after survival/progression needs are met.  
   - Apply "visual uniqueness" score to prevent clone biomes:  

     ```  
     Biome A: 70% red flora + 30% jagged rocks → Allowed  
     Biome B: 71% red flora + 29% jagged rocks → Rejected (too similar)  
     ```  

---

## **V. Challenge Modes**  

| Mode          | Constraint Modification | Player Experience |  
|---------------|-------------------------|-------------------|  
| **Hardcore**  | Nutrition threshold ×2  | Forces ecosystem mastery |  
| **Creative**  | All constraints removed | Pure sandbox building |  
| **Realism**   | Add seasonal decay rates | Long-term planning focus |  

---

**Key Design Takeaway:** Constraints should *guide* randomness, not eliminate it. A well-balanced procedural system allows wild variation in *how* players solve problems, while ensuring problems are always solvable.
