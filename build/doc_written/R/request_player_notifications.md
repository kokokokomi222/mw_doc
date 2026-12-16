# Summary

[early_info]

Requests to receive asynchronous notifications for a player.

# Input Parameters
* [input:Target_Player_Entity] (Entity) - Player to get the notifications for.
* [input:Notification_Configuration_ID] (Configuration ID) - Configuration ID of the player notification, as defined in Player Notification Data Management. e.g. `1073741825`
* [input:Request_Notification_Event_Name] (String) - Name of the notification request event to retrieve.

# Usage
Version 7.3 introduced the ability to asynchronously send data to other players.
Data can be sent from one player to another,
even though the receiver is not currently online.

This node lets you receive asynchronous player notifications.

This node may fail to receive the notification for various reasons.
The result of the send attempt can be queried from [node:when_player_notification_is_retrieved],
mounted on the same entity.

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
* If [input:Target_Player_Entity] is not a player entity,
  this node raises "Entity does not exist" error, which can be misleading.
  [node:when_player_notification_is_retrieved] does not trigger.
* If [input:Target_Player_Entity] has asynchronous interaction features disabled,
  this node is no-op.
  In particular, [node:when_player_notification_is_retrieved] does not trigger.
* If [input:Notification_Configuration_ID]
  is not a configuration ID of a player notification,
  this node is no-op.
  In particular, [node:when_player_notification_is_retrieved] does not trigger.
* There is a rate limit of roughly 10 retrieve attempts per 10 seconds.
  [node:when_player_notification_is_retrieved] will return `Too many requests`
  and fail to retrieve notifications if the limit is hit.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~4 units to run on average.

# See Also
* [node:request_send_player_notification]
* [node:when_player_notification_is_retrieved]

# Authors
* kokokokomi222