# Summary
Removes a unit status.

# Input Parameters
* [input:Remove_Target_Entity] (Entity) - Entity that gets the unit status removed.
* [input:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status to remove. e.g. `1077936129`
* [input:Removal_Method] (Enumeration) - `All Coexisting Statuses with the Same Name` to remove all slots. `Status With Fastest Stack Loss` to remove one slot with the shortest duration left.
* [input:Remover_Entity] (Entity) - Entity that is removing the unit status. This is reported back to [node:when_unit_status_ends]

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

Use this node to remove a unit status from an entity.
This node can either remove all slots,
or just one slot with the shortest duration.
It appears that it is not possible to remove a specific slot.

# Example
In this example, when the tab is selected on the entity mounting this node graph,
the character selecting the tab removes a unit status from the entity.

If "Different Applier Sources Can Stack" was enabled,
there would be only one slot from one applier.
Thus, all stacks of this unit status would be removed as a result.

If "Different Applier Sources Can Stack" was disabled,
there may be multiple slots from different appliers.
So only one slot of this unit status would be removed.
[image:remove_unit_status_example]

# Notes
* If [input:Remove_Target_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Remove_Target_Entity] is a stage or player entity,
  this node raises "Entity component does not exist" error.
* If [input:Unit_Status_Config_ID] is not a configuration ID of a unit status,
  this node is no-op.
* If [input:Unit_Status_Config_ID] is not a configuration ID of a unit status,
  this node is no-op.
* If [input:Removal_Method] is `All Coexisting Statuses with the Same Name`,
  all slots associated with different applier are all removed.
  As a result, [input:Remove_Target_Entity] will not have any unit status
  with [input:Unit_Status_Config_ID] as configuration left.
* If [input:Removal_Method] is `Status With Fastest Stack Loss`,
  only one slot for one applier is removed.
  For this input to meaningfully work differently from `All Coexisting Statuses with the Same Name`,
  "Different Applier Sources Can Stack" configuration should be disabled for the unit status,
  so each applier can maintain its own slot.
* Despite that the official documentation saying that
  the remove entity defaults to the self entity of this node graph,
  if [input:Remover_Entity] is the default entity `0`,
  it appears to set the remover entity to the default entity `0` instead.
* If this node successfully removes all slots,
  only [node:when_unit_status_ends] is triggered with `Dispelled` as removal reason,
  not [node:when_unit_status_changes].

# Performance
This node took ~40 units to run on average.

# See Also
* [node:add_unit_status]
* [node:when_unit_status_changes]
* [node:query_if_entity_has_unit_status]

# Authors
* kokokokomi222
