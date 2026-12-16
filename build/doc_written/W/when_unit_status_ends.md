# Summary
Triggers when a slot of a unit status ends.

# Output Values
* [output:Event_Source_Entity] (Entity) - Entity that had the ended unit status.
* [output:Event_Source_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.
* [output:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status. e.g. `1077936129`
* [output:Applier_Entity] (Entity) - Entity that applied the status. `0` if not applicable.
* [output:Infinite_Duration] (Boolean) - `Yes` if the duration of the unit status is infinite.
* [output:Remaining_Status_Duration] (Floating Point Numbers) - Amount of time left on the unit status. Unit is seconds.
* [output:Remaining_Status_Stacks] (Integer) - Number of stacks in effect after the status ended.
* [output:Remover_Entity] (Entity) - Entity that removed the status. `0` if not applicable.
* [output:Removal_Reason] (Enumeration) - One of `Replaced by other unit status`, `Duration Exceeded`, `Dispelled`, `Status Expired`, `Class Changed`, `Affix Expired`, or `Shield Depleted to Zero`. See notes section for more detail.
* [output:Slot_ID] (Integer) - Slot ID of the unit status that ended.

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

Use this node to listen to the event where unit status ends.

Note that this node must be mounted on a **status node graph**.
The node does not trigger on the entity node graph of the entity with the unit status.
[image:status_node_graph_config]

# Example
**TO BE ADDED**

# Notes
* This node must be mounted on a status node graph, not an entity node graph.
* [output:Removal_Reason] outputs as described below:
  <table><tbody>
  <tr>
    <th>Removal Reason</th>
    <th>Description</th>
    <th>When Unit Status Changes triggers</th>
  </tr>
  <tr>
    <td>Replaced by other unit status</td>
    <td>    
    Occurs when a unit status was ended
    by adding another unit status
    with the original unit status in the Replacement Status List.
    </td>
    <td>No</td>
  </tr>
  <tr>
    <td>Duration Exceeded</td>
    <td>
    Occurs when a unit status ended
    because its duration finished.
    </td>
    <td>Yes</td>
  </tr>
  <tr>
    <td>Dispelled</td>
    <td>
    Occurs when a unit status was removed using [node:remove_unit_status].
    </td>
    <td>No</td>
  </tr>
  <tr>
    <td>Status Expired</td>
    <td>
    This output could not be produced in testing.
    </td>
    <td>Not known</td>
  </tr>
  <tr>
    <td>Class Changed</td>
    <td>
    Occurs when a unit status configured for a player class
    is removed because the player changed its class using [node:change_player_class]
    </td>
    <td>No</td>
  </tr>
  <tr>
    <td>Affix Expired</td>
    <td>
    Occurs for a unit status for an affix of equipment.
    When the equipment is removed, the unit status is also removed.
    </td>
    <td>No</td>
  </tr>
  <tr>
    <td>Shield Depleted to Zero</td>
    <td>
    Occurs when a unit status has Shield effect
    and the shield was damaged to 0.
    </td>
    <td>Yes</td>
  </tr>
  </tbody></table>

# Performance
This node took ~4 units to run on average.

# See Also
* [node:add_unit_status]
* [node:remove_unit_status]
* [node:when_unit_status_changes]

# Authors
* kokokokomi222
