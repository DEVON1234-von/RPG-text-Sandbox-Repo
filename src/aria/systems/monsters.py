"""Monster and creature system"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
import random


class MonsterType(Enum):
    """Monster classifications"""
    BEAST = "beast"
    UNDEAD = "undead"
    HUMANOID = "humanoid"
    DRAGON = "dragon"
    ELEMENTAL = "elemental"
    FIEND = "fiend"
    GIANT = "giant"
    MONSTROSITY = "monstrosity"
    PLANT = "plant"
    CONSTRUCT = "construct"


class MonsterSize(Enum):
    """Monster sizes"""
    TINY = ("Tiny", 1)
    SMALL = ("Small", 2)
    MEDIUM = ("Medium", 4)
    LARGE = ("Large", 8)
    HUGE = ("Huge", 16)
    GARGANTUAN = ("Gargantuan", 32)


@dataclass
class Monster:
    """Monster/creature definition"""
    id: str
    name: str
    description: str
    monster_type: MonsterType
    size: MonsterSize = MonsterSize.MEDIUM
    
    # Stats
    armor_class: int = 10
    health: int = 10
    speed: int = 30
    
    # Ability scores
    strength: int = 10
    dexterity: int = 10
    constitution: int = 10
    intelligence: int = 10
    wisdom: int = 10
    charisma: int = 10
    
    # Combat
    attack_bonus: int = 0
    damage_dice: str = "1d6"  # Damage roll format
    damage_type: str = "slashing"
    special_attacks: List[str] = field(default_factory=list)
    
    # Traits
    skills: Dict[str, int] = field(default_factory=dict)
    resistances: List[str] = field(default_factory=list)
    immunities: List[str] = field(default_factory=list)
    vulnerabilities: List[str] = field(default_factory=list)
    
    # Abilities
    natural_abilities: List[str] = field(default_factory=list)
    languages: List[str] = field(default_factory=list)
    
    # Challenge and rewards
    challenge_rating: float = 0.5  # 0-30
    experience_reward: int = 100
    loot_table: List[str] = field(default_factory=list)
    
    def calculate_modifier(self, ability_score: int) -> int:
        """Calculate ability modifier"""
        return (ability_score - 10) // 2
    
    def get_armor_class(self) -> int:
        """Get effective armor class"""
        dex_mod = self.calculate_modifier(self.dexterity)
        return max(self.armor_class, 10 + dex_mod)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "type": self.monster_type.value,
            "size": self.size.value[0],
            "ac": self.get_armor_class(),
            "hp": self.health,
            "speed": self.speed,
            "challenge": self.challenge_rating,
            "xp": self.experience_reward,
        }


class MonsterSystem:
    """Manages monsters and creatures"""
    
    # Default monsters inspired by D&D 5e
    DEFAULT_MONSTERS = {
        "goblin": Monster(
            id="goblin",
            name="Goblin",
            description="A small, green-skinned humanoid prone to mischief",
            monster_type=MonsterType.HUMANOID,
            size=MonsterSize.SMALL,
            armor_class=15,
            health=7,
            strength=8,
            dexterity=14,
            constitution=10,
            intelligence=10,
            wisdom=8,
            charisma=8,
            attack_bonus=2,
            damage_dice="1d6+2",
            damage_type="slashing",
            challenge_rating=0.25,
            experience_reward=50,
            loot_table=["copper_coins", "dagger"],
        ),
        "orc_warrior": Monster(
            id="orc_warrior",
            name="Orc Warrior",
            description="A muscular orc brandishing a greatsword",
            monster_type=MonsterType.HUMANOID,
            size=MonsterSize.LARGE,
            armor_class=13,
            health=15,
            strength=16,
            dexterity=12,
            constitution=14,
            intelligence=8,
            wisdom=11,
            charisma=10,
            attack_bonus=3,
            damage_dice="2d6+3",
            damage_type="slashing",
            special_attacks=["aggressive_charge"],
            challenge_rating=1,
            experience_reward=200,
            loot_table=["silver_coins", "greatsword", "hide_armor"],
        ),
        "dragon_wyrmling": Monster(
            id="dragon_wyrmling",
            name="Red Dragon Wyrmling",
            description="A young red dragon, barely larger than a person",
            monster_type=MonsterType.DRAGON,
            size=MonsterSize.LARGE,
            armor_class=17,
            health=33,
            strength=15,
            dexterity=10,
            constitution=13,
            intelligence=12,
            wisdom=11,
            charisma=10,
            attack_bonus=4,
            damage_dice="1d10+2",
            damage_type="piercing",
            special_attacks=["fire_breath"],
            resistances=["fire"],
            natural_abilities=["flight", "fire_immunity"],
            challenge_rating=3,
            experience_reward=700,
            loot_table=["gold_coins", "ruby", "spell_scroll"],
        ),
        "ghost": Monster(
            id="ghost",
            name="Ghost",
            description="A translucent spirit haunting these halls",
            monster_type=MonsterType.UNDEAD,
            size=MonsterSize.MEDIUM,
            armor_class=11,
            health=22,
            strength=7,
            dexterity=13,
            constitution=10,
            intelligence=10,
            wisdom=12,
            charisma=17,
            attack_bonus=3,
            damage_dice="1d6",
            damage_type="psychic",
            immunities=["poison", "exhaustion"],
            natural_abilities=["ethereal", "possession"],
            challenge_rating=2,
            experience_reward=450,
            loot_table=[],
        ),
        "fire_elemental": Monster(
            id="fire_elemental",
            name="Fire Elemental",
            description="A humanoid creature made of living flames",
            monster_type=MonsterType.ELEMENTAL,
            size=MonsterSize.LARGE,
            armor_class=15,
            health=39,
            strength=10,
            dexterity=17,
            constitution=16,
            intelligence=6,
            wisdom=10,
            charisma=7,
            attack_bonus=3,
            damage_dice="2d6+3",
            damage_type="fire",
            resistances=["bludgeoning", "piercing", "slashing"],
            immunities=["fire", "poison"],
            natural_abilities=["fire_form"],
            challenge_rating=2,
            experience_reward=450,
            loot_table=[],
        ),
    }
    
    def __init__(self, custom_monsters: Optional[Dict[str, Monster]] = None):
        self.monsters = dict(self.DEFAULT_MONSTERS)
        if custom_monsters:
            self.monsters.update(custom_monsters)
    
    def get_monster(self, monster_id: str) -> Optional[Monster]:
        """Get monster by ID"""
        return self.monsters.get(monster_id)
    
    def add_monster(self, monster: Monster) -> None:
        """Add custom monster"""
        self.monsters[monster.id] = monster
    
    def list_monsters(self) -> List[str]:
        """List all available monsters"""
        return list(self.monsters.keys())
    
    def get_monsters_by_type(self, monster_type: MonsterType) -> List[Monster]:
        """Get all monsters of a type"""
        return [m for m in self.monsters.values() if m.monster_type == monster_type]
    
    def get_monsters_by_cr(self, min_cr: float, max_cr: float) -> List[Monster]:
        """Get monsters by challenge rating range"""
        return [m for m in self.monsters.values() if min_cr <= m.challenge_rating <= max_cr]
    
    def spawn_random_monster(self, challenge_rating: float) -> Optional[Monster]:
        """Spawn random monster of given CR"""
        suitable = self.get_monsters_by_cr(challenge_rating * 0.5, challenge_rating * 1.5)
        if not suitable:
            return None
        return random.choice(suitable)
