from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rule_builder.rules import Rule, Has, HasAll, HasAny, True_
from BaseClasses import Entrance, Region
from dataclasses import dataclass

if TYPE_CHECKING:
    from .world import EternalSeniaWorld
    
    
@dataclass
class EternalSeniaEntranceRule():
    source: str
    rule: Rule

EternalSenia_Regions: dict[str, list[EternalSeniaEntranceRule]] = {
    #"Example": [
        #EternalSeniaEntranceRule("Menu", True_())
    #],
    "Warrior Armor": [
        EternalSeniaEntranceRule("Tower Entrance", Has("Warrior Armor")),
    ],
    "Fine Wood" : [
        EternalSeniaEntranceRule("Warrior Armor", Has("Fine Wood", 2)),
    ],
    "Frontier" : [
        EternalSeniaEntranceRule("Fine Wood", True_()),
    ],
    "Frontier - Fairy Attack" : [
        EternalSeniaEntranceRule("Frontier", Has("Fairy Attack")),
    ],
    "Sanctum" : [
        EternalSeniaEntranceRule("Frontier - Fairy Attack", True_())
    ],
    "Sanctum - Scores & Blue Crystal" : [
        EternalSeniaEntranceRule("Sanctum", HasAll("Score: the Other Side of Sorrow - part I", "Score: the Other Side of Sorrow - part 2", "Blue Crystal"))
    ],
}


def create_connect_regions(world: EternalSeniaWorld) -> None:
    create_regions(world)
    connect_regions(world)
def create_regions(world: EternalSeniaWorld) -> None:
    logging.info("Regions")
    regions = []
    world.multiworld.regions += regions
    for _ in EternalSenia_Regions.keys():
        temp_reg = Region(_, world.player, world.multiworld)
        regions.append(temp_reg)
    regions.append(Region("Tower Entrance", world.player, world.multiworld))
    logging.info(regions)
    world.multiworld.regions += regions

def connect_regions(world: EternalSeniaWorld) -> None:
    for region in EternalSenia_Regions.keys():
        for ent in EternalSenia_Regions[region]:
            logging.info(region)
            logging.info("Connecting " + ent.source + " To " + region )
            reg1 = world.get_region(region)
            reg2 = world.get_region(ent.source)
            reg2.connect(reg1, "", ent.rule)