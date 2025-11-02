from typing import Dict, Optional

# corpus.py
"""Holds physical stats, health, body properties, and needs."""

class Need:
    """Represents a basic need of an agent."""

    def __init__(self, name: str, decay_rate: int, decreases: bool = True, health_impact: int = 0, mood_impact: dict[str, int] = None):
        self.name = name
        self.decay_rate = decay_rate  # How quickly the need decreases over an in sim time unit
        self.level = 100  # Start fully satisfied
        self.decreases = decreases  # True if the need decreases over time, False if it increases
        self.min_level = 0
        self.max_level = 100
        self.critical = 20 if decreases else 80  # Fixed typo: "critial" -> "critical"
        self.critical_triggered = False
        self.health_impact = health_impact
        self.mood_impact = mood_impact or {}

class Injury:
    """Represents an injury that can affect an agent."""
    def __init___(self, kind: str, open_wound: bool, body_part: str, days_since_tending: Optional[int], infected: Optional[bool]):
        
class Illness:
    """Represents an illness that can affect an agent."""

    def __init__(self, name: str, cause: str, remedy: str, terminal: bool, stages: Dict[int, Dict[str, int]], length: int):
        self.name = name
        self.cause = cause
        self.remedy = remedy
        self.terminal = terminal
        self.stages = stages
        self.length = length  # time before illness worsens
        self.current_stage = 0
        self.time_in_stage = 0
        self.is_active = True

    def progress(self, agent_stats: Dict[str, int]) -> Dict[str, int]:
        """Advance the illness through its stages and apply effects to agent stats."""
        if not self.is_active:
            return agent_stats

        # Apply current stage effects to all relevant stats
        current_effects = self.current_effects()
        for stat, impact in current_effects.items():
            if stat in agent_stats:
                agent_stats[stat] += impact  # Apply impact (can be positive or negative)

        # Progression logic
        self.time_in_stage += 1
        if self.time_in_stage >= self.length:
            if self.current_stage < len(self.stages) - 1:
                self.current_stage += 1
                self.time_in_stage = 0
                print(f"{self.name} has progressed to stage {self.current_stage}.")
            else:
                if self.terminal:
                    self.is_active = False
                    print(f"{self.name} has reached its final stage and is terminal. Agent may die.")
                    # Note: Actual death handling should be done externally (e.g., if health <= 0)
                else:
                    print(f"{self.name} has stabilized at its final stage.")

        return agent_stats

    def apply_remedy(self, remedy_name: str, agent_stats: Dict[str, int]) -> Dict[str, int]:
        """Attempt to cure or treat the illness."""
        if remedy_name.lower() == self.remedy.lower():
            self.is_active = False
            restored_health = 20  # amount restored upon cure
            if "health" in agent_stats:
                agent_stats["health"] += restored_health
            print(f"The remedy '{remedy_name}' cured {self.name}, restoring {restored_health} health.")
        else:
            print(f"The remedy '{remedy_name}' has no effect on {self.name}.")
        return agent_stats

    def current_effects(self) -> Dict[str, int]:
        return self.stages.get(self.current_stage, {})

if __name__ == "__main__":
    # Example usage
    black_lung = Illness(
        name="Black Lung",
        cause="Prolonged exposure to coal dust",
        remedy="Elixir of Purity",
        terminal=True,
        stages={
            0: {"health": -2, "fatigue": 1},
            1: {"health": -4, "fatigue": 3, "breathing": -2},
            2: {"health": -8, "fatigue": 5, "breathing": -4, "pain": 3},
        },
        length=3
    )

    agent_stats = {"health": 100, "fatigue": 0, "breathing": 0, "pain": 0}
    for day in range(10):
        print(f"Day {day + 1}:")
        agent_stats = black_lung.progress(agent_stats)
        print(f"Current stats: {agent_stats}")
        print(f"Current effects: {black_lung.current_effects()}")
        print()

    # Attempt to cure
    agent_stats = black_lung.apply_remedy("Elixir of Purity", agent_stats)
    print(f"Final stats: {agent_stats}")
