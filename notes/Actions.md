# Action System

## 🧮 Formulas

### Stat → Speed Modifier

```python
ModifiedDuration = BaseDuration × (1 – floor(Stat ÷ 40) × 0.5)
```

- Stat 0–39 → no speed boost
- Stat 40–79 → 50% faster
- Stat 80+ → 100% faster

### Skill → Potency & Success

```python
ModifiedChange = BaseChange × (1 + floor(Skill ÷ 40) × 0.25)
Roll = d20 + floor(Skill ÷ 20) vs DC 12
```

- Success → 100% effect
- Fail → 75%
- Crit Success → 150%
- Crit Fail → 50%

---

## 📊 About the Action Table

This section explains how to read and use the Action Table in your design document. The table captures every in-game action’s key attributes—stats, skills, descriptions, and their mechanical impact on character needs—so you can balance pacing and progression at a glance.

---

### Table Columns

| Column            | What It Means                                                                                          |
|-------------------|---------------------------------------------------------------------------------------------------------|
| **Action**        | Name of the in-game activity (e.g. Cook, Run, Attack).                                                  |
| **Primary Stat(s)**  | The attribute(s) governing how fast the action completes (reduces Base Duration).                       |
| **Relevant Skill(s)**| The skill(s) determining how strong the effect is and the chance of success or failure.                |
| **Description**   | A short, human-readable summary of what the action does.                                                |
| **Needs Affected**| Which needs (Hunger, Fatigue, Mana, etc.) change when the action runs.                                   |
| **Base Change**   | The raw percentage each need gains or loses before modifiers.                                            |
| **Base Duration** | How many minutes it takes to apply the full Base Change.                                                 |
| **Rate per Tick** | The change per game tick (assuming 1 tick = 10 minutes) = Base Change ÷ (Base Duration ÷ 10).             |

---

### How to Read a Row

1. **Locate the Action**
   Find “Cook” in the Action column.

2. **Check Stats & Skills**
   - Primary Stat: Focus (affects speed)
   - Relevant Skill: Cooking (affects potency & success)

3. **Understand the Description**
   “Prepare meals from ingredients.”

4. **See Mechanical Impact**
   - Needs Affected: Hunger +10%, Fatigue –2%
   - Base Duration: 10 min
   - Rate per Tick: +10% Hunger & –2% Fatigue per 10-minute tick

---

### Example Walkthrough

Imagine a character (Focus 60, Cooking 80) uses **Cook**:

1. **Find Cook’s Row**
   - Base Change: +10% Hunger, –2% Fatigue
   - Base Duration: 10 min

2. **Apply Stat → Speed**

   ```python
   ModifiedDuration = 10 × (1 – floor(60÷40)×0.5)
                    = 10 × (1 – 1×0.5)
                    = 5 minutes
   ```

3. **Apply Skill → Potency**

   ```python
   ModifiedChange = 10% × (1 + floor(80÷40)×0.25)
                  = 10% × (1 + 2×0.25)
                  = 15% Hunger
   ```

4. **Resolve Success Roll**

   ```python
   Roll = d20 + floor(80÷20) = d20 + 4 vs DC 12
   • Success → +15% in 5 min
   • Fail    → 75% of 15% = +11.25%
   • Crit    → 150% or 50% of modified change
   ```

---

### Why the Table Matters

- **Clarity:** All actions and their mechanical effects live in one place.
- **Balance:** Adjust Base Change and Duration to fine-tune pacing.
- **Progression:** Stats shorten durations; skills boost effects, giving players meaningful growth.
- **Transparency:** Designers and modders can immediately see how any action interacts with needs.

Use this guide alongside the full Action Table to quickly design, review, and balance every action in your simulation.

## 📊 Full Action Table by Category

### Movement

