# Summary

[beyond_mode_only]

Taunts an aggro owner.

# Input Parameters
* [input:Taunter_Entity] (Entity) - Entity that taunts the aggro owner.
* [input:Target_Entity] (Entity) - Aggro owner entity that is getting taunted.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to taunt an aggro owner.
Taunting an aggro owner sets the aggro value high enough that
the taunted entity's aggro target will change to the taunting entity.

# Example
In this example, we have a skill that signals the server node graph with the character entity.
We iterate over all creatures that are within 10 meters of the character.
The character taunts all those creatures in the range, becoming the creatures' aggro target.
[image:taunt_target_example]

# Notes
* If the stage is in default aggro mode,
  this node raises "Entity component does not exist" error.
* If [input:Taunter_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Target_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Target_Entity] is not an aggro owner
  (such as object entity with aggro record disabled or character entity),
  this node raises "Entity component does not exist" error.
* If [input:Taunter_Entity] is already the aggro target of [input:Target_Entity],
  this node is no-op.
* If [input:Target_Entity] is not in battle,
  [input:Taunter_Entity] gets 1 aggro value in [input:Target_Entity]'s aggro list,
  and [input:Target_Entity] will enter the battle.
* If [input:Target_Entity] is in battle,
  [input:Taunter_Entity]'s aggro value in [input:Target_Entity]'s aggro list
  is set to `(current aggro target's aggro value) * (aggro transfer multiplier)`,
  rounded up to the nearest integer. <br>
  Because floating point arithmetic is not precise,
  the resulting number may be higher than expected.
  For example, if the current aggro target has aggro value of `300`,
  the new taunter will get the aggro value of `360` with aggro transfer multiplier of `1.2`.
  But if the current aggro target has aggro value of `200`,
  the new taunter will get the aggro value of `241`, not `240`.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:set_the_aggro_value_of_specified_entity]
* [node:when_aggro_target_changes]
* [node:get_the_aggro_target_of_the_specified_entity]

# Authors
* kokokokomi222