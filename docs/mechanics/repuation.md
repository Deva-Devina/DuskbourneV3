# Reputation System

The **Reputation System** is designed to bind the player’s choices, actions, and allegiances directly to how the world perceives them. Reputation influences everything from faction standing and NPC interactions to trade opportunities and quest availability. It ensures that the player’s legacy is remembered and that their decisions carry meaningful, long-lasting consequences.

---

## Core Features

### 1. **Global Reputation**

- A broad measure of the character’s overall notoriety across the world.
- Tracks whether the player is perceived as a hero, villain, outlaw, or champion.
- Affects random encounters, general NPC friendliness, and opportunities for recognition or infamy.

### 2. **Faction Reputation**

- Each faction (kingdoms, guilds, clans, cults, noble houses, etc.) maintains its own independent reputation meter.
- Reputation ranges from **Hostile → Neutral → Ally → Revered**.
- Standing affects:
  - Access to faction-specific quests and rewards.
  - Trading privileges and discounts within faction-controlled regions.
  - Unique titles, ranks, and influence over faction politics.

### 3. **Personal Reputation**

- NPCs remember individual interactions.
- Deeds like saving a villager, betraying a friend, or breaking an oath leave permanent impressions.
- Certain NPCs may forgive, others may not—creating nuanced long-term relationships.

---

## Reputation Modifiers

- **Actions in Quests:** Completing, failing, or betraying quest givers directly alters reputation.
- **Combat Behavior:** Sparing enemies, dishonorable ambushes, or unnecessary slaughter all leave reputational marks.
- **Economy & Trade:** Fair trading increases trust; exploitation, theft, or smuggling damages standing.
- **Roleplaying Choices:** Dialogue, alignment with causes, and moral decisions all accumulate over time.

---

## Reputation in Gameplay

### NPC Interaction

- Friendly NPCs may offer discounts, companionship, or insider knowledge.
- Hostile NPCs may refuse trade, attack on sight, or spread rumors.

### Quest System Integration

- High reputation unlocks special quests tied to loyalty and honor.
- Low reputation may trigger darker quest lines or outlaw campaigns.
- Betraying a faction may cause permanent bans from questlines.

### Economy System Integration

- Reputation influences **pricing, access to rare goods, and smuggling opportunities**.
- Wealthy merchants might refuse service to dishonorable characters, while black markets thrive on infamy.

### World-Building Integration

- Reputation shapes **faction politics, wars, and treaties**.
- A character with extreme infamy may trigger faction alliances against them.
- Legendary status can lead to **bards singing tales, monuments, or assassination attempts**.

---

## Reputation Decay & Redemption

- Over time, minor infractions fade, while major betrayals remain etched into history.
- Players can attempt redemption through quests, reparations, or service to those they wronged.
- Alternatively, some may embrace their infamy, carving out a legacy of fear and chaos.

---

## Technical Implementation

- **Reputation Values:** Stored as integers (-100 to +100) per faction and globally.
- **Reputation Events:** Triggered by quest outcomes, combat actions, or economic interactions.
- **Persistence:** Saved within character data for long-term consequences across playthroughs.
- **AI Behavior:** NPCs query reputation values to determine tone, trust level, or hostility.

---

## Summary

The **Reputation System** binds player choice to tangible, lasting effects across every system—quests, economy, factions, and NPCs. It ensures that **every action echoes into the world**, rewarding consistency while punishing betrayal, and giving each character a unique path of honor, infamy, or something in between.
