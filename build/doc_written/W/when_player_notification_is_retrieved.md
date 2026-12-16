# Summary

[early_info]

Triggers after asynchronous notification retrieval request, returning player notifications if the request is successful.

# Output Values
* [output:Request_Notification_Event_Name] (String) - Name of the notification event. 
* [output:Notification_Retrieval_Result] (Enumeration) - One of `Too many requests`, `Notification Request Timed Out`, `Success`, and `Request Failure`.
* [output:Player_Notification_Configuration_ID] (Configuration ID) - Configuration ID of the player notification used, as defined in Player Notification Data Management. e.g. `1073741825`
* [output:Recipient_Player_Entity] (Entity) - Player entity that is receiving the notification.
* [output:Notification_Content_List] (List) - List of notification structures. This must be set to the correct type in order for this node to function.

# Usage
Version 7.3 introduced the ability to asynchronously send data to other players.
Data can be sent from one player to another,
even though the receiver is not currently online.

This node triggers after running [node:request_player_notifications],
giving the result of the notification retrieval request.

It is **very important** to set the type of [output:Notification_Content_List].
This node will either not trigger or fail stage verification
if the type is not set properly,
and the editor's error message will not be helpful for resolving this issue.
It must be a list of structure, where the structure is
the structure configured for [output:Player_Notification_Configuration_ID]
in Player Notification Data Management.

# Example
This example continues from the example in [node:request_send_player_notification].
We will now receive the notification sent from that example.

When the tab is selected, we request to retrieve the notifications
received by the player that selected the tab.

When the notifications are retrieved, we check that it is the correct request
(checking the request event name) and check that the request was successful.
If all checks are good, we iterate over the list of notification data
and print the scores.
[image:request_player_notification_example]

# Notes
* [output:Notification_Retrieval_Result] returns `Too many requests`
  when roughly more than 10 requests are made per 10 second.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:request_player_notifications]

# Authors
* kokokokomi222