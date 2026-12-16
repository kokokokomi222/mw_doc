# Summary

[early_info]

Triggers after request is made for player credentials of friends with mirrored saves,
returning players' credentials if the request is successful.

# Output Values
* [output:Player_Credential_Request_Event_Name] (String) - Name of the request event.
* [output:Player_Credential_Request_Result] (Enumeration) - One of `Too many requests`, `Player credential request timed out`, `Success`, and `Request Failure`.
* [output:Player_Credential_List] (List of Player Credentials) - List of player credentials retrieved.

# Usage
Version 7.3 introduced mirrored saves
and the ability to asynchronously send data to other players.
**Player credential** of a player is needed in order to
get a mirrored save from the player, or to send a notification to the player.

This node triggers after running [node:request_player_credentials_for_friends_with_save_data],
giving the result of the request for player credentials.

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
* [output:Player_Credential_Request_Result] returns `Too many requests`
  when roughly more than 1 request are made per 5 seconds.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:request_player_credentials_for_friends_with_save_data]
* [node:get_target_player_credential]

# Authors
* kokokokomi222