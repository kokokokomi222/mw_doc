# Summary

[early_info]

Checks whether the player has asynchronous interaction features enabled.

# Input Parameters
* [input:Player_Entity] (Entity) - Player entity to check.

# Output Values
* [output:Allow_Usage] (Boolean) - `Yes` if the asynchronous interaction feature is enabled.

# Usage
Version 7.3 introduced mirrored saves
and the ability to asynchronously send data to other players.
These features can be disabled by players in the settings menu.
[image:asynchronous_setting]
This node checks whether a player has this feature enabled.

# Example
In this example, we make a mirrored save for the player that selects the tab.
Before saving, we check whether the player has asynchronous interaction features enabled.
[image:check_player_wonderland_save_access_permissions_example]

# Notes
* If [input:Player_Entity] is not a player entity,
  this node raises "Entity does not exist" error, which can be misleading,
  and returns `No`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:get_target_player_credential]

# Authors
* kokokokomi222