| Action | Primary Stat(s)        | Relevant Skill(s) | Description                                | Need(s) Affected          | Base Change     | Base Duration | Rate per Tick   |
|--------|------------------------|-------------------|--------------------------------------------|---------------------------|-----------------|---------------|-----------------|
| Walk   | Dexterity             | —                 | Move to a nearby tile.                     | Fatigue –2%, Thirst –1.5% | –2%, –1.5%      | 10 min        | –2%, –1.5%      |
| Run    | Stamina, Endurance    | —                 | Move quickly over longer distances.        | Fatigue –5%, Thirst –3%, Hunger –1.5% | –5%, –3%, –1.5% | 10 min        | –5%, –3%, –1.5% |
| Jump   | Dexterity, Stamina    | —                 | Traverse gaps or obstacles.                | Fatigue –3%               | –3%             | 5 min         | –6%             |
| Climb  | Endurance, Strength   | —                 | Ascend or descend elevated terrain.        | Fatigue –4%, Stress +2%   | –4%, +2%        | 10 min        | –4%, +2%        |
| Crouch | Dexterity             | Stealth           | Move stealthily or enter tight spaces.     | Fatigue –1%, Stress –2%   | –1%, –2%        | 5 min         | –2%, –4%        |
| Carry  | Strength              | —                 | Transport heavy objects.                   | Fatigue –6%, Hunger –2%   | –6%, –2%        | 10 min        | –6%, –2%        |
| Swim   | Strength, Endurance | —                 | Traverse water-based terrain.              | Fatigue –6%, Thirst –3%, Stress +2% | –6%, –3%, +2% | 10 min        | –6%, –3%, +2%   |
| Dash   | Dexterity, Stamina  | —                 | A short burst of speed to evade or chase.  | Fatigue –4%, Thirst –2%, Stress +2% | –4%, –2%, +2% | 5 min         | –8%, –4%, +4%   |

---

### Interaction

| Action  | Primary Stat(s)        | Relevant Skill(s)           | Description                                         | Need(s) Affected         | Base Change       | Base Duration | Rate per Tick   |
|---------|-------------------------|-----------------------------|-----------------------------------------------------|--------------------------|-------------------|---------------|-----------------|
| Inspect | Perception              | Foraging, Observation       | Examine terrain, objects, or creatures for details. | Focus –3%, Motivation +2% | –3%, +2%         | 10 min        | –3%, +2%        |
| Pick Up | Dexterity               | —                           | Collect or take an item.                            | Fatigue –1%               | –1%               | 2 min         | –5%             |
| Use     | Dexterity               | —                           | Interact with tools, levers, doors, etc.            | Contextual                | Varies            | Varies        | Varies          |
| Speak   | Willpower               | Conversation, Charisma      | Initiate dialogue with NPCs.                        | Social +5%, Morale +2%    | +5%, +2%          | 5 min         | +10%, +4%       |
| Trade   | Perception, Conviction  | Bartering, Negotiation      | Exchange goods with NPCs.                           | Social +3%, Morale +2%    | +3%, +2%          | 10 min        | +3%, +2%        |

---

### Combat

| Action           | Primary Stat(s)             | Relevant Skill(s)               | Description                                 | Need(s) Affected                   | Base Change           | Base Duration | Rate per Tick     |
|------------------|-----------------------------|---------------------------------|---------------------------------------------|------------------------------------|-----------------------|---------------|-------------------|
| Attack           | Strength, Dexterity, Power | Melee Combat, Archery, Martial Arts | Perform a melee or ranged offensive move. | Fatigue –8%, Stress +4%, Hunger –2% | –8%, +4%, –2%         | 10 min        | –8%, +4%, –2%     |
| Defend           | Strength, Tenacity         | Defense                         | Block or reduce incoming damage.           | Fatigue –4%, Stress +2%            | –4%, +2%              | 5 min         | –8%, +4%          |
| Dodge            | Dexterity, Perception      | Reflex, Martial Arts            | Evade an incoming attack.                  | Fatigue –3%, Stress +3%            | –3%, +3%              | 5 min         | –6%, +6%          |
| Special Ability  | Varies                     | Spellcraft, Tactics             | Use a unique power, spell, or technique.   | Mana –10%, Stress +5%              | –10%, +5%             | 5 min         | –10%, +5%         |
| Equip/Swap       | Dexterity                  | —                               | Change weapons or tools during an encounter. | Fatigue –1%                        | –1%                   | 2 min         | –5%               |
| Feint        | Dexterity, Insight     | —                               | Fake an attack to mislead opponents.       | Stress –2%, Fatigue –3%            | –2%, –3%              | 5 min         | –4%, –6%          |
| Counterattack| Reflex, Strength       | —                               | Respond to an enemy’s attack with precision. | Fatigue –4%, Stress +2%            | –4%, +2%              | 5 min         | –8%, +4%          |

