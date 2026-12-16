# Summary
Triggered when a creation enters combat.

# Output Values
* [output:Event_Source_Entity] (Entity) - Creation entity that entered combat.
* [output:Event_Source_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.

# Usage
This node only works in default aggro mode,
which can be configured from stage setting.
[image:default_aggro_config]

A creation is considered to have entered battle if its aggro list is not empty.
Use this node to listen to the event when the creation enters combat.

# Example
In this example, we have a node graph mounted on a creation.
When this creation enters combat, we enable a nameplate on the creation.
When this creation leaves combat, we disable the nameplate on the creation.
[image:when_creation_enters_combat_example]

# Notes
* If the stage is in custom aggro mode, this node does not trigger.
* [output:Event_Source_Entity] and [output:Event_Source_GUID] may not be the same as the self entity,
  if it was forwarded by [node:forwarding_event].

# Performance
This node took ~5 units to run on average.

# See Also
* [node:when_creation_leaves_combat]
* [node:when_self_enters_combat]

# Authors
* kokokokomi222
