$ \text{Legacy}{skill} = \sum{i=1}^{n} f(L_i) L_ii^{th}f$

is max level reached in the i^{th} life, and f$ is a function that weights higher max levels more heavily

XPGainModifier = 1+l*LegacySkill

## 1. Skill Legacy & Learning Modifier Formulas

### Variables

- Let \( L \) = max skill level reached in a life (0 to 100)
- Let \( M \) = number of times the skill has been maxed out (reached 100)
- Let \( S \) = skill legacy score for that skill (accumulated across lives)
- Let \( k \) = learning speed scaling constant (tunable, e.g., 0.01)

---

### Skill Legacy Score Update on Life End

When a life ends, update the skill legacy score \( S \) for each skill as:

\[
S_{\text{new}} = S_{\text{old}} + \alpha \times \left(\frac{L}{100}\right) + \beta \times M
\]

Where:

- \(\alpha\) weights partial mastery (e.g., 1.0)
- \(\beta\) weights full mastery bonus (e.g., 5.0)

*Example:*
If a skill reached level 75 and was maxed 2 times before, then:

\[
S_{\text{new}} = S_{\text{old}} + 1.0 \times 0.75 + 5.0 \times 2 = S_{\text{old}} + 0.75 + 10 = S_{\text{old}} + 10.75
\]

---

### Learning Speed Modifier on New Life

The player’s XP gain rate for a skill is modified by:

\[
\text{XP Gain Modifier} = 1 + k \times S
\]

Where \(k\) controls how much legacy affects learning speed. For example, if \(k=0.01\) and \(S=50\), XP gain is increased by 50%.

---

### Starting Skill Level Bonus

Optionally, the player starts with a base skill level bonus proportional to legacy:

\[
\text{Starting Skill Level} = \min\left( \left\lfloor \frac{S}{10} \right\rfloor, 50 \right)
\]

This caps starting skill level bonus at 50 to keep progression meaningful.

---

## 2. Data Structures

```csharp
// Skill legacy data per skill
class SkillLegacy {
    public string SkillName;
    public float LegacyScore;      // Accumulated legacy points
    public int MaxedCount;         // Number of times skill reached 100
}

// Player reincarnation data
class ReincarnationData {
    public Dictionary<string, SkillLegacy> SkillLegacies;
    public int LivesLived;
    public bool HasAscendedToDemigod;
}
```

- Store `ReincarnationData` persistently across lives.
- Update `SkillLegacies` at life end.
- Use `SkillLegacies` to calculate XP modifiers and starting skill levels on new incarnations.

---

## 3. Demigod Powers Ideas

- **Miracle of Healing:** Instantly heal an NPC or yourself.
- **Blessing of Fortune:** Temporarily boost resource gathering or crafting success rates.
- **Divine Intervention:** Alter weather or prevent a disaster in a limited area.
- **Prophetic Vision:** Reveal hidden quests, secrets, or future events.
- **Incarnation Mastery:** Spawn as any NPC with full control, bypassing normal reincarnation limits.
- **Aura of Influence:** Increase worship or devotion gain rates globally for a limited time.

---

## 4. Narrative Event Ideas

- **Ascension Ceremony:** Upon maxing all skills, a special event where NPCs recognize your demigod status; new quests unlock.
- **Divine Challenge:** Other powerful entities or factions test your demigod powers, offering moral choices.
- **Cult Formation:** Followers form a cult around you, affecting politics and economy.
- **World Crisis:** A major event (plague, war, natural disaster) that requires you to use your demigod powers wisely.
- **Legacy of Incarnations:** NPCs recount legends of your past lives, influencing faction relations.
- **Creator’s Whisper:** Rare visions or messages hinting at the true god (the player creator), adding meta-narrative depth.
