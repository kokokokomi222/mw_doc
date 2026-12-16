# Summary
Triggers when a creation reaches a patrol waypoint.

# Output Values
* [output:Creation_Entity] (Entity) - Creation entity that reached a patrol waypoint.
* [output:Creation_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.
* [output:Current_Patrol_Template_ID] (Integer) - ID of the current patrol template of the creation. e.g. `1`
* [output:Current_Path_Index] (Integer) - ID of the path used by the current patrol template of the creation, as defined in Path Management. e.g. `1073741825`
* [output:Current_Reached_Waypoint_ID] (Integer) - Index of the waypoint the creation reached. This is 1-indexed, i.e. the first waypoint is indexed as 1.
* [output:Next_Waypoint_ID] (Integer) - Index of the waypoint the creation is moving toward next. This is 1-indexed, i.e. the first waypoint is indexed as 1.

# Usage
A creation's behavior can be configured for when the creation is not in battle.
The creation can stand in the place, wander around in a small sphere, or patrol a specified path.
This patrolling behavior can be configured in the creation's Standard Settings component
[image:creation_not_in_battle_behavior_config]

Use this node to listen to the event when the creation reaches a patrol waypoint.
The "Notify Node Graph on arrival" must be enabled for this node to trigger.
[image:patrol_waypoint_notify_config]
This node must be mounted on the creation.

# Example
In this example, we have a node graph mounted on a patrolling creation.
We print the distance to the next waypoint from the creation,
when the creation reaches a waypoint in its patrol.
[image:when_creation_reaches_patrol_waypoint_example]

# Notes
* [output:Event_Source_Entity] and [output:Event_Source_GUID] may not be the same as the self entity,
  if it was forwarded by [node:forwarding_event].
* This node does not trigger if "Notify Node Graph on arrival" is not enabled on the waypoint. See the usage section above.
* If the patrol template is configured as "One-Way"
  and this node triggered at the last waypoint,
  [output:Next_Waypoint_ID] returns `0`.

# Performance
This node took ~8 units to run on average.

# See Also
* [node:switch_creation_patrol_template]
* [node:get_current_creations_patrol_template]

# Authors
* kokokokomi222
