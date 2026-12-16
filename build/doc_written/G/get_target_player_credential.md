# Summary

[early_info]

Gets player credential.

# Input Parameters
* [input:Target_Player] (Entity) - Player entity to get the credential from.

# Output Values
* [output:Player_Credential] (Player Credential) - Player credential of the player.

# Usage
Version 7.3 introduced mirrored saves
and the ability to asynchronously send data to other players.
**Player credential** of a player is needed in order to
get a mirrored save from the player, or to send a notification to the player.

Player credential is a secret value associated with the player's account.
It has a separate data type and cannot be converted to integer.
It also cannot be stored in in-game saves, mirrored saves, or notifications.
Player credential is also specific to the current stage:
when another instance of the stage runs,
the credentials are different even for the same player.
You could consider player credential as
the cryptographic hash of player UID and the stage instance.
So you cannot persist player credentials.

Use this node to get a player's credential.

# Example
In this example, we want to print values from mirror saves of players in the stage
when a player selects the tab.

When tab is selected, we iterate over all players on the field
and insert the credential of the player to a local variable list.
After the iteration is over, we request the mirrored saves of those player credentials.

When the mirrored saves are retrieved, we check that it is the correct request
(checking the request event name) and check that the request was successful.
If all checks are good, we iterate over the dictionary values
and print the value in the mirrored save.
[image:request_specified_player_mirrored_save_example]

# Notes
* If [input:Player_Entity] is not a player entity,
  this node raises "Entity does not exist" error, which can be misleading,
  and returns an invalid credential.
  This invalid credential value stays the same during a stage,
  but changes on a different run of the stage.
* If [input:Player_Entity] has asynchronous interaction features disabled,
  this node still returns the credential of the player.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:request_send_player_notification]
* [node:request_specified_player_mirrored_save]
* [node:check_player_wonderland_save_access_permissions]

# Authors
* kokokokomi222