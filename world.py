from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import items, regions, locations
from . import options as eternal_senia_options

class EternalSeniaWorld(World):
    """
    Eternal Senia is a 2015 freeware rpgmaker vx ace action rpg that revolves around "bump combat", with a female protagonist looking for her adoptive older sister. 
    It includes multiple chests, boss rewards, and rewards from npcs.
    """
    game = "Eternal Senia"
    origin_region_name = "Tower Entrance"

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID
    options = eternal_senia_options.EternalSeniaOptions
    options_dataclass = eternal_senia_options.EternalSeniaOptions
    
    
    def create_regions(self) -> None:
        regions.create_connect_regions(self)
        locations.create_all_locations(self)
        for loc in locations.location_rules:
            self.set_rule(self.get_location(loc.loc), loc.rule)
        #from Utils import visualize_regions
        #visualize_regions(self.multiworld.get_region("Tower Entrance", self.player), "my_world.puml")
    
    def create_items(self) -> None:
        chest = self.get_location("Connection Test Chest")
        chest.place_locked_item(self.create_item("Connection Test Item"))
        items.create_all_items(self)

        
    def create_item(self, name: str) -> items.EternalSeniaItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)
        
    