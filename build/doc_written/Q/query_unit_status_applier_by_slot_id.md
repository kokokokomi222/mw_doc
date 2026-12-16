# Summary
Gets the applier of the unit status.

# Input Parameters
* [input:Query_Target_Entity] (Entity) - Entity that has the unit status.
* [input:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status. e.g. `1077936129`
* [input:Slot_ID] (Integer) - Slot ID to get the applier for.

# Output Values
* [output:Applier_Entity] (Entity) - Entity that applied the unit status for the slot.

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

Use this node to get the applier of the unit status of a slot.

# Example
In this example, we print the applier and the stack count
for each of the slot on the entity.
[image:query_unit_status_statcks_by_slot_id_example]

# Notes
* If [input:Query_Target_Entity] does not exist,
  this node raises "Entity does not exist" error,
  and returns the empty list.
* If [input:Query_Target_Entity] is a stage or player entity,
  this node raises "Entity component does not exist" error,
  and returns the empty list.
* If there is no unit status with [input:Unit_Status_Config_ID]
  on [input:Query_Target_Entity], this node returns the default entity `0`.
* If [input:Slot_ID] is not a slot ID for an existing slot of the unit status on the entity,
  this node returns the default entity `0`.
* If "Different Applier Sources Can Stack" configuration is enabled for the unit status,
  then the applier returned by this node depends on whether
  "Record Latest Applier" is enabled.
  If it is enabled, this node returns the last entity that applied the unit status.
  If it is disabled, this node returns the first entity that applied the unit status.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:add_unit_status]
* [node:remove_unit_status]
* [node:list_of_slot_ids_querying_unit_status]
* [node:query_if_entity_has_unit_status]
* [node:query_unit_status_stacks_by_slot_id]

# Authors
* kokokokomi222
