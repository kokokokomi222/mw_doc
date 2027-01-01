# Summary
Set the value of an equipment affix.

# Input Parameters
* [input:Equipment_Index] (Integer) - ID of the equipment to set the affix for. e.g. `3`
* [input:Affix_ID] (Integer) - ID of the affix of the equipment to set the value for. This is **NOT** the index of the affix in the affix list. e.g. `9`
* [input:Affix_Value] (Floating Point Numbers) - Value to set for the affix.

# Usage
Equipments can have affixes,
which can provide the character with attribute bonus, unit status, or custom effect using a node graph.
Equipment affixes can be configured at Manage Equipment Data and be seen in-game.
[image:affix_demo]

Use this node to set the value of an affix.
[node:when_equipment_affix_value_changes] triggers after using this node.

# Example
In this example, we want to add 5% more crit rate to the equipped equipment.

First, we get the equipment from the slot and iterate over the equipment's affix list.
If an affix matches the configuration ID of the crit rate affix,
we store the affix ID in a local variable and break the loop.

After the loop completes, we get the affix value of the affix we found,
add 5%, and then set the new value of the affix.
[image:set_equipment_affix_value_example]

# Notes
* If [input:Equipment_Index] is not an ID of equipment instance,
  this node is no-op.
* If [input:Affix_ID] is not an ID of an affix of this equipment,
  this node is no-op.
* If [input:Affix_Value] is out of range of
  the configured range for the affix in Manage Equipment data,
  this node sets the affix value to the out-of-range value.
  In particular, negative values also set successfully.
* For basic attribute percentage values,
  [input:Affix_Value] is not in the unit of percentage.
  For example, setting [input:Affix_Value] to `10` for "ATK Adjustment Rate"
  yields 1000% ATK, increasing the attack by 10 times the base ATK.

# Performance
This node took ~22 units to run on average.

# See Also
* [node:when_equipment_affix_value_changes]
* [node:add_affix_to_equipment_at_specified_id]
* [node:add_affix_to_equipment]
* [node:remove_equipment_affix]
* [node:get_equipment_affix_value]

# Authors
* kokokokomi222
