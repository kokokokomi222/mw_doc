# Summary

[early_info]

Triggers after request is made for mirrored saves, returning mirrored saves if the request is successful.

# Output Values
* [output:Mirrored_Save_Request_Event_Name] (String) - Name of the request event.
* [output:Mirrored_Save_Request_Result] (Enumeration) - One of `Too many requests`, `Mirrored Save Request Timed Out`, `Success`, and `Request Failure`.
* [output:Mirrored_Save_Dictionary] (Dictionary) - Dictionary of the mirrored saves. Keys are player credentials and values are mirrored save structure. This must be set to the correct type in order for this node to function.

# Usage
Version 7.3 introduced mirrored saves,
which is a save file that can be asynchronously accessed by other players.

Mirrored saves can be requested with

* [node:request_random_mirrored_save]
* [node:request_random_mirrored_save_in_corresponding_primary_key_range]
* [node:request_specified_player_mirrored_save]

and the result of the request is accessed using this node.

It is **very important** to set the type of [output:Mirrored_Save_Dictionary].
This node will either not trigger or fail stage verification
if the type is not set properly,
and the editor's error message will not be helpful for resolving this issue.
The key must be Player Credential,
and the value should be the mirrored save structure you want to get.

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
* [output:Mirrored_Save_Request_Result] returns `Too many requests`
  when roughly more than 1 request are made per 5 seconds.
  This rate limit is shared between mirrored save retrieval nodes.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~55 units to run on average.

# See Also
* [node:request_random_mirrored_save]
* [node:request_random_mirrored_save_in_corresponding_primary_key_range]
* [node:request_specified_player_mirrored_save]

# Authors
* kokokokomi222