# Summary

[early_info]

Triggers after nickname request, returning players' nicknames if the request is successful.

# Output Values
* [output:Nickname_Request_Event_Name] (String) - Name of the request event.
* [output:Request_Result] (Enumeration) - One of `Too many requests`, `Nickname request timed out`, `Success`, and `Request Failure`.
* [output:Player_Nickname_Dictionary] (Dictionary) - Keys are player credentials, values are nicknames as strings.

# Usage
Version 7.3 introduced mirrored saves
and the ability to asynchronously send data to other players.
Use this node to get player nicknames associated with a mirrored save or a notification.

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
  when roughly more than 1 request is made per 5 second.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~18 units to run on average.

# See Also
* [node:get_target_player_credential]

# Authors
* kokokokomi222