---

### Utility

| Action  | Primary Stat(s)         | Relevant Skill(s)                          | Description                              | Need(s) Affected         | Base Change       | Base Duration | Rate per Tick   |
|---------|--------------------------|--------------------------------------------|------------------------------------------|--------------------------|-------------------|---------------|-----------------|
| Craft   | Focus, Dexterity        | Crafting, Smithing, Tailoring, Alchemy     | Create items from materials.             | Fatigue –6%, Focus –4%    | –6%, –4%          | 15 min        | –4%, –2.67%     |
| Heal    | Vitality, Willpower     | First Aid, Spiritual Healing, Alchemy      | Restore health using medicine or magic.  | Health +10%, Fatigue –3%  | +10%, –3%         | 10 min        | +10%, –3%       |
| Rest    | Vitality                | —                                          | Recover stamina and health in safe areas. | Fatigue +15%, Health +5%  | +15%, +5%         | 30 min        | +5%, +1.67%     |
| Signal  | Willpower, Perception   | Tactics, Communication                     | Call allies or mark a location.          | Morale +3%, Focus +2%     | +3%, +2%          | 5 min         | +6%, +4%        |
| Signal  | Willpower, Perception   | Tactics, Communication                     | Call allies or mark a location.          | Morale +3%, Focus +2%     | +3%, +2%          | 5 min         | +6%, +4%        |

---

### Social

| Action    | Primary Stat(s)           | Relevant Skill(s)         | Description                             | Need(s) Affected          | Base Change       | Base Duration | Rate per Tick   |
|-----------|---------------------------|---------------------------|-----------------------------------------|---------------------------|-------------------|---------------|-----------------|
| Befriend  | Willpower, Conviction    | Diplomacy, Empathy        | Build rapport and alliances.            | Social +10%, Morale +5%    | +10%, +5%         | 20 min        | +5%, +2.5%      |
| Intimidate| Strength, Conviction     | Leadership                | Influence others through fear or dominance. | Morale –5%, Stress +5%   | –5%, +5%          | 10 min        | –5%, +5%        |
| Persuade  | Willpower, Conviction    | Negotiation, Bartering    | Convince someone to act or agree.       | Motivation +5%, Morale +3% | +5%, +3%          | 10 min        | +5%, +3%        |
| Lie       | Willpower, Perception    | Deception                 | Deceive someone to manipulate a situation. | Morale –2%, Stress +4%  | –2%, +4%          | 5 min         | –4%, +8%        |
| Form Bond | Willpower, Conviction    | Empathy, Charisma         | Establish a close relationship or alliance. | Social +15%, Motivation +10% | +15%, +10%      | 30 min        | +5%, +3.33%     |
| Appease   | Willpower, Empathy       | —                         | Calm an agitated NPC or ally.           | Stress –2%, Social +5%     | –2%, +5%          | 10 min        | –2%, +5%        |
| Rally     | Conviction, Charisma     | Leadership                | Inspire allies to boost morale.         | Morale +10%, Stress –3%    | +10%, –3%         | 10 min        | +10%, –3%       |
| Reproduce  | Vitality, Willpower    | Nurturing, Empathy        | Create offspring with a bonded partner. Passes on DNA and some memories. | (Internal)               | —               | —             | —               |
| Flee       | Dexterity, Endurance   | Reflex, Survival          | Escape from danger or conflict.                     | Fatigue –5%, Stress +4%   | –5%, +4%        | 10 min        | –5%, +4%        |
| Steal      | Dexterity, Perception  | Stealth, Deception        | Take an item without permission.                    | Fatigue –2%, Stress +4%   | –2%, +4%        | 5 min         | –4%, +8%        |
| Give Item  | Willpower, Dexterity   | Empathy, Bartering        | Voluntarily hand over an object.                    | Social +5%, Morale +2%    | +5%, +2%        | 2 min         | +10%, +4%       |
| Observe    | Perception, Insight    | Observation, Vigilance    | Watch or listen to targets to gather info.          | Focus –3%, Motivation +2% | –3%, +2%        | 10 min        | –3%, +2%        |
| Hide Item  | Dexterity, Insight     | Stealth, Deception        | Conceal objects from others.                        | Stress –2%, Comfort +3%   | –2%, +3%        | 10 min        | –2%, +3%        |

