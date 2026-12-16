# Summary
Checks whether an entity has a unit status.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to check.
* [input:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status. e.g. `1077936129`

# Output Values
* [output:Has] (Boolean) - `Yes` if the unit status with the given configuration ID exists on the target entity.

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

Use this node to check whether an entity has a unit status.

# Example
In this example, we print `"I have a unit status"`
if this entity has the specified unit status.
Otherwise, we print `"I don't have a unit status"`.
[image:query_if_entity_has_unit_status_example]

# Notes
* If [input:Query_Target_Entity] does not exist,
  this node raises "Entity does not exist" error,
  and returns `No`.
* If [input:Query_Target_Entity] is a stage or player entity,
  this node raises "Entity component does not exist" error,
  and returns `No`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:add_unit_status]
* [node:remove_unit_status]
* [node:list_of_slot_ids_querying_unit_status]
* [node:query_unit_status_applier_by_slot_id]
* [node:query_unit_status_stacks_by_slot_id]

# Authors
* kokokokomi222
