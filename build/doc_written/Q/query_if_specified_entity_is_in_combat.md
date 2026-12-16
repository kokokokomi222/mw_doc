# Summary

[beyond_mode_only]

Checks whether an entity entered battle.

# Input Parameters
* [input:Query_Target] (Entity) - Entity to query.

# Output Values
* [output:In_Combat] (Boolean) - `Yes` if the entity entered battle, `No` otherwise.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

An entity is considered to have entered battle

* for character entity, if it is in an entity's aggro list
* for object/creation entity, if its aggro list is not empty

Use this node to check whether an entity entered battle.

# Example
In this example, we put a unit status for recovering HP if the character is out of battle.

# Notes
* If the stage is in default aggro mode, this node returns `No`.
* If [input:Query_Target] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error,
  which can be misleading, and returns `No`.

# Performance
This node took ~1 unit to run on average.

# See Also
* **TO BE ADDED**

# Authors
* kokokokomi222
