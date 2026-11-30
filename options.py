from dataclasses import dataclass
from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

class WarriorArmor(Choice):
    """
    Do You Want Sphere One Warrior Armor?
    """
    display_name = "Forced Sphere One Warrior Armor?"
    option_Disabled = 0
    option_Global = 1
    option_Local = 2
    default = option_Global

@dataclass
class EternalSeniaOptions(PerGameCommonOptions):
    warriorarmor: WarriorArmor