from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule, CanReachLocation

if TYPE_CHECKING:
    from .world import DodoReMiWorld

def set_all_rules(world: DodoReMiWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: DodoReMiWorld) -> None:
    pass
def set_all_location_rules(world: DodoReMiWorld) -> None:
    pass
def set_completion_condition(world: DodoReMiWorld) -> None:
    world.multiworld.completion_condition[world.player] = lambda state: state.has("Dodo Re Mi Unlock", world.player)
