---
title: DNA-Based Character Creation & Stats
description: Comprehensive documentation for DNA-driven character creation, customization, and stat integration
last_updated: 2025-09-01
---

# 🧬 DNA-Based Character Creation & Stats

This system integrates procedural DNA-based character creation with gameplay stats, ensuring that a character's appearance, animations, and abilities are all derived from a unified genetic framework.

---

## I. Core Concept

Every character is born from DNA — a structured code of parameters controlling:

- Body shape and features
- Colors (hair, skin, eyes)
- Animations and behavior
- Gameplay stats (Stamina, Strength, Dexterity, Perception, Willpower)

Players may:

- Randomize DNA (procedural generation)
- Manually edit traits (sliders, toggles, palettes)
- Inherit DNA (child of two parents = combined genome)

DNA ensures infinite variation while remaining deterministic — the same DNA always produces the same sprite and stats.

---

## II. DNA Schema

Each DNA string contains parameters organized by body part. Values define both visual and functional output.

### DNA Parameter Types

- **Discrete (int)**: Variant categories (e.g., head shape: 0–5)
- **Scaled (int/float)**: Size or range values (e.g., leg length: 16–40 px)
- **Boolean (bit flag)**: Feature toggle (e.g., has_tail: true/false)
- **Encoded (bit-packed)**: Compact storage (e.g., 4-bit hair color index)

---

## III. Body Part Parameters

### 🧠 Head

- `head_shape` (0–5) → Skull outline
- `head_width` (6–20 px)
- `head_height` (6–24 px)
- `jaw_style` (0–3) → Rounded, sharp, recessed, protruding
- `has_forehead_mark` (bool)

### 👁️ Eyes

- `eye_type` (0–7) → Shape/angle
- `eye_size` (1–5)
- `eye_spacing` (0–5)
- `eye_color` (palette index)
- `has_pupil` (bool)
- `has_eyebrow` (bool)
- `eyebrow_angle` (-3 to 3)

### 👄 Mouth

- `mouth_type` (0–5) → Smile, frown, tusks, etc.
- `mouth_width` (3–10 px)
- `mouth_y_offset` (0–5 px)
- `has_teeth` (bool)

### 🦱 Hair

- `hair_style` (0–10+)
- `hair_density` (0–5)
- `hair_texture` (0–3)
- `hair_color` (palette index)
- `has_bangs` (bool)

### 👂 Ears

- `ear_type` (0–5) → Human, elf, beast, frilled
- `ear_size` (1–4)
- `ear_position` (0–3)

### 🦴 Body (Torso)

- `body_shape` (0–6)
- `shoulder_width` (10–20 px)
- `torso_height` (16–32 px)
- `skin_pattern` (0–7)
- `skin_color` (palette index)
- `chest_detail` (0–3)

### 💪 Arms

- `arm_count` (1–4)
- `arm_length` (16–40 px)
- `arm_thickness` (2–6 px)
- `hand_type` (0–3)
- `arm_angle_rest` (0–90°)
- `shoulder_mount` (0–2)

### 🦵 Legs

- `leg_count` (0–6)
- `leg_length` (16–40 px)
- `leg_shape` (0–3)
- `foot_type` (0–4)
- `leg_spacing` (0–4)
- `knee_joint_angle` (0–120°)

### 🦷 Extras

- `has_tail` (bool)
- `tail_type` (0–5)
- `horn_count` (0–4)
- `horn_shape` (0–3)
- `wing_type` (0–3)
- `has_cloak` (bool)
- `body_mods` (array) → scars, tattoos, cybernetics

---

## IV. Rendering & Construction

- **Templates**: Base shapes deformed by DNA parameters
- **Mirroring**: Symmetry applied unless flagged
- **Palettes**: DNA controls hair, eye, and skin color
- **Layer Order**: Back limbs → tail → body → arms → head → face → hair → accessories

---

## V. Animation System

### Modular Components

- **Head**: bob, turn, blink
- **Arms**: swing, punch, gesture
- **Legs**: walk, run, crouch
- **Torso**: sway, recoil, breathe
- **Tail**: flick, curl
- **Wings**: flap, fold
- **Hair**: sway, bounce
- **Eyes**: blink, glow pulse

### DNA-Influenced Variables

- `leg_shape` → walk cycle style
- `arm_count` → number of swing arcs
- `tail_type` → curl/wag pattern
- `horn_size` → head tilt weight
- `body_shape` → center of mass / bounce
- `wing_type` → flight animation style

### Core States

Idle, Movement, Combat, Social, Work, Emotion, Sleep, Death

---

## VI. Emotional & AI Integration

- **High morale** → energetic gestures
- **Low stamina** → drooping limbs
- **Anger** → fidgety, stomp motions
- **Affection** → open, swaying motions
- **Stealth** → crouched, deliberate

---

## VII. Technical Considerations

- Canvas Size: 32×64 px
- Generator: Seeded PRNG + DNA
- Output: Sprite sheets or layered PNGs
- Storage: DNA hashed to filename
- Variation: Mutations by biome, age, or randomness

---

## VIII. Stats Integration

DNA influences both base and derived stats:

### Core Stats (1–20)

- **Stamina**: Physical endurance (muscle density, metabolism)
- **Strength**: Raw power (bone structure, limb leverage)
- **Dexterity**: Agility & reflexes (limb proportion, nerve speed)
- **Perception**: Sensory acuity (eye placement, neural acuity)
- **Willpower**: Mental resilience (stress resistance genes)

### Advanced Stats

- **Endurance** = (Stamina + Strength) / 2 → boosted by strong constitution DNA
- **Prowess** = (Strength + Dexterity) / 2 → enhanced by limb & coordination traits
- **Finesse** = (Dexterity + Perception) / 2 → precision influenced by sensory genes
- **Conviction** = (Willpower + Perception) / 2 → mental resilience and manipulation resistance
- **Vitality** = (Stamina + Willpower) / 2 → overall robustness

### Derived Stats & Resources

- **HP**: Constitution-based
- **MP**: Magical affinity or neurological genes
- **Stamina**: Muscle/cardiovascular efficiency
- **Energy**: Metabolism and vitality traits

### Trait Expression

- Dominant, recessive, and latent traits can affect gameplay dynamically

---

## IX. Generational Mechanics

- Players choose two parent characters
- Offspring DNA combines parents’ genomes, producing stats, appearance, and latent traits
- Hybrid vigor, inherited mutations, and degeneration risk apply

---

## X. Character Creation Flow

1. Choose or randomize DNA seed
2. Adjust sliders/toggles for head, body, limbs, extras
3. Pick palettes for hair, skin, eyes
4. Preview animations and DNA-influenced stats
5. Save DNA code for multiplayer/world consistency
6. Optionally select parent characters for offspring generation

---

## Summary

This system unifies visual, animation, and statistical customization under a single DNA framework, allowing:

- Infinite procedural variation
- Meaningful parent-offspring inheritance
- Dynamic, stats-driven gameplay and emergent storytelling