---

### Tactical

| Action     | Primary Stat(s)          | Relevant Skill(s)       | Description                             | Need(s) Affected          | Base Change       | Base Duration | Rate per Tick   |
|------------|--------------------------|-------------------------|-----------------------------------------|---------------------------|-------------------|---------------|-----------------|
| Wait       | Willpower                | —                       | Delay action until a strategic moment.  | Stress –2%                | –2%               | 5 min         | –4%             |
| Prepare    | Focus, Insight           | Tactics                 | Ready a weapon, item, or stance.        | Focus +5%, Motivation +2% | +5%, +2%          | 10 min        | +5%, +2%        |
| Distract   | Dexterity, Perception    | Stealth, Performance    | Divert enemy attention or confuse others. | Stress –3%, Morale +2%  | –3%, +2%          | 5 min         | –6%, +4%        |
| Camouflage | Dexterity, Insight       | Stealth                 | Blend in to avoid detection.            | Stress –4%, Focus +2%     | –4%, +2%          | 10 min        | –4%, +2%        |
| Ambush     | Stealth, Perception      | —                       | Set up a surprise attack on enemies.    | Stress +3%, Fatigue –3%   | +3%, –3%          | 10 min        | +3%, –3%        |
| Track Enemy| Perception, Insight      | —                       | Follow the trail of a specific target.  | Focus –3%, Fatigue –4%    | –3%, –4%          | 10 min        | –3%, –4%        |

---

### Construction

| Action   | Primary Stat(s)         | Relevant Skill(s)                   | Description                              | Need(s) Affected          | Base Change       | Base Duration | Rate per Tick   |
|----------|-------------------------|-------------------------------------|------------------------------------------|---------------------------|-------------------|---------------|-----------------|
| Build    | Strength, Endurance     | Masonry, Carpentry, Engineering     | Construct structures using materials.    | Fatigue –7%, Hunger –3%    | –7%, –3%          | 10 min        | –7%, –3%        |
| Repair   | Dexterity, Strength     | Engineering, Masonry                | Fix damaged structures or equipment.     | Fatigue –5%, Focus –2%     | –5%, –2%          | 10 min        | –5%, –2%        |
| Survey   | Insight, Perception     | Design, Architecture                | Plan layouts and improvements.           | Focus –3%, Motivation +2%  | –3%, +2%          | 10 min        | –3%, +2%        |
| Excavate | Strength, Stamina       | Earthwork                           | Dig terrain or tunnels.                  | Fatigue –6%, Hunger –2%    | –6%, –2%          | 10 min        | –6%, –2%        |
| Fortify  | Strength, Engineering   | —                                   | Strengthen structures to resist damage.  | Fatigue –5%, Motivation +3% | –5%, +3%         | 15 min        | –3.33%, +2%     |
| Decorate | Creativity, Dexterity   | —                                   | Enhance structures for aesthetic value.  | Enjoyment +5%, Motivation +3% | +5%, +3%      | 15 min        | +3.33%, +2%     |

---

### Resource

