# Summary
Adds a unit status.

# Input Parameters
* [input:Applier_Entity] (Entity) - Entity that is applying the unit status.
* [input:Application_Target_Entity] (Entity) - Entity that is getting the unit status.
* [input:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status. e.g. `1077936129`
* [input:Applied_Stacks] (Integer) - Number of unit status stack to apply.
* [input:Unit_Status_Parameter_Dictionary] (Dictionary) - Dictionary of dynamic parameters. Key is string as configured for dynamic effects. Value is floating point numbers to set for the dynamic effect. See the second example for detail.

# Output Values
* [output:Application_Result] (Enumeration) - One of `Success: New status applied`, `Success: Slot stacking`, `Failed: Unable to add additional stack`, `Failed: Maximum coexistence limit reached`, `Failed: Operation paused for another process`, `Failed: Unexpected error`. See notes for detail.
* [output:Slot_ID] (Integer) - Slot ID of the applied unit status, when the unit status was successfully added. `0` otherwise. e.g. `1`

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

Use this node to add a unit status to an entity.

# Example
In this first example, we have a unit status configured
to add 10% ATK and 10% HP for each stack.
This unit status can have at most 10 stacks.
[image:add_unit_status_example_config]
When the tab is selected on the entity mounting this node graph,
the character selecting the tab add 5 stacks of the unit status to the entity.
[image:add_unit_status_example]

<hr>

In this second example, we have a unit status configured
to add dynamic amount of ATK and HP.
This unit status can have at most 1 stack.
[image:add_unit_status_example2_config]
When the tab is selected on the entity mounting this node graph,
the character selecting the tab add the unit status to the entity
so that it gains 33% ATK and 25% HP.
[image:add_unit_status_example2]

# Notes
* Despite that the official documentation saying that
  the applier entity defaults to the self entity of this node graph
  if [input:Applier_Entity] is the default entity `0`,
  it appears to set the applier entity to the default entity `0` instead.
* [input:Applier_Entity] can be any entity.
* If [input:Application_Target_Entity] does not exist,
  this node raises "Entity does not exist" error,
  and returns `Empty enumeration` and `0`.
* If [input:Application_Target_Entity] is a stage or player entity,
  this node raises "Entity component does not exist" error,
  and returns `Empty enumeration` and `0`.
* If [input:Unit_Status_Config_ID] is not a configuration ID of a unit status,
  this node is no-op.
* If [input:Unit_Status_Config_ID] has an effect
  that cannot be applied to the entity type of [input:Application_Target_Entity],
  this node is no-op.
  In particular, other effects that could be applied to this entity do not apply.
* If [input:Applied_Stacks] is not positive,
  this node raises "Unit status stack count is 0" error,
  and returns `Empty enumeration` and `0`.
* If [input:Applied_Stacks] exceeds the unit status stack limit,
  the maximum number of stack as configured is applied.
* If there is a dynamic unit status effect 
  and the override tag is missing from [input:Unit_Status_Parameter_Dictionary],
  the value configured in the unit status effect applies.
* [input:Unit_Status_Parameter_Dictionary] can be used to dynamically apply shield.
  The keys (named "Override Tags") can be configured from Shield Management.
* The value specified in [input:Unit_Status_Parameter_Dictionary] is applied
  to the entire unit status slot, not just to a particular stack.
  In the below example, if the effect can have two stacks,
  the applied dynamic effect value is `0.7*2 = 1.4`, not `0.3+0.7 = 1.0`.
  [image:add_unit_status_parameter_clarification]
  However, the parameter values are not shared between different slots.
  In the next example, we do have that
  the applied dynamic effect value is `0.3+0.7 = 1.0`, not `0.7*2 = 1.4`,
  assuming "Different Applier Sources Can Stack" configuration is disabled.
  [image:add_unit_status_parameter_clarification2]
* [output:Application_Result] outputs as described below:
  <table><tbody>
  <tr>
    <th>Application Result</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>Success: New status applied</td>
    <td>This result occurs when a new slot is created for an applier.</td>
  </tr>
  <tr>
    <td>Success: Slot stacking</td>
    <td>
    This result occurs when a slot already exists for the applier.
    If "Different Applier Sources Can Stack" configuration is enabled for the unit status,
    different appliers will share one slot and also yield this result.
    </td>
  </tr>
  <tr>
    <td>Failed: Unable to add additional stack</td>
    <td>
    This result occurs when a slot reaches the "Maximum Stack Layers".
    "Overlapping Data Update" configuration must be disabled for this result.
    </td>
  </tr>
  <tr>
    <td>Failed: Maximum coexistence limit reached</td>
    <td>
    This result occurs when the number of slot reaches "Coexistence Limit".
    "Different Applier Sources Can Stack" configuration must be disabled for this result.
    </td>
  </tr>
  <tr>
    <td>Failed: Operation paused for another process</td>
    <td>
    This result occurs when the target entity has
    a unit status that is in the yield status list.
    </td>
  </tr>
  <tr>
    <td>Failed: Unexpected error</td>
    <td>This output could not be produced in testing.</td>
  </tr>
  </tbody></table>

# Performance
This node took ~30 units to run on average.

# See Also
* [node:remove_unit_status]
* [node:when_unit_status_changes]
* [node:query_if_entity_has_unit_status]

# Authors
* kokokokomi222
