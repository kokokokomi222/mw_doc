# Summary

[early_info]

Requests player credentials for a player's friends with mirrored save for this stage.

# Input Parameters
* [input:Target_Player] (Entity) - Player entity to get the credentials of friends from.
* [input:Player_Credential_Request_Event_Name] (String) - Name of the request event. This is passed to the event, so that different requests can be distinguished.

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

This node lets you get credentials of friends, who have a mirrored save for this stage.

# Example
In this example, when a player selects the tab,
we want to print nicknames of friends of the player
that played this stage and left a mirrored save.

When the tab is selected, we first request
credentials of friends of the player with a mirrored save.

When the credentials are retrieved,
we check that it is the correct request
(checking the request event name) and check that the request was successful.
If all checks are good, we request the nicknames of the credentials we obtained.

When the nicknames are retrieved,
we check that it is the correct request
(checking the request event name) and check that the request was successful.
If all checks are good, we iterate over the returned dictionary values and print them.
[image:request_player_credentials_for_friends_with_save_data_example]
TODO: I could not fully test this node graph at the time of writing.

# Notes
* If [input:Target_Player] is not a player entity,
  this node raises "Entity does not exist" error, which can be misleading.
  [node:when_player_credentials_for_friends_with_save_data_are_retrieved] does not trigger.
* This node appears to function normally
  when [input:Target_Player] has asynchronous interaction features disabled.
  But more testing is needed.
* There is a rate limit of roughly 1 request per 5 seconds.
  [node:when_player_credentials_for_friends_with_save_data_are_retrieved]
  will return `Too many requests` and fail to retrieve the credentials if the limit is hit. More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~8 units to run on average.

# See Also
* [node:get_target_player_credential]
* [node:when_player_credentials_for_friends_with_save_data_are_retrieved]

# Authors
* kokokokomi222