| Action  | Primary Stat(s)          | Relevant Skill(s)             | Description                           | Need(s) Affected           | Base Change       | Base Duration | Rate per Tick   |
|---------|--------------------------|-------------------------------|---------------------------------------|----------------------------|-------------------|---------------|-----------------|
| Plant   | Dexterity, Focus         | Farming                       | Grow crops, trees, or herbs.          | Motivation +3%, Hunger –2%  | +3%, –2%          | 10 min        | +3%, –2%        |
| Harvest | Dexterity, Perception    | Farming, Foraging             | Collect crops or plants.              | Hunger +5%, Fatigue –2%     | +5%, –2%          | 10 min        | +5%, –2%        |
| Tame    | Willpower, Dexterity     | Taming                        | Train and domesticate animals.        | Motivation +5%, Social +5%  | +5%, +5%          | 15 min        | +3.33%, +3.33%  |
| Hunt    | Perception, Dexterity    | Tracking, Archery, Combat     | Track and kill wild animals.          | Hunger +10%, Fatigue –5%, Stress +3% | +10%, –5%, +3% | 15 min        | +6.67%, –3.33%, +2% |
| Fish    | Dexterity, Perception    | Fishing                       | Catch aquatic resources.              | Hunger +8%, Fatigue –3%     | +8%, –3%          | 15 min        | +5.33%, –2%     |
| Mine    | Strength, Endurance      | Mining                        | Extract minerals or stone.            | Fatigue –6%, Hunger –3%     | –6%, –3%          | 10 min        | –6%, –3%        |
| Chop    | Strength, Dexterity      | Logging                       | Cut down trees.                       | Fatigue –5%, Hunger –2%     | –5%, –2%          | 10 min        | –5%, –2%        |
| Gather  | Dexterity, Perception    | Foraging                      | Collect herbs or mushrooms.           | Hunger +5%, Fatigue –2%     | +5%, –2%          | 10 min        | +5%, –2%        |
| Plant   | Dexterity, Focus         | Farming                       | Grow crops, trees, or herbs.          | Motivation +3%, Hunger –2%  | +3%, –2%          | 10 min        | +3%, –2%        |
| Trap    | Dexterity, Insight       | —                             | Set traps to catch animals or defend areas. | Fatigue –3%, Hunger +2%  | –3%, +2%          | 10 min        | –3%, +2%        |
| Preserve| Insight, Dexterity       | —                             | Store food or resources to prevent spoilage. | Motivation +3%, Hunger –2% | +3%, –2%        | 10 min        | +3%, –2%        |

---

### Crafting

| Action    | Primary Stat(s)         | Relevant Skill(s)                   | Description                             | Need(s) Affected         | Base Change       | Base Duration | Rate per Tick   |
|-----------|-------------------------|-------------------------------------|-----------------------------------------|--------------------------|-------------------|---------------|-----------------|
| Forge     | Strength, Focus         | Smithing                            | Create tools, weapons, and armor.       | Fatigue –6%, Focus –3%    | –6%, –3%          | 15 min        | –4%, –2%        |
| Carve     | Dexterity, Focus        | Carpentry, Crafting                 | Shape wood into tools or art.           | Fatigue –5%, Enjoyment +3% | –5%, +3%          | 15 min        | –3.33%, +2%     |
| Weave     | Dexterity, Focus        | Tailoring, Weaving                  | Create textiles and clothing.           | Fatigue –4%, Comfort +3%  | –4%, +3%          | 15 min        | –2.67%, +2%     |
| Tinker    | Dexterity, Insight      | Crafting, Tinkering                 | Improve or repair items.                | Focus –3%, Motivation +2% | –3%, +2%          | 10 min        | –3%, +2%        |
| Refine    | Focus, Dexterity        | Tanning, Glasswork, Metallurgy      | Process raw materials.                  | Fatigue –5%, Hunger –2%   | –5%, –2%          | 15 min        | –3.33%, –1.33%  |
| Assemble  | Dexterity, Focus        | Engineering, Crafting               | Fit components together to create a whole. | Fatigue –4%, Focus –2%  | –4%, –2%          | 10 min        | –4%, –2%        |

---

### Consumable

| Action | Primary Stat(s)         | Relevant Skill(s)       | Description                                      | Need(s) Affected           | Base Change       | Base Duration | Rate per Tick   |
|--------|-------------------------|-------------------------|--------------------------------------------------|----------------------------|-------------------|---------------|-----------------|
| Cook   | Focus, Dexterity        | Cooking                 | Prepare meals from ingredients.                  | Hunger +10%, Fatigue –2%   | +10%, –2%         | 10 min        | +10%, –2%       |
| Bake   | Focus, Dexterity        | Baking                  | Make baked goods.                                | Hunger +10%, Fatigue –2%   | +10%, –2%         | 10 min        | +10%, –2%       |
| Brew   | Focus, Willpower        | Brewing, Alchemy        | Create drinks (alcoholic or magical).            | Mana +10%, Hunger +5%      | +10%, +5%         | 15 min        | +6.67%, +3.33%  |
| Bake   | Focus, Dexterity        | Baking                  | Make baked goods.                                | Hunger +10%, Fatigue –2%   | +10%, –2%         | 10 min        | +10%, –2%       |
| Brew   | Focus, Willpower        | Brewing, Alchemy        | Create drinks (alcoholic or magical).            | Mana +10%, Hunger +5%      | +10%, +5%         | 15 min        | +6.67%, +3.33%  |

