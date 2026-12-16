# Summary
Triggers when a unit status changes.

# Output Values
* [output:Event_Source_Entity] (Entity) - Entity that has the changed unit status.
* [output:Event_Source_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.
* [output:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status. e.g. `1077936129`
* [output:Applier_Entity] (Entity) - Entity that applied the status.
* [output:Infinite_Duration] (Boolean) - `Yes` if the duration of the unit status is infinite.
* [output:Remaining_Status_Duration] (Floating Point Numbers) - Amount of time left on the unit status. Unit is seconds.
* [output:Remaining_Status_Stacks] (Integer) - Number of stacks in effect after the status changed.
* [output:Original_Status_Stacks] (Integer) - Number of stacks in effect before the status changed.
* [output:Slot_ID] (Integer) - Slot ID of the unit status that changed.

# Usage
Unit status is a set of effects that can be applied to entity.
Unit status effects can adjust various combat related values for the entity,
and they can do various other functions like

* Making entity invisible
* Repeating skill on timer
* Making complex creations levitate
* Disabling character movement
* Locking HP
* Putting characters and creations in struggle state
* Adjusting jump ability
* Giving a shield
* Showing outline effect

and many more.

Use this node to listen to the event where unit status changes.
This can occur from stacks layers that got added, stacked, or ended.

Note that this node must be mounted on a **status node graph**.
The node does not trigger on the entity node graph of the entity with the unit status.
[image:status_node_graph_config]

# Example
**TO BE ADDED**

# Notes
* This node must be mounted on a status node graph, not an entity node graph.
* This node triggers when an entity is created
  with a unit status configured in its unit status component.
* This node does not trigger if a unit status is removed by
  getting replaced by another unit status.
* If [node:remove_unit_status] successfully removes all slots,
  only [node:when_unit_status_ends] is triggered with `Dispelled` as removal reason,
  and this node is not triggered.
* When a character entity gains a unit status due to changing to a player class
  that has a unit status configured in its character component, this node triggers.
  But when the equipment is removed,
  only [node:when_unit_status_ends] is triggered with `Class Changed` as removal reason,
  and this node is not triggered.
* When an entity gains a unit status due to equipping and equipment with an affix
  that has a unit status, this node triggers.
  But when the equipment is removed,
  only [node:when_unit_status_ends] is triggered with `Affix Expired` as removal reason,
  and this node is not triggered.
* This node triggers if an entity that has a unit status with Shield effect
  got the shield damaged to 0.

# Performance
This node took ~7 units to run on average.

# See Also
* [node:add_unit_status]
* [node:remove_unit_status]
* [node:when_unit_status_ends]

# Authors
* kokokokomi222
