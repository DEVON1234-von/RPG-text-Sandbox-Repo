"""Races system with predefined races and customizable traits"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from enum import Enum


class RaceType(Enum):
    """Available races"""
    HUMAN = "human"
    ELF = "elf"
    DWARF = "dwarf"
    HALFLING = "halfling"
    ORC = "orc"
    TIEFLING = "tiefling"
    DRAGONBORN = "dragonborn"
    GNOME = "gnome"
    HALF_ELF = "half_elf"
    HALF_ORC = "half_orc"


@dataclass
class RaceAbility:
    """Racial ability bonuses"""
    name: str
    description: str
    bonus_type: str  # "stat", "skill", "spell", "trait"
    bonus_target: str  # stat name, skill name, etc
    bonus_amount: int = 1
    bonus_value: int = 0  # Additional value like +2 to a stat


@dataclass
class Race:
    """Race definition with traits and bonuses"""
    id: str
    name: str
    description: str
    size: str = "Medium"  # Small, Medium, Large
    speed: int = 30  # feet per turn
    
    # Stat bonuses
    stat_bonuses: Dict[str, int] = field(default_factory=dict)  # stat -> bonus
    # Example: {"strength": 2, "constitution": 1}
    
    # Skills and traits
    natural_abilities: List[str] = field(default_factory=list)
    skill_proficiencies: List[str] = field(default_factory=list)
    spell_affinities: Dict[str, int] = field(default_factory=dict)  # spell -> bonus
    
    # Combat traits
    natural_weapons: List[str] = field(default_factory=list)
    resistances: List[str] = field(default_factory=list)
    vulnerabilities: List[str] = field(default_factory=list)
    immunities: List[str] = field(default_factory=list)
    
    # Life traits
    lifespan: int = 80  # average years
    maturation_age: int = 18
    height_range: str = "5-6 ft"  # example
    
    def get_stat_bonus(self, stat: str) -> int:
        """Get bonus for a stat"""
        return self.stat_bonuses.get(stat, 0)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "size": self.size,
            "speed": self.speed,
            "stat_bonuses": self.stat_bonuses,
            "natural_abilities": self.natural_abilities,
            "skill_proficiencies": self.skill_proficiencies,
            "resistances": self.resistances,
            "immunities": self.immunities,
        }


class RaceSystem:
    """Manages all playable races"""
    
    # Default races inspired by D&D 5e
    DEFAULT_RACES = {
        "human": Race(
            id="human",
            name="Human",
            description="Versatile and ambitious, humans are found in every corner of the world",
            size="Medium",
            speed=30,
            stat_bonuses={"strength": 1, "dexterity": 1, "constitution": 1, 
                         "intelligence": 1, "wisdom": 1, "charisma": 1},
            natural_abilities=["adaptability", "extra_skill"],
            skill_proficiencies=[],
            lifespan=80,
            maturation_age=18,
        ),
        "elf": Race(
            id="elf",
            name="Elf",
            description="Graceful and long-lived, elves are known for their magical affinity",
            size="Medium",
            speed=30,
            stat_bonuses={"dexterity": 2},
            natural_abilities=["darkvision", "keen_senses", "fey_ancestry"],
            skill_proficiencies=["perception"],
            spell_affinities={"magic": 1},
            lifespan=750,
            maturation_age=100,
        ),
        "dwarf": Race(
            id="dwarf",
            name=""Dwarf",
            description="Stout and strong, dwarves are master builders and warriors",
            size="Medium",
            speed=25,
            stat_bonuses={"constitution": 2},
            natural_abilities=["darkvision", "stonecunning", "dwarven_resilience"],
            skill_proficiencies=[],
            resistances=["poison"],
            lifespan=350,
            maturation_age=50,
        ),
        "orc": Race(
            id="orc",
            name="Orc",
            description="Fierce and powerful, orcs are driven by strength and honor",
            size="Medium",
            speed=30,
            stat_bonuses={"strength": 2, "constitution": 1},
            natural_abilities=["darkvision", "aggressive", "powerful_build"],
            skill_proficiencies=["intimidation"],
            natural_weapons=["tusks"],
            lifespan=80,
            maturation_age=14,
        ),
        "halfling": Race(
            id="halfling",
            name="Halfling",
            description="Small and nimble, halflings are known for luck and cunning",
            size="Small",
            speed=25,
            stat_bonuses={"dexterity": 2},
            natural_abilities=["lucky", "halfling_nimbleness"],
            skill_proficiencies=[],
            lifespan=150,
            maturation_age=20,
        ),
        "tiefling": Race(
            id="tiefling",
            name="Tiefling",
            description="Infernal heritage marks these creatures with otherworldly features",
            size="Medium",
            speed=30,
            stat_bonuses={"charisma": 2, "intelligence": 1},
            natural_abilities=["darkvision", "hellish_resistance", "infernal_legacy"],
            spell_affinities={"fire": 1, "magic": 1},
            resistances=["fire"],
            lifespan=100,
            maturation_age=18,
        ),
        "dragonborn": Race(
            id="dragonborn",
            name="Dragonborn",
            description="Dragon-descended warriors with power in their blood",
            size="Medium",
            speed=30,
            stat_bonuses={"strength": 2, "charisma": 1},
            natural_abilities=["draconic_ancestry", "breath_weapon"],
            skill_proficiencies=[],
            natural_weapons=["claws"],
            lifespan=80,
            maturation_age=15,
        ),
    }
    
    def __init__(self, custom_races: Optional[Dict[str, Race]] = None):
        self.races = dict(self.DEFAULT_RACES)
        if custom_races:
            self.races.update(custom_races)
    
    def get_race(self, race_id: str) -> Optional[Race]:
        """Get race by ID"""
        return self.races.get(race_id)
    
    def add_race(self, race: Race) -> None:
        """Add custom race"""
        self.races[race.id] = race
    
    def list_races(self) -> List[str]:
        """List all available races"""
        return list(self.races.keys())
    
    def apply_race_bonuses(self, character: Any, race_id: str) -> bool:
        """Apply race bonuses to character"""
        race = self.get_race(race_id)
        if not race:
            return False
        
        # Apply stat bonuses
        for stat, bonus in race.stat_bonuses.items():
            # This assumes character has these attributes
            if stat == "strength":
                character.strength += bonus
            elif stat == "dexterity":
                character.dexterity += bonus
            elif stat == "constitution":
                character.constitution += bonus
                character.max_health += bonus * 5
            elif stat == "intelligence":
                character.intelligence += bonus
            elif stat == "wisdom":
                character.wisdom += bonus
            elif stat == "charisma":
                character.charisma += bonus
        
        # Add skills
        skills = character.get_property("skills", {})
        for skill in race.skill_proficiencies:
            skills[skill] = skills.get(skill, 0) + 1
        character.update_property("skills", skills)
        
        # Add abilities
        abilities = character.get_property("abilities", [])
        abilities.extend(race.natural_abilities)
        character.update_property("abilities", abilities)
        
        # Add resistances
        resistances = character.get_property("resistances", [])
        resistances.extend(race.resistances)
        character.update_property("resistances", resistances)
        
        character.update_property("race", race_id)
        return True