---

### Daily Life

| Action    | Primary Stat(s)          | Relevant Skill(s)      | Description                                        | Need(s) Affected         | Base Change       | Base Duration | Rate per Tick   |
|-----------|--------------------------|------------------------|----------------------------------------------------|--------------------------|-------------------|---------------|-----------------|
| Clean     | Dexterity, Willpower     | —                      | Maintain hygiene and order.                        | Hygiene +15%, Comfort +5% | +15%, +5%        | 15 min        | +10%, +3.33%    |
| Organize  | Insight, Dexterity       | Logistics              | Manage and sort inventory.                         | Motivation +5%, Focus –2% | +5%, –2%         | 10 min        | +5%, –2%        |
| Care      | Vitality, Willpower      | Healing, Nurturing     | Tend to others’ well-being.                        | Health +10%, Social +5%   | +10%, +5%        | 15 min        | +6.67%, +3.33%  |
| Socialize | Willpower, Conviction    | Charisma, Conversation | Casual interaction.                                | Social +10%, Morale +5%   | +10%, +5%        | 20 min        | +5%, +2.5%      |
| Teach     | Insight, Willpower       | Mentorship, Instruction | Instruct or mentor another.                        | Motivation +5%, Focus –2% | +5%, –2%         | 15 min        | +3.33%, –1.33%  |
| Work      | Varies                   | Varies (job-dependent)  | Perform job-related tasks based on profession.     | Fatigue –6%, Motivation +4% | –6%, +4%        | 15 min        | –4%, +2.67%     |

---

### Warfare

| Action      | Primary Stat(s)          | Relevant Skill(s)      | Description                                  | Need(s) Affected      | Base Change       | Base Duration | Rate per Tick   |
|-------------|--------------------------|------------------------|----------------------------------------------|-----------------------|-------------------|---------------|-----------------|
| Strategize  | Insight, Willpower       | Tactics, Strategy      | Plan battles or defenses.                    | Stress –5%, Focus –3% | –5%, –3%          | 20 min        | –2.5%, –1.5%    |
| Scout       | Perception, Dexterity    | Navigation, Tracking   | Survey areas or track targets.               | Fatigue –4%, Focus –2% | –4%, –2%         | 10 min        | –4%, –2%        |

---

### Trade

| Action   | Primary Stat(s)         | Relevant Skill(s)         | Description                                            | Need(s) Affected        | Base Change       | Base Duration | Rate per Tick   |
|----------|-------------------------|---------------------------|--------------------------------------------------------|-------------------------|-------------------|---------------|-----------------|
| Haggle   | Conviction, Perception  | Bartering, Negotiation    | Negotiate better deals.                                | Social +5%, Morale +3%  | +5%, +3%          | 10 min        | +5%, +3%        |
| Deliver  | Endurance, Dexterity    | Logistics                 | Transport items or messages.                           | Fatigue –5%, Hunger –2% | –5%, –2%         | 10 min        | –5%, –2%        |
| Manage   | Insight, Conviction     | Accounting, Leadership    | Oversee economic or settlement resources.              | Motivation +5%, Stress –2% | +5%, –2%      | 15 min        | +3.33%, –1.33%  |

---

### Magic

