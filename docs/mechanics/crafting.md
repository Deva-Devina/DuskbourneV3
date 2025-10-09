# Crafting

**Description:** Comprehensive documentation of the crafting system in Duskbourne Heir
**Last Updated:** 2025-10-04

---

# Crafting System

## **1. Base Resources → Categories**

* **Plants**

  * Trees → Wood, Sap, Bark, Fruits, Nuts, Flowers
  * Shrubs → Wood, Leaves, Fruits, Flowers, Vegetables
  * Herbs → Leaves, Flowers, Fruits, Vegetables, Oils
  * Vines → Fibers, Fruits, Flowers, Vegetables
  * Fungi → Caps, Spores, Stems, Mycelium
* **Minerals**

  * Metallic → Ingots, Alloys, Tools, Weapons
  * Crystalline → Crystals, Gems, Magical Focus, Jewelry
  * Stone → Blocks, Tools, Grinding Materials
  * Sediment → Clay, Sand, Soil, Building Materials
  * Salt/Evaporite → Salt, Preservatives, Potions
  * Organic/Fossilized → Fossils, Amber, Magical Components
  * Nitrate → Explosives, Fertilizers, Alchemical Ingredients
* **Liquids**

  * Water → Drinking, Cooking, Irrigation, Brewing
  * Oil → Fuel, Lubricant, Potions
  * Acid → Alchemy, Corrosion, Special Reactions

---

## **2. Intermediate Materials**

Derived from base resources:

* **Wood** → Planks, Staves, Furniture, Charcoal
* **Fibers (from vines/herbs)** → Rope, Cloth, Baskets
* **Leaves/Flowers** → Tea, Tinctures, Dyes, Perfumes
* **Fruits/Nuts/Vegetables** → Food, Jam, Oil, Alcohol
* **Sap/Resin** → Glue, Varnish, Incense
* **Stone/Clay/Sediment** → Bricks, Pottery, Mortar
* **Metals** → Ingots → Tools/Weapons/Armor → Advanced Mechanisms
* **Crystals/Gems** → Magical Focus, Jewelry, Alchemical Catalysts
* **Salt/Nitrates** → Preservation, Fertilizers, Explosives
* **Fossils/Amber** → Magical Components, Decorative Items

---

## **3. Crafting Actions**

Each intermediate material feeds **crafting stations**:

| Station               | Inputs                             | Outputs                               |
| --------------------- | ---------------------------------- | ------------------------------------- |
| **Carpenter's Bench** | Wood, Fibers                       | Planks, Furniture, Bows, Staves       |
| **Alchemy Table**     | Herbs, Flowers, Liquids, Crystals  | Potions, Oils, Dyes, Incense          |
| **Forge/Smelter**     | Metals, Crystals                   | Ingots, Weapons, Armor, Tools         |
| **Kiln**              | Stone, Clay, Minerals              | Bricks, Pottery, Tiles, Glass         |
| **Cooking Station**   | Fruits, Nuts, Vegetables, Liquids  | Food, Preserves, Alcohol              |
| **Weaver's Loom**     | Fibers                             | Cloth, Rope, Baskets                  |
| **Preservation**      | Salt, Nitrates                     | Pickled Food, Fertilizers, Explosives |
| **Magic/Enchanting**  | Crystals, Fossils, Special Liquids | Wands, Focuses, Magical Artifacts     |

---

## **4. Procedural Linking**

1. Each resource has a **type tag** (wood, fiber, fruit, metal, stone, etc.)
2. Crafting recipes **query available type tags**, not specific items. Example:

   * Any `wood` → `Planks` or `Charcoal`
   * Any `fruit` → `Jam` or `Alcohol`
   * Any `crystal` → `Magical Focus`
3. Advanced recipes can **require combinations**:

   * `Plank + Fiber + Metal Ingot` → Crossbow
   * `Herb + Water + Crystal` → Healing Potion
   * `Vegetable + Nitrate` → Fertilizer

---

## **5. Advanced Crafting Features**

### Item Durability & Degradation

* Items wear down with use based on material hardness and activity intensity
* Repair mechanics restore functionality but may require rare materials
* Environmental factors accelerate degradation (rain, extreme temperatures)

### Quality Tiers

* **Crude**: Basic functionality, high failure chance
* **Standard**: Reliable performance, moderate durability
* **Fine**: Enhanced efficiency, longer lifespan
* **Masterwork**: Superior performance, may have special properties
* **Legendary**: Unique abilities, extremely rare materials required

### Magical Enhancement

* Items can be enchanted at special crafting stations
* Enchantments provide stat bonuses, special abilities, or environmental adaptations
* Enchantment stability depends on crafter skill and material quality

### Recipe Discovery

* Players learn recipes through experimentation, teaching, or ancient texts
* Failed crafting attempts can yield partial successes or alternative recipes
* Environmental and seasonal factors influence available recipes.
