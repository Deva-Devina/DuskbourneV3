# Crafting Tree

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
