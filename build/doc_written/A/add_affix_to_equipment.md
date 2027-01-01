# Summary
Adds an affix to equipment.

# Input Parameters
* [input:Equipment_ID] (Integer) - ID of the equipment. e.g. `3`
* [input:Affix_Config_ID] (Config ID) - Configuration ID of the affix to set, as seen in Manage Equipment Data. e.g. `1132462081`
* [input:Overwrite_Affix_Value] (Boolean) - `Yes` if the affix value should be set by this node.
* [input:Affix_Value] (Floating Point Numbers) - Value of the affix to set.

# Usage
Equipments can have affixes,
which can provide the character with attribute bonus, unit status, or custom effect using a node graph.
Equipment affixes can be configured at Manage Equipment Data and be seen in-game.
[image:affix_demo]

Use this node to add an affix to equipment.
The new affix is added at the end of the affix list.
Use [node:add_affix_to_equipment_at_specified_id] instead
to insert the new affix at a specific index.

# Example
In this example, we have an item node graph mounted on equipment.
We set an affix to the equipment when the equipment is initialized.
The value of the affix is overridden
such that the value is one of 2.7%, 3.1%, 3.5%, or 3.9%,
randomly selected with uniform distribution.
[image:add_affix_to_equipment_example]

# Notes
* If [input:Equipment_Index] is not an ID of equipment instance,
  this node is no-op.
* If [input:Affix_Config_ID] is not a configuration ID of an affix,
  this node is no-op.
* If the equipment already has 8 affixes, this node is no-op.
* If [input:Overwrite_Affix_Value] is `Yes`
  and [input:Affix_Value] is out of range of
  the configured range for the affix in Manage Equipment data,
  this node overrides the affix value to the out-of-range value.
  In particular, negative values also overrides successfully.
* For basic attribute percentage values,
  [input:Affix_Value] is not in the unit of percentage.
  For example, setting [input:Affix_Value] to `10` for "ATK Adjustment Rate"
  yields 1000% ATK, increasing the attack by 10 times the base ATK.

# Performance
This node took ~22 units to run on average.

# See Also
* [node:add_affix_to_equipment_at_specified_id]
* [node:set_equipment_affix_value]
* [node:remove_equipment_affix]
* [node:get_equipment_affix_list]

# Authors
* kokokokomi222
