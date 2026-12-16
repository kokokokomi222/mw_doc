# Summary

[early_info]

Requests random mirrored saves, which have the primary key in a certain range.

# Input Parameters
* [input:Min_Primary_Key] (Integer) - Minimum primary key of the mirrored saves to request. This minimum bound is inclusive.
* [input:Max_Primary_Key] (Integer) - Maximum primary key of the mirrored saves to request. This maximum bound is inclusive.
* [input:Obtained_Amount] (Integer) - Number of mirrored saves to request.
* [input:Mirrored_Save_Request_Event_Name] (String) - Name of the request event. This is passed to the event, so that different requests can be distinguished.

# Usage
Version 7.3 introduced mirrored saves,
which is a save file that can be asynchronously accessed by other players.

Mirrored saves have an integer primary key,
and this node can request random mirrored saves
such that the primary keys of the obtained saves are all within the requested range.
This could be used for asynchronous matchmaking,
where primary keys represent rating
and the range represent the acceptable range of rating for this player to get matched to.

The result of the request is available from [node:when_mirrored_save_is_retrieved],
which should be mounted to the same entity (???).

# Example
In this example, we request 3 mirrored saves
such that the primary keys of the saves are within 200 of the player's rating.
Use [node:when_mirrored_save_is_retrieved] to retrieve the result of this request.
[image:request_random_mirrored_save_in_corresponding_primary_key_range_example]

# Notes
* If [input:Min_Primary_Key] is greater than [input:Max_Primary_Key],
  it triggers [node:when_mirrored_save_is_retrieved] with `Request Failure`.
* The range defined by [input:Min_Primary_Key] and [input:Max_Primary_Key]
  is inclusive of the ends.
  The retrieved mirrored save may have primary key
  equal to [input:Min_Primary_Key] or [input:Max_Primary_Key].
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
* [node:request_random_mirrored_save]
* [node:request_specified_player_mirrored_save]
* [node:when_mirrored_save_is_retrieved]

# Authors
* kokokokomi222