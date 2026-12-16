# Summary
Gets player's nickname.

# Input Parameters
* [input:Player_Entity] (Entity) - Player entity.

# Output Values
* [output:Player_Nickname] (String) - Nickname of the player.

# Usage
Use this node to get the nickname of the player,
as the player set in their Genshin profile.

To get nicknames of the player's friends or from random mirror saves,
use [node:request_player_nickname] instead.

# Example
In this example, we iterate over all player entities
and print their nicknames.
[image:get_player_nickname_example]

# Notes
* If [input:Player_Entity] is not a player entity,
  this node raises "Entity does not exist" error,
  which can be misleading.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:request_player_nickname]

# Authors
* kokokokomi222