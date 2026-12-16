# Summary

[beyond_mode_only]

Triggers when aggro target changes.

# Output Values
* [output:Event_Source_Entity] (Entity) - Aggro owner entity that changed its aggro target.
* [output:Event_Source_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.
* [output:Pre-Change_Aggro_Target] (Entity) - Previous aggro target.
* [output:Post-Change_Aggro_Target] (Entity) - New aggro target.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to listen to the event when the aggro owner entity changes its aggro target.
Aggro target changes when the aggro value exceeds
(the current aggro target's aggro value times aggro transfer multiplier).

# Example
In this example, when aggro target changes
we rotate the aggro owner toward the new aggro target
using a basic motion device.
[image:when_aggro_target_changes_example]

# Notes
* If the stage is in default aggro mode, this node does not trigger.
* [output:Event_Source_Entity] and [output:Event_Source_GUID] may not be the same as the self entity,
  if it was forwarded by [node:forwarding_event].
* This node triggers when the aggro owner entity enters combat,
  with [output:Pre-Change_Aggro_Target] set to `0`.
* This node triggers when the aggro owner entity leaves combat,
  with [output:Post-Change_Aggro_Target] set to `0`.
* This node may trigger multiple times after [node:clear_specified_targets_aggro_list]
  (e.g. if entity A and B are in the aggro list and A was the aggro target,
  aggro target may change from A to B, then B to none).

# Performance
This node took ~2 units to run on average.

# See Also
* [node:when_self_enters_combat]
* [node:when_self_leaves_combat]

# Authors
* kokokokomi222
