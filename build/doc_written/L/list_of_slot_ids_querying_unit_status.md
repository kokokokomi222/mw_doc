# Summary
Gets the list of slot IDs of a unit status.

# Input Parameters
* [input:Query_Target_Entity] (Entity) - Entity that has the unit status.
* [input:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status. e.g. `1077936129`

# Output Values
* [output:Slot_ID_List] (Integer List) - List of slot IDs of the unit status. e.g. `[1, 2, 3]`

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

Use this node to get all slot IDs of a unit status.

# Example
In this example, we print the applier and the stack count
for each of the slot on the entity.
[image:query_unit_status_statcks_by_slot_id_example]

# Notes
* This node was renamed from "List of Slot IDs Querying Unit Status",
  making the name of this node more consistent with others.
* If [input:Query_Target_Entity] does not exist,
  this node raises "Entity does not exist" error,
  and returns the empty list.
* If [input:Query_Target_Entity] is a stage or player entity,
  this node raises "Entity component does not exist" error,
  and returns the empty list.
* If there is no unit status with [input:Unit_Status_Config_ID]
  on [input:Query_Target_Entity], this node returns the empty list.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:add_unit_status]
* [node:remove_unit_status]
* [node:query_if_entity_has_unit_status]
* [node:query_unit_status_applier_by_slot_id]
* [node:query_unit_status_stacks_by_slot_id]

# Authors
* kokokokomi222
