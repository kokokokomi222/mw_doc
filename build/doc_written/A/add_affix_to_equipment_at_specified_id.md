# Summary
Adds an affix to equipment at a specified index.

# Input Parameters
* [input:Equipment_ID] (Integer) - ID of the equipment. e.g. `3`
* [input:Affix_Config_ID] (Config ID) - Configuration ID of the affix to set, as seen in Manage Equipment Data. e.g. `1132462081`
* [input:Insert_ID] (Integer) - Index of the affix to insert at. This is 0-indexed.
* [input:Overwrite_Affix_Value] (Boolean) - `Yes` if the affix value should be set by this node.
* [input:Affix_Value] (Floating Point Numbers) - Value to set for the affix.

# Usage
Equipments can have affixes,
which can provide the character with attribute bonus, unit status, or custom effect using a node graph.
Equipment affixes can be configured at Manage Equipment Data and be seen in-game.
[image:affix_demo]

Use this node to add an affix to equipment at a specified index.
The index is 0-indexed, so [input:Insert_ID] should be 0 to add the new affix at the front of the affix list.
Use [node:add_affix_to_equipment] instead to add the new affix at the end of the affix list.

# Example
In this example, we are making an affix reroll system.
When the player selects the tab,
the equipment that is equipped at the top left slot of the player's character
will reroll one of the affix into a new random affix.

First, we get the equipment from the slot and get the equipment's affix list.
We get a random index of the list and store it to a local variable,
which will be the index of the affix that we will reroll.

Next, we remove the affix at the index that was randomly selected.

Finally, we pick a random affix configuration from a list
and add that new affix to the index we removed the old affix from.
[image:add_affix_to_equipment_at_specified_id_example]

# Notes
* If [input:Equipment_Index] is not an ID of equipment instance,
  this node is no-op.
* If [input:Affix_Config_ID] is not a configuration ID of an affix,
  this node is no-op.
* If [input:Insert_ID] is negative,
  this node is no-op.
* If [input:Insert_ID] is greater than the number of affixes on the equipment,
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
This node took ~25 units to run on average.

# See Also
* [node:add_affix_to_equipment]
* [node:set_equipment_affix_value]
* [node:remove_equipment_affix]
* [node:get_equipment_affix_list]

# Authors
* kokokokomi222