| Action      | Primary Stat(s)     | Relevant Skill(s)       | Description                                            | Need(s) Affected        | Base Change     | Base Duration | Rate per Tick     |
|-------------|---------------------|-------------------------|--------------------------------------------------------|-------------------------|-----------------|---------------|-------------------|
| Cast Spell  | Willpower, Focus    | Spellcraft              | Use magic to influence events and characters.          | Mana –10%, Stress +2%   | –10%, +2%       | 5 min         | –10%, +2%         |
| Mix         | Focus, Dexterity    | Alchemy, Herbalism      | Brew potions or magical concoctions.                   | Mana +10%, Hunger +5%   | +10%, +5%       | 15 min        | +6.67%, +3.33%    |
| Enchant     | Focus, Willpower    | Spellcraft, Runesmithing| Imbue objects with magical power.                      | Mana –5%, Motivation +5%| –5%, +5%        | 15 min        | –3.33%, +3.33%    |
| Divine      | Insight, Willpower  | Divination              | Seek insight through magical means.                    | Stress –5%, Focus +5%   | –5%, +5%        | 15 min        | –3.33%, +3.33%    |
| Mix         | Focus, Dexterity    | Alchemy, Herbalism      | Brew potions or magical concoctions.                   | Mana +10%, Hunger +5%   | +10%, +5%       | 15 min        | +6.67%, +3.33%    |
| Enchant     | Focus, Willpower    | Spellcraft, Runesmithing| Imbue objects with magical power.                      | Mana –5%, Motivation +5%| –5%, +5%        | 15 min        | –3.33%, +3.33%    |
| Divine      | Insight, Willpower  | Divination              | Seek insight through magical means.                    | Stress –5%, Focus +5%   | –5%, +5%        | 15 min        | –3.33%, +3.33%    |

---

### Arts & Culture

| Action  | Primary Stat(s)       | Relevant Skill(s)     | Description                        | Need(s) Affected         | Base Change     | Base Duration | Rate per Tick    |
|---------|-----------------------|-----------------------|------------------------------------|--------------------------|-----------------|---------------|------------------|
| Perform | Dexterity, Conviction | Performance           | Sing, dance, or entertain others.  | Enjoyment +15%, Morale +5%| +15%, +5%       | 30 min        | +5%, +1.67%      |
| Write   | Insight, Focus        | Writing, Curation     | Record knowledge or stories.       | Motivation +5%, Focus –2%| +5%, –2%        | 15 min        | +3.33%, –1.33%   |
| Study   | Insight, Willpower    | Scholarship           | Gain knowledge or improve skills.  | Motivation +5%, Focus –2%| +5%, –2%        | 15 min        | +3.33%, –1.33%   |

---

### Exploration

| Action    | Primary Stat(s)        | Relevant Skill(s)   | Description                         | Need(s) Affected         | Base Change     | Base Duration | Rate per Tick  |
|-----------|------------------------|---------------------|-------------------------------------|--------------------------|-----------------|---------------|----------------|
| Track     | Perception, Insight    | Tracking            | Follow signs of movement.           | Fatigue –4%, Focus –3%   | –4%, –3%        | 10 min        | –4%, –3%       |
| Navigate  | Insight, Dexterity     | Navigation          | Guide travel by land or sea.        | Fatigue –3%, Focus –2%   | –3%, –2%        | 10 min        | –3%, –2%       |
| Watch     | Perception, Willpower  | Vigilance           | Observe surroundings for threats.   | Stress –3%, Focus +2%    | –3%, +2%        | 10 min        | –3%, +2%       |

---

### Cognitive & Behavioral

| Action   | Primary Stat(s) | Relevant Skill(s)           | Description                                                                          |
|----------|-----------------|-----------------------------|--------------------------------------------------------------------------------------|
| Desire   | Willpower       | Motivation, Purpose        | (Internal) Generates needs and goals.                                                |
| Remember | Insight         | Introspection, Scholarship  | (Internal) Logs experiences to memory; influences future decisions.                  |
| Decide   | Insight         | Strategy, Tactics           | (Internal) Chooses an action based on Desire and Memory.                             |
| Plan     | Insight         | Strategy, Organization      | (Internal) Creates a sequence of actions to achieve a goal set by Decide.            |
| Forget   | Willpower       | Focus, Introspection        | (Internal) Purges low-value or traumatic memories to maintain mental stability.      |
| Learn    | Insight, Willpower | Scholarship, Socialization | (Internal) Acquires knowledge or skills from context or teaching.                    |
