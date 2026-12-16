# Summary

[early_info]

Requests nicknames of players from credentials.

# Input Parameters
* [input:Player_Credential_List] (List of Player Credentials) - List of player credentials to get the nicknames for.
* [input:Nickname_Request_Event_Name] (String) - Name of the request event. This is passed to the event, so that different requests can be distinguished.

# Usage
Version 7.3 introduced mirrored saves
and the ability to asynchronously send data to other players.
Use this node to get player nicknames associated with a mirrored save or a notification.

The result of this node can be obtained from [node:when_player_nickname_is_retrieved].

Use [node:get_player_nickname] instead to get the nickname of players currently in the stage.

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
* If [input:Player_Credential_List] is the empty list,
  [node:when_player_nickname_is_retrieved] still triggers.
* [input:Player_Credential_List] can have duplicate entries.
* [input:Player_Credential_List] can have invalid player credentials.
  Invalid entries are removed.
* This node appears to be able to retrieve the nickname of player
  who has asynchronous interaction features disabled.
  But more testing is needed.
* There is a rate limit of roughly 1 request per 5 seconds.
  [node:when_player_nickname_is_retrieved] will return `Too many requests`
  and fail to retrieve the nicknames if the limit is hit.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~25 units to run on average.

# See Also
* [node:when_player_nickname_is_retrieved]
* [node:get_player_nickname]

# Authors
* kokokokomi222