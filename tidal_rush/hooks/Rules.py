from typing import Optional
from worlds.AutoWorld import World

from ..Helpers import clamp, get_items_with_value, get_option_value, get_items_for_player, is_option_enabled
from BaseClasses import MultiWorld, CollectionState

import logging
import re

# Sometimes you have a requirement that is just too messy or repetitive to write out with boolean logic.
# Define a function here, and you can use it in a requires string with {function_name()}.
def overfishedAnywhere(world: World, state: CollectionState, player: int):
    """Has the player collected all fish from any fishing log?"""
    for cat, items in world.item_name_groups:
        if cat.endswith("Fishing Log") and state.has_all(items, player):
            return True
    return False

# You can also pass an argument to your function, like {function_name(15)}
# Note that all arguments are strings, so you'll need to convert them to ints if you want to do math.
def anyClassLevel(state: CollectionState, player: int, level: str):
    """Has the player reached the given level in any class?"""
    for item in ["Figher Level", "Black Belt Level", "Thief Level", "Red Mage Level", "White Mage Level", "Black Mage Level"]:
        if state.count(item, player) >= int(level):
            return True
    return False

# You can also return a string from your function, and it will be evaluated as a requires string.
def requiresMelee():
    """Returns a requires string that checks if the player has unlocked the tank."""
    return "|Figher Level:15| or |Black Belt Level:15| or |Thief Level:15|"

def hasFullyUnlockedShatterstoneSystem():
    """Tell whether the player has fully unlocked the Shatterstone system."""
    return "|Shatterstone System Galactic Coordinates| AND |Shatterstone Caverns Location Map| AND |Mangrove Marsh Location Map| AND |Timberfall Peak Location Map|"

def hasEnoughTrophiesForVictory(world: World, multiworld: MultiWorld, player: int):
    """Tell whether the player has earned enough trophies for victory goal."""
    trophy_count_option_name = "nb_of_trophies_victory"
    trophy_count_option_value_for_all = 31
    global_trophy_category_name = "Trophy"
    
    nb_of_trophies_victory = get_option_value(multiworld, player, trophy_count_option_name)
    
    if nb_of_trophies_victory == trophy_count_option_value_for_all:
        return f"|@{global_trophy_category_name}:ALL|"
    
    c = 0
    
    for trophy_name in world.item_name_groups[global_trophy_category_name]:
        for item in get_items_for_player(multiworld, player):
            if trophy_name == item.name:
                c += 1

    nb_of_trophies_victory = min(nb_of_trophies_victory, c)

    return f"|@{global_trophy_category_name}:{nb_of_trophies_victory}|"

def hasAllTypesOfTrophies(multiworld: MultiWorld, player: int):
    is_all_trophy_types_enabled = is_option_enabled(multiworld, player, "all_trophy_types")
    
    if not is_all_trophy_types_enabled:
        return "|@Trophy|"
    
    conditions = []
    
    if is_option_enabled(multiworld, player, "grand_prix_trophy") and is_option_enabled(multiworld, player, "grand_prix"):
        conditions.append("|@Grand Prix Trophy|")

    if is_option_enabled(multiworld, player, "jeweled_trophy"):
        conditions.append("|@Jeweled Trophy|")

    if is_option_enabled(multiworld, player, "campaign_trophy") and is_option_enabled(multiworld, player, "campaign"):
        conditions.append("|@Campaign Trophy|")

    return " AND ".join(conditions)

def areModesAllUnlocked(game_mode: str = "Race", speed_class: str = "1500", laps: str = "3", mirror_mode: bool = False, boost_only_mode: bool = False):
    conditions = [
        f"|{game_mode} Unlocked|",
        f"|{speed_class}cc Unlocked|",
        f"|{laps}L Unlocked|",
    ]
    
    if mirror_mode:
        conditions.append("|Mirror Unlocked|")
        
    if boost_only_mode:
        conditions.append("|Boost-Only Unlocked|")

    return " AND ".join(conditions)