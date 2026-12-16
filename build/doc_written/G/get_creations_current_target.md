# Summary
Gets the aggro target of a creation.

# Input Parameters
* [input:Creation_Entity] (Entity) - Creation entity.

# Output Values
* [output:Target_Entity] (Entity) - Aggro target of the creation entity.

# Usage
This node only works in default aggro mode,
which can be configured from stage setting.
[image:default_aggro_config]

In default aggro mode, each creation keeps an aggro list,
a list of creations and characters
that the creation feels threatened by from a hostile faction.
One of the entity with high aggro value will be targeted by the creation for attack.
Use this node to get this aggro target.

# Example
**TO BE ADDED**

# Notes
* If the stage is in custom aggro mode,
  this node returns the default entity `0`.
* If [input:Creation_Entity] is not a creation entity,
  this node raises "Entity does not exist" error and returns the default entity `0`.
* If [input:Creation_Entity] has no aggro target,
  this node returns the default entity `0`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:get_aggro_list_of_creation_in_default_mode]

# Authors
* kokokokomi222
