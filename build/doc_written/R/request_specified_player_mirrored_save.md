# Summary

[early_info]

Requests mirrored save of a player.

# Input Parameters
* [input:Player_Credential_List] (List of Player Credentials) - List of player credentials to get the mirrored save from.
* [input:Mirrored_Save_Request_Event_Name] (String) - Name of the request event. This is passed to the event, so that different requests can be distinguished.

# Usage
Version 7.3 introduced mirrored saves,
which is a save file that can be asynchronously accessed by other players.

This node can be used to get mirrored saves from credentials.
This could be used to get data from friends
(using [node:request_player_credentials_for_friends_with_save_data]),
from players that sent notifications to the player,
or from players currently in the stage (using [node:get_target_player_credential]).

The result of the request is available from [node:when_mirrored_save_is_retrieved],
which should be mounted to the same entity.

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
* If [input:Player_Credential_List] is the empty list,
  [node:when_mirrored_save_is_retrieved] still triggers.
* [input:Player_Credential_List] can have duplicate entries.
* [input:Player_Credential_List] can have invalid player credentials.
  Invalid entries are removed.
* There is a rate limit of roughly 1 request per 5 seconds.
  [node:when_mirrored_save_is_retrieved] will return `Too many requests`
  and fail to retrieve mirrored saves if the limit is hit.
  This rate limit is shared with other mirrored save retrieval nodes.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~16 units to run on average.

# See Also
* [node:request_random_mirrored_save]
* [node:request_random_mirrored_save_in_corresponding_primary_key_range]
* [node:when_mirrored_save_is_retrieved]

# Authors
* kokokokomi222