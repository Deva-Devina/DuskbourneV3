# Decisions System

**Description:** Comprehensive documentation of the decision-making system in Duskbourne Heir
**Last Updated:** 2025-10-04

---

# Decision-Making System

This system governs how agents make choices in the game world, integrating needs, personality, relationships, and environmental factors to create realistic, emergent behavior.

## Core Decision Architecture

### Decision Context

Every decision occurs within a specific context that influences the outcome:

- **Agent State**: Current needs, stats, skills, and emotional state
- **Environmental Factors**: Location, time of day, weather, nearby objects
- **Social Context**: Relationships with nearby agents, faction affiliations
- **Historical Context**: Past experiences, learned behaviors, reputation

### Decision Types

#### Immediate Actions

- **Survival Decisions**: Finding food, water, shelter based on immediate needs
- **Combat Decisions**: Fight, flee, or negotiate based on threat assessment
- **Social Decisions**: Initiate conversation, form alliances, or maintain distance
- **Resource Decisions**: Gather, craft, or trade based on current priorities

#### Long-term Planning

- **Goal Setting**: Establish objectives based on personality and needs
- **Path Planning**: Navigate toward goals while managing immediate needs
- **Relationship Building**: Invest in social connections for future benefits
- **Skill Development**: Choose activities that align with long-term objectives

## Decision Weighting System

### Need-Based Weighting

Each decision option is evaluated based on how well it satisfies current needs:

```python
def calculate_need_utility(decision_option, agent_needs):
    utility = 0.0

    for need_name, need_value in agent_needs.items():
        # Lower need values (higher urgency) increase utility for satisfying actions
        urgency = (100.0 - need_value) / 100.0
        satisfaction = decision_option.get_need_satisfaction(need_name)

        utility += urgency * satisfaction * need_priority_weights[need_name]

    return utility
```

### Personality Influence

Agent personality modifies decision weights:

- **Boldness**: Affects risk-taking in combat and exploration decisions
- **Optimism**: Influences willingness to invest in long-term goals
- **Sociability**: Impacts preference for social vs. solitary activities
- **Curiosity**: Drives exploration and learning behavior

### Trait Modifiers

Acquired traits provide decision bonuses or penalties:

- **Patient**: +20% utility for long-term planning decisions
- **Aggressive**: +15% combat utility, -10% diplomatic options
- **Empathetic**: +25% social decision weight, -15% exploitative choices
- **Cautious**: -20% risky decision utility, +15% safety-focused options

## Decision Processing Pipeline

### 1. Option Generation

```python
def generate_decision_options(agent, context):
    options = []

    # Immediate needs drive option generation
    if agent.needs['hunger'] < 30:
        options.extend(find_food_options(context))
    if agent.needs['social'] < 40:
        options.extend(find_social_options(context))

    # Personality influences option variety
    if agent.personality.boldness > 15:
        options.extend(explore_risky_options(context))

    return options
```

### 2. Option Evaluation

```python
def evaluate_options(agent, options, context):
    scored_options = []

    for option in options:
        # Calculate multiple utility scores
        need_utility = calculate_need_utility(option, agent.needs)
        social_utility = calculate_social_utility(option, context.relationships)
        risk_utility = calculate_risk_utility(option, context.threats)
        long_term_utility = calculate_long_term_utility(option, agent.goals)

        # Combine utilities with personality weights
        total_utility = (
            need_utility * 0.4 +
            social_utility * agent.personality.sociability * 0.2 +
            risk_utility * agent.personality.boldness * 0.15 +
            long_term_utility * agent.personality.optimism * 0.25
        )

        scored_options.append((option, total_utility))

    return sorted(scored_options, key=lambda x: x[1], reverse=True)
```

### 3. Decision Execution

```python
def execute_decision(agent, chosen_option, context):
    # Apply immediate effects
    chosen_option.apply_effects(agent, context)

    # Update agent state
    agent.update_from_decision(chosen_option)

    # Learn from outcome for future decisions
    agent.memory.record_decision_outcome(chosen_option, context.outcome)

    # Potentially trigger cascading decisions
    if chosen_option.creates_follow_up_decisions:
        return generate_follow_up_decisions(agent, context)
```

## Social Decision Dynamics

### Relationship Influence

Decisions are heavily influenced by social connections:

- **Allies**: +30% utility for cooperative decisions
- **Family**: +50% utility for protective or supportive actions
- **Rivals**: -40% utility for cooperative options, +20% for competitive choices
- **Unknown Agents**: Neutral utility, modified by personality traits

### Reputation System Integration

- **Faction Reputation**: Affects decision-making in faction territories
- **Personal Reputation**: Influences NPC reactions and alliance opportunities
- **Historical Reputation**: Past decisions affect current relationship dynamics

## Environmental Decision Factors

### Location-Based Decisions

- **Biome Influence**: Desert biomes increase water-seeking decisions
- **Settlement Influence**: Urban areas promote social and economic decisions
- **Wilderness Influence**: Remote areas favor survival and exploration choices

### Temporal Factors

- **Time of Day**: Night reduces exploration utility, increases rest-seeking
- **Seasonal Effects**: Winter increases shelter and food storage priorities
- **Weather Conditions**: Rain increases indoor activity preferences

## Learning and Adaptation

### Experience-Based Learning

```python
def update_decision_weights(agent, decision, outcome):
    # Adjust future decision weights based on outcomes
    if outcome.was_successful:
        agent.increase_utility_weight(decision.category, 0.1)
    else:
        agent.decrease_utility_weight(decision.category, 0.05)

    # Learn from social outcomes
    if outcome.affected_relationships:
        for relationship_change in outcome.relationship_changes:
            agent.adjust_social_utility(relationship_change.agent_id,
                                      relationship_change.utility_delta)
```

### Personality Evolution

- **Successful Strategies**: Reinforce personality traits that lead to positive outcomes
- **Failed Approaches**: Gradually shift away from consistently unsuccessful decision patterns
- **Environmental Adaptation**: Long-term exposure to environments modifies decision priorities

## Advanced Decision Features

### Decision Trees for Complex Scenarios

```python
def build_decision_tree(scenario, agent, depth=3):
    if depth == 0 or scenario.is_resolved:
        return scenario.outcome

    options = generate_options_for_scenario(scenario, agent)
    tree = {}

    for option in options:
        # Simulate decision execution
        simulated_context = simulate_option_execution(option, scenario)

        # Recursively build subtree
        subtree = build_decision_tree(simulated_context, agent, depth - 1)

        # Store with utility calculation
        tree[option] = {
            'utility': calculate_scenario_utility(option, simulated_context),
            'subtree': subtree
        }

    return tree
```

### Emotional Decision States

- **Panic**: Extreme need states override normal decision weighting
- **Rage**: Anger states increase aggressive decision utility
- **Despair**: Low morale reduces initiative and risk-taking
- **Euphoria**: High positive states increase exploration and social utility

## Balance Considerations

### Emergent Gameplay

- **Realistic Behavior**: Decisions should produce believable agent behavior
- **Player Agency**: Player choices should meaningfully impact agent decisions
- **Performance**: Decision processing must remain efficient for large agent populations

### Cultural Variation

- **Clan Differences**: Each clan has distinct decision-making tendencies
- **Regional Variations**: Environmental adaptation creates diverse decision patterns
- **Generational Learning**: Decision strategies evolve over time within populations

This decision system creates rich, adaptive AI behavior that responds realistically to the game world while maintaining performance and player engagement.
 
 
