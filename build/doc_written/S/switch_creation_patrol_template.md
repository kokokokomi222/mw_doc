# Summary
Sets the patrol template of a creation.

# Input Parameters
* [input:Creation_Entity] (Entity) - Creation entity.
* [input:Patrol_Template_ID] (Integer) - ID of a patrol template of the creation to switch to.

# Usage
A creation's behavior can be configured for when the creation is not in battle.
The creation can stand in the place, wander around in a small sphere, or patrol a specified path.
This patrolling behavior can be configured in the creation's Standard Settings component
[image:creation_not_in_battle_behavior_config]

Use this node to switch the patrol template of a creation.

# Example
In this example, we have two paths set up, one going forward and one going backward.
The creation also has two one-way patrol templates configured, one for each of the paths.
On signal, we switch to patrol template with ID 1 if the signal returns `Yes` for forward,
to patrol template with ID 2 otherwise.
[image:switch_creation_patrol_template_example]

# Notes
* If [input:Creation_Entity] is not a creation entity,
  this node raises "Entity does not exist" error.
* If [input:Patrol_Template_ID] is not an ID of a patrol template of the creation,
  this node is no-op.
  In particular, this node cannot be used to halt patrol of a creation.
* If [input:Patrol_Template_ID] is the ID of the current patrol template of the creation,
  the creature will attempt to start this patrol template from scratch.
  If the patrol template's "Patrol Start Position" is configured as "Starting Point",
  it will head toward the first waypoint and then start the patrol path again.
  If it is "Nearest Point" instead,
  it will head toward the nearest waypoint and then resume the patrol path from there.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:get_current_creations_patrol_template]
* [node:when_creation_reaches_patrol_waypoint]

# Authors
* kokokokomi222
