from typing import Optional, Any
from BaseClasses import MultiWorld
import logging


# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the category, False to disable it, or None to use the default behavior
def before_is_category_enabled(multiworld: MultiWorld, player: int, category_name: str) -> Optional[bool]:
    from ..Helpers import is_option_enabled, get_option_value
    
    # Handle difficulties.
    difficulty = get_option_value(multiworld, player, "difficulty")
    
    if category_name == "Normal Difficulty":
        return difficulty >= 1
    if category_name == "Hard Difficulty":
        return difficulty >= 2
    if category_name == "Nightmare Difficulty":
        return difficulty >= 3

    # Force at least race mode.
    if category_name == "Race":
        is_gp_enabled = is_option_enabled(multiworld, player, "grand_prix")
        
        if is_gp_enabled:
            return True
        
        is_time_trial_enabled = is_option_enabled(multiworld, player, "time_trial")
        is_race_enabled = is_option_enabled(multiworld, player, "race_mode")
        
        if not is_time_trial_enabled and not is_race_enabled:
            return True

    # Force at least 1500cc.
    if category_name == "1500cc":
        is_500cc_enabled = is_option_enabled(multiworld, player, "speed_500cc")
        is_1000cc_enabled = is_option_enabled(multiworld, player, "speed_1000cc")
        is_1500cc_enabled = is_option_enabled(multiworld, player, "speed_1500cc")
        is_2000cc_enabled = is_option_enabled(multiworld, player, "speed_2000cc")
    
        if not is_500cc_enabled and not is_1000cc_enabled and not is_1500cc_enabled and not is_2000cc_enabled:
            return True

    # Force at least 3 laps.
    if category_name == "3-Laps":
        is_3_laps_enabled = is_option_enabled(multiworld, player, "endurance_3_laps")
        is_5_laps_enabled = is_option_enabled(multiworld, player, "endurance_5_laps")
    
        if not is_3_laps_enabled and not is_5_laps_enabled:
            return True
    
    # Force at least jeweled cups.
    if category_name == "Jeweled Trophy":
        are_gp_trophies_enabled = is_option_enabled(multiworld, player, "grand_prix_trophy")
        are_jeweled_trophies_enabled = is_option_enabled(multiworld, player, "jeweled_trophy")
        
        if not are_gp_trophies_enabled and not are_jeweled_trophies_enabled:
            return True
    
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the item, False to disable it, or None to use the default behavior
def before_is_item_enabled(multiworld: MultiWorld, player: int, item:  dict[str, Any]) -> Optional[bool]:
    from ..Helpers import get_option_value
    
    nb_of_jeweled_trophies = get_option_value(multiworld, player, "nb_of_jeweled_trophies")

    if item["name"] == "Ruby Trophy":
        return nb_of_jeweled_trophies >= 1

    if item["name"] == "Sapphire Trophy":
        return nb_of_jeweled_trophies >= 2

    if item["name"] == "Emerald Trophy":
        return nb_of_jeweled_trophies >= 3

    if item["name"] == "Topaz Trophy":
        return nb_of_jeweled_trophies >= 4

    if item["name"] == "Amethyst Trophy":
        return nb_of_jeweled_trophies >= 5

    if item["name"] == "Aquamarine Trophy":
        return nb_of_jeweled_trophies >= 6
    
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the location, False to disable it, or None to use the default behavior
def before_is_location_enabled(multiworld: MultiWorld, player: int, location:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the event, False to disable it, or None to use the default behavior
def before_is_event_enabled(multiworld: MultiWorld, player: int, event:  dict[str, Any]) -> Optional[bool]:
    return None
