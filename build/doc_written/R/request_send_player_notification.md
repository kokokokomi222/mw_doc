# Summary

[early_info]

Requests to send asynchronous notification to a player.

# Input Parameters
* [input:Target_Player_Credential] (Player Credential) - Credential of a player to send the notification to.
* [input:Sender_Player_Entity] (Entity) - Player entity that is sending the notification.
* [input:Notification_Content] (Structure) - Data to send with the notification. This structure should be the one configured in Player Notification Data Management.
* [input:Send_Notification_Request_Event_Name] (String) - Name of the notification request event.
* [input:Player_Notification_Configuration_ID] (Configuration ID) - Configuration ID of the player notification, as defined in Player Notification Data Management. e.g. `1073741825`

# Usage
Version 7.3 introduced the ability to asynchronously send data to other players.
Data can be sent from one player to another,
even though the receiver is not currently online.

This node lets you send an asynchronous player notification.
The receiver's player credential is needed,
which is a secret value associated with the player's account
that can be obtained from [node:get_target_player_credential].

This node may fail to send the notification for various reasons.
The result of the send attempt can be queried from [node:notification_send_result],
mounted on the same entity.

Sent notifications can be read with [node:request_player_notifications].

# Example
In this example, we send a notification to a player's friend
(credential stored in a custom variable of the player)
from the player that selected the tab.
The data in the notification are
the difficulty of the level `"easy"` and the score `1230`.

When the notifications are sent, we check that it is the correct request
(checking the request event name) and check that the request was successful.
If all checks are good, we print `"Notification sent!"`

[image:request_send_player_notification_example]
Also see the example in [node:request_player_notifications]
to learn how these notifications can be read.

# Notes
* If [input:Target_Player_Credential] is not given or is an invalid credential,
  this node is no-op.
  In particular, [node:request_player_notifications] does not trigger.
* If [input:Sender_Player_Entity] is not a player entity,
  this node raises "Entity does not exist" error.
  [node:request_player_notifications] does not trigger.
* The sender and receiver of the notification can be the same player.
* The sender and receiver can both have asynchronous interaction features disabled.
  The notification will be sent successfully, but the receiver will not receive it.
* If [input:Notification_Content] is not the structure
  configured for [input:Player_Notification_Configuration_ID],
  the stage fails verification, and the stage cannot run.
* [input:Player_Notification_Configuration_ID] can be selected
  by clicking on the magnifier icon on the right.
* If [input:Player_Notification_Configuration_ID] is
  not a configuration ID for a player notification,
  this node is no-op.
  In particular, [node:request_player_notifications] does not trigger.
* There is a rate limit of roughly 10 notifications per 10 seconds.
  [node:notification_send_result] will return `Too many requests`
  and fail to send the notification if the limit is hit.
  More testing is needed to precisely determine the rate throttling behavior.

# Performance
This node took ~9 units to run on average when the node successfully sends a notification.
This node took ~5 units to run on average when the node fails to send a notification.

# See Also
* [node:notification_send_result]
* [node:request_player_notifications]
* [node:get_target_player_credential]

# Authors
* kokokokomi222