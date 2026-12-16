# Summary

[early_info]

Requests random mirrored saves.

# Input Parameters
* [input:Obtained_Amount] (Integer) - Number of mirrored saves to request.
* [input:Mirrored_Save_Request_Event_Name] (String) - Name of the request event. This is passed to the event, so that different requests can be distinguished.

# Usage
Version 7.3 introduced mirrored saves,
which is a save file that can be asynchronously accessed by other players.

This node can be used to get random mirrored saves.
This could be used to get data from other players that may not be online right now,
but have played the same stage before and left a mirrored save.

The result of the request is available from [node:when_mirrored_save_is_retrieved],
which should be mounted to the same entity.

# Example
In the example, we have a mirrored save that holds favorite element of the player.
We would like to get a sample of those mirrored saves and print the elements.

When the tab is selected, we request 5 random mirrored saves.
When the mirrored saves are retrieved, we check that it is the correct request
(checking the request event name) and check that the request was successful.
If all checks are good, we iterate over the dictionary values
and print the value in the mirrored save.
[image:request_random_mirrored_save_example]

# Notes
* [input:Obtained_Amount] can be 0.
  It will trigger [node:when_mirrored_save_is_retrieved] with 0 mirror saves
  if the request is successful.
* There appears to be no upper bound for [input:Obtained_Amount].
  However, the number of retrieved mirror saves could not exceed 1000,
  because of the size restriction on dictionary.
  This requires more testing.
* The number of retrieved mirrored saves can be less than [input:Obtained_Amount].
* It appears that you can obtain mirrored saves of players in the stage from this node,
  but more testing is needed.
* There is a rate limit of roughly 1 request per 5 seconds.
  [node:when_mirrored_save_is_retrieved] will return `Too many requests`
  and fail to retrieve mirrored saves if the limit is hit.
  This rate limit is shared with other mirrored save retrieval nodes.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~20 units to run on average.

# See Also
* [node:request_random_mirrored_save_in_corresponding_primary_key_range]
* [node:request_specified_player_mirrored_save]
* [node:when_mirrored_save_is_retrieved]

# Authors
* kokokokomi222