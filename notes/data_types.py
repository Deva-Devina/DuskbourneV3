"""
Core data types for the life simulation game.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple
import uuid
from datetime import datetime

from game.core.enums import (
	TileType, StructureType, BiomeType, CharacterAction,
	ResourceType, ItemRarity, ItemQuality, RelationshipType,
	Season, TimeOfDay, WeatherType, GameSpeed, EmotionType
)
from game.core.constants import WORLD_WIDTH, WORLD_HEIGHT


@dataclass
class Emotion:
	"""An emotion experienced by a character with intensity and decay."""
	type: EmotionType
	intensity: float = 0.5  # 0.0 to 1.0
	trigger: str = ""  # What caused this emotion
	timestamp: int = 0  # When the emotion began
	decay_rate: float = 0.1  # How quickly the emotion fades

	def update(self, hours_passed: float) -> bool:
		"""
		Update the emotion's intensity based on time passing.

		Args:
			hours_passed: How many hours have passed since last update

		Returns:
			Whether the emotion is still relevant (intensity > 0)
		"""
		self.intensity = max(0.0, self.intensity - (self.decay_rate * hours_passed))
		return self.intensity > 0.0

# Type alias for coordinates
Coords = Tuple[int, int]

@dataclass
class Tile:
	"""Represents a single tile in the world grid."""
	type: TileType
	structure_type: StructureType = StructureType.NONE
	resources: Dict[ResourceType, float] = field(default_factory=dict)
	position: Coords = (0, 0)
	walkable: bool = True
	fertility: float = 0.5
	elevation: float = 0.0
	moisture: float = 0.5
	temperature: float = 20.0  # Celsius

	def __post_init__(self):
		# Set walkability based on tile type
		if self.type == TileType.WATER:
			self.walkable = False

		# Initialize resources if empty
		if not self.resources:
			self.resources = {}

@dataclass
class Item:
	"""Represents an item that can be in a character's inventory."""
	id: str = field(default_factory=lambda: str(uuid.uuid4()))
	name: str = ""
	description: str = ""
	type: str = "generic"  # e.g., "weapon", "food", "tool", etc.
	rarity: ItemRarity = ItemRarity.COMMON
	quality: ItemQuality = ItemQuality.ORDINARY
	durability: int = 100
	condition: int = 100
	value: int = 1
	weight: float = 1.0
	age: int = 0
	attributes: Dict[str, float] = field(default_factory=dict)
	tags: List[str] = field(default_factory=list)

@dataclass
class Inventory:
	"""Represents a character's inventory."""
	items: List[Item] = field(default_factory=list)
	capacity: float = 50.0
	current_weight: float = 0.0

	def add_item(self, item: Item) -> bool:
		"""Add an item to the inventory if there's capacity."""
		if self.current_weight + item.weight <= self.capacity:
			self.items.append(item)
			self.current_weight += item.weight
			return True
		return False

	def remove_item(self, item_id: str) -> Optional[Item]:
		"""Remove an item from the inventory by ID."""
		for i, item in enumerate(self.items):
			if item.id == item_id:
				removed = self.items.pop(i)
				self.current_weight -= removed.weight
				return removed
		return None

@dataclass
class Need:
	"""Represents a character need (hunger, thirst, etc.)."""
	type: str = "generic"
	current: float = 100.0
	max: float = 100.0
	decay_rate: float = 1.0
	priority: int = 1

	def update(self, time_delta: float):
		"""Update need based on time passed."""
		self.current = max(0, self.current - (self.decay_rate * time_delta))

@dataclass
class Stat:
	"""Represents a character stat (strength, intelligence, etc.)."""
	name: str = "generic"
	value: float = 5.0
	max: float = 10.0
	growth: float = 0.0

@dataclass
class Skill:
	"""Represents a character skill (farming, combat, etc.)."""
	name: str
	category: str
	level: int = 0
	experience: float = 0.0
	max_experience: float = 100.0

	def add_experience(self, amount: float) -> bool:
		"""
		Add experience to the skill, returns True if leveled up.
		"""
		self.experience += amount
		if self.experience >= self.max_experience:
			self.level += 1
			self.experience -= self.max_experience
			self.max_experience *= 1.5  # Each level requires more XP
			return True
		return False

@dataclass
class Trait:
	"""Represents a character trait (brave, shy, etc.)."""
	name: str
	type: str  # "positive", "negative", "neutral"
	description: str = ""
	effect: Dict[str, float] = field(default_factory=dict)

@dataclass
class DNA:
	"""Represents a character's genetic information."""
	height: float = 1.0  # Modifier, 1.0 is average
	build: float = 1.0   # Modifier, 1.0 is average
	skin: str = "fair"
	hair: str = "brown"
	eyes: str = "brown"
	features: Dict[str, float] = field(default_factory=dict)

