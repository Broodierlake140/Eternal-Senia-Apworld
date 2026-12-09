from dataclasses import dataclass
from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

class WarriorArmor(Choice):
    """
    Do You Want Sphere One Warrior Armor?
    """
    display_name = "Force Sphere One Warrior Armor?"
    option_Disabled = 0
    option_Global = 1
    option_Local = 2
    default = option_Global

class Two_Handed_Sword(Choice):
    """
    Do You Want Sphere One Two-Handed Sword?
    """
    display_name = "Force Sphere One Two-Handed Sword?"
    option_Disabled = 0
    option_Global = 1
    option_Local = 2
    default = option_Global

@dataclass
class EternalSeniaOptions(PerGameCommonOptions):
    warriorarmor: WarriorArmor
    two_handed_sword: Two_Handed_Sword