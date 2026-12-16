# Summary

[beyond_mode_only]

Triggered when an entity leaves combat.

# Output Values
* [output:Event_Source_Entity] (Entity) - Entity that left combat.
* [output:Event_Source_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

An entity is considered to have entered battle

* for character entity, if it is in an entity's aggro list
* for object/creation entity, if its aggro list is not empty

Use this node to listen to the event when the entity leaves combat.

# Example
In this example, we have a node graph mounted on a character.
We start playing music when the character enters combat,
and stop playing music when the character leaves combat.
[image:when_self_enters_combat_example]

# Notes
* If the stage is in default aggro mode, this node does not trigger.
* [output:Event_Source_Entity] and [output:Event_Source_GUID] may not be the same as the self entity,
  if it was forwarded by [node:forwarding_event].
* [node:when_aggro_target_changes] appears to always trigger after this node.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:when_aggro_target_changes]
* [node:when_self_enters_combat]

# Authors
* kokokokomi222
