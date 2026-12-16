# Summary
Gets attributes of a creation.

# Input Parameters
* [input:Creation_Entity] (Entity) - Creation entity.

# Output Values
* [output:Level] (Integer) - Level of the creation.
* [output:Current_HP] (Floating Point Numbers) - Current HP of the creation.
* [output:Max_HP] (Floating Point Numbers) - Maximum HP of the creation.
* [output:Current_ATK] (Floating Point Numbers) - Current ATK of the creation.
* [output:Base_ATK] (Floating Point Numbers) - Base ATK of the creation.
* [output:Interrupt_Value_Threshold] (Floating Point Numbers) - Interrupt value threshold of the creation.
* [output:Current_Interrupt_Value] (Floating Point Numbers) - Current interrupt value of the creation.
* [output:Current_Interrupt_Status] (Enumeration) - One of `Interrupt Resistance Status`, `Interrupt Vulnerable State`, `Protected Status`.
* [output:Creation_Weight] (Floating Point Numbers) - Weight of the creation.

# Usage
Use this node to get attributes of a creation,
such as level, HP, ATK, and interruption values.
Most of these values can be configured at
Basic Battle Attributes component of the creation.
[image:creation_attribute_config]
See [node:when_entering_an_interruptible_state] for more details about interruption.

For character entity, use [node:get_character_attribute] instead.
For object entity, use [node:get_object_attribute] instead.

# Example
In this example, we check whether the creation has less than 50% of max HP
when a creation is attacked.
If the creation is below 50% max HP, then we apply a unit status to the creature.
[image:get_creation_attribute_example]

# Notes
* [output:Creation_Weight] was not present initially and was added later.
* If [input:Creation_Entity] is not a creation entity,
  this node raises "Entity does not exist" error
  and returns `0` for all numeric output
  and `Empty enumeration` for [output:Current_Interrupt_Status].
* [output:Level] ranges from `1` to `200`, inclusive of both ends.
* [output:Max_HP] takes the effects from unit statuses into account,
  such as `Max HP Adjustment Rate` or `Max HP Correction Value`.
* [output:Current_ATK] takes the effects from unit statuses into account,
  such as `ATK Adjustment Rate` or `ATK Correction Value`.

# Performance
This node took ~18 units to run on average.

# See Also
* [node:get_character_attribute]
* [node:get_object_attribute]
* [node:when_entering_an_interruptible_state]

# Authors
* kokokokomi222
