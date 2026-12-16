# Summary

[early_info]

Triggers after asynchronous notification send request.

# Output Values
* [output:Send_Notification_Request_Event_Name] (String) - Name of the notification request event.
* [output:Notification_Send_Result] (Enumeration) - One of `Sent successfully`, `Too many requests`, `Notification dropped due to full recipient queue`, `Result retrieval timed out`, `Failed to send`.

# Usage
Version 7.3 introduced the ability to asynchronously send data to other players.
Data can be sent from one player to another,
even though the receiver is not currently online.

This node triggers after running [node:request_send_player_notification],
giving the result of the notification send request.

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
* Name of this node is inconsistent with other request event nodes.
  "When Player Notification is Sent" may be a better name.
* [output:Notification_Send_Result] returns `Too many requests`
  when roughly more than 10 notifications are made within 10 seconds.
  More testing is needed to precisely determine the rate throttling behavior.
* [output:Notification_Send_Result] returns
  `Notification dropped due to full recipient queue`
  when the receiving player already has 50 notifications.
  This limit is shared between different notification configurations and request event names.
  Testing is needed to check whether this limit is also shared between different senders, but it probably is shared. <br>
  Notification queue length limit can be modified in
  Player Notification Data Management.
  Maximum length must be between 1 and 50.
  [image:player_notification_queue_length_limit_config]

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:request_send_player_notification]

# Authors
* kokokokomi222