@dataclass
class Job:
	"""Represents a character's job."""
	title: str = "Unemployed"
	category: str = "None"
	description: str = ""
	skill_requirements: Dict[str, int] = field(default_factory=dict)
	tools: List[str] = field(default_factory=list)
	workspace: StructureType = StructureType.NONE
	productivity: float = 1.0
	satisfaction: float = 1.0
	salary: int = 1

@dataclass
class RelationshipEvent:
	"""Represents an event in a relationship between two characters."""
	event: str
	impact: float
	timestamp: int = field(default_factory=lambda: int(datetime.now().timestamp()))

@dataclass
class Relationship:
	"""Represents a relationship between two characters."""
	target_id: str
	type: RelationshipType = RelationshipType.STRANGER
	value: float = 0.0  # -100 to 100
	history: List[RelationshipEvent] = field(default_factory=list)

@dataclass
class Memory:
	"""Represents a character's memory of an event."""
	id: str = field(default_factory=lambda: str(uuid.uuid4()))
	type: str = ""  # type of memory (achievement, relationship, etc.)
	description: str = ""
	impact: float = 0.0  # How significant the memory is (-10 to 10)
	timestamp: int = 0  # When the memory was formed
	associated_characters: List[str] = field(default_factory=list)
	location: Optional[Coords] = None

@dataclass
class Goal:
	"""Represents a character's goal."""
	id: str = field(default_factory=lambda: str(uuid.uuid4()))
	description: str = ""
	priority: int = 1
	requirements: List[Dict[str, str]] = field(default_factory=list)
	completed: bool = False
	progress: float = 0.0
	deadline: Optional[int] = None

@dataclass
class Personality:
	"""Represents a character's personality."""
	domain: str = "balanced"  # Main personality domain
	traits: Dict[str, str] = field(default_factory=dict)

@dataclass
class Character:
	"""Represents a game character."""
	id: str = field(default_factory=lambda: str(uuid.uuid4()))
	name: str = "Unnamed"
	age: int = 20
	gender: str = "unknown"
	dna: DNA = field(default_factory=DNA)
	stats: Dict[str, Stat] = field(default_factory=dict)
	skills: Dict[str, Skill] = field(default_factory=dict)
	traits: List[Trait] = field(default_factory=list)
	needs: Dict[str, Need] = field(default_factory=dict)
	inventory: Inventory = field(default_factory=Inventory)
	job: Optional[Job] = None
	home: Optional[Coords] = None
	workplace: Optional[Coords] = None
	relationships: Dict[str, Relationship] = field(default_factory=dict)
	memories: List[Memory] = field(default_factory=list)
	goals: List[Goal] = field(default_factory=list)
	emotions: List[Emotion] = field(default_factory=list)  # Current emotions
	mood: EmotionType = EmotionType.NEUTRAL  # Overall mood (dominant emotion)
	action_queue: List[CharacterAction] = field(default_factory=list)
	current_action: CharacterAction = CharacterAction.IDLE
	position: Coords = (0, 0)
	destination: Optional[Coords] = None
	path: List[Coords] = field(default_factory=list)
	personality: Personality = field(default_factory=lambda: Personality(domain="balanced"))
	visible_range: int = 5
	hearing_range: int = 3

@dataclass
class GameTime:
	"""Represents the game's internal time system."""
	year: int = 500
	month: int = 1  # 1-10
	day: int = 1
	hour: int = 8  # Start at 8 AM
	minute: int = 0
	season: Season = Season.THAWBORN
	time_of_day: TimeOfDay = TimeOfDay.FIRSTLIGHT
	day_of_week: int = 1
	total_days: int = 1
	total_hours: int = 8
	total_minutes: int = 0

@dataclass
class Weather:
	"""Represents the current weather conditions."""
	current: WeatherType = WeatherType.CLEAR
	temperature: float = 20.0  # Celsius
	wind_speed: float = 0.0
	precipitation: float = 0.0
	duration: int = 4  # Hours
	next_change: int = 12  # Hour of day when weather changes

@dataclass
class World:
	"""Represents the game world."""
	name: str = "New World"
	size: Tuple[int, int] = (WORLD_WIDTH, WORLD_HEIGHT)
	seed: int = field(default_factory=lambda: int(datetime.now().timestamp()))
	tiles: List[List[Tile]] = field(default_factory=list)
	characters: Dict[str, Character] = field(default_factory=dict)
	time: GameTime = field(default_factory=GameTime)
	weather: Weather = field(default_factory=Weather)
	speed: GameSpeed = GameSpeed.NORMAL
	selected_character_id: Optional[str] = None

	def __post_init__(self):
		# Initialize empty tile grid if not provided
		if not self.tiles:
			self.tiles = [[Tile(type=TileType.GRASS, position=(x, y))
						 for y in range(self.size[1])]
						 for x in range(self.size[0])]