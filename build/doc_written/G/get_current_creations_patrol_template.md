# Summary
Gets the patrol template, patrol path, and the next waypoint of a creation.

# Input Parameters
* [input:Creation_Entity] (Entity) - Creation entity.

# Output Values
* [output:Patrol_Template_ID] (Integer) - ID of the current patrol template of the creation. e.g. `1`
* [output:Path_Index] (Integer) - ID of the path used by the current patrol template of the creation, as defined in Path Management. e.g. `1073741825`
* [output:Target_Waypoint_Index] (Integer) - Index of the waypoint the creation is moving toward. This is 1-indexed, i.e. the first waypoint is indexed as 1.

# Usage
A creation's behavior can be configured for when the creation is not in battle.
The creation can stand in the place, wander around in a small sphere, or patrol a specified path.
This patrolling behavior can be configured in the creation's Standard Settings component
[image:creation_not_in_battle_behavior_config]

This node lets you query the information about the creation's patrol.

# Example
In this example, we have a node graph mounted on a patrolling creation.
We print the distance to the next waypoint from the creation,
when the tab is selected on the creation,
[image:get_current_creations_patrol_template_example]

# Notes
* If [input:Creation_Entity] is not a character, creation, or object entity,
  this node raises "Entity does not exist" error, which can be misleading,
  and returns `0`, `0`, `0`.
* If [input:Creation_Entity] is a character or object entity,
  this node raises "Entity component does not exist" error,
  and returns `0`, `0`, `0`.
  Note that this error is not consistent with [node:switch_creation_patrol_template].
* If [input:Creation_Entity]'s "Not In Battle Behavior" is not set as "Patrolling",
  this node raises "Entity component does not exist" error,
  and returns `0`, `0`, `0`.
* If [input:Creation_Entity] is not currently in patrol,
  this node returns `0`, `0`, `0`.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:switch_creation_patrol_template]
* [node:when_creation_reaches_patrol_waypoint]

# Authors
* kokokokomi222