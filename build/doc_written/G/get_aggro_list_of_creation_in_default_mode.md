# Summary
Gets the aggro list of a creation.

# Input Parameters
* [input:Creation_Entity] (Entity) - Creation entity.

# Output Values
* [output:Aggro_List] (Entity List) - Aggro list of the creation entity.

# Usage
This node only works in default aggro mode,
which can be configured from stage setting.
[image:default_aggro_config]

In default aggro mode, each creation keeps an aggro list,
a list of creations and characters
that the creation feels threatened by from a hostile faction.
Use this node to get this aggro list.

# Example
**TO BE ADDED**

# Notes
* If the stage is in custom aggro mode,
  this node returns the empty list.
* If [input:Creation_Entity] is not a creation entity,
  this node raises "Entity does not exist" error and returns the empty list.
* The order of [input:Creation_Entity] appears to be
  the order that the entity was added to the aggro list,
  but more testing is needed.

# Performance
This node took ~4 units to run on average with 5 entities in the aggro list.

# See Also
* [node:get_creations_current_target]

# Authors
* kokokokomi222
