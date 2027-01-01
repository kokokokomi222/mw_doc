# Summary
Gets the value of an equipment affix.

# Input Parameters
* [input:Equipment_Index] (Integer) - ID of the equipment. e.g. `3`
* [input:Affix_ID] (Integer) - ID of an affix of the equipment. This is **NOT** the index of the affix in the affix list. e.g. `9`

# Output Values
* [output:Affix_Value] (Floating Point Numbers) - Value of the affix.

# Usage
Equipments can have affixes,
which can provide the character with attribute bonus, unit status, or custom effect using a node graph.
Equipment affixes can be configured at Manage Equipment Data and be seen in-game.
[image:affix_demo]

Use this node to get the value of an affix.
Use [node:get_equipment_affix_list] to get the affix ID needed for this node.
[node:when_equipment_affix_value_changes] also provides the affix ID for the changed affix.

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
  this node returns `0.0`.
* If [input:Affix_ID] is not an ID of an affix of this equipment,
  this node returns `0.0`.
* For basic attribute percentage values,
  [output:Affix_Value] is not in the unit of percentage.
  For example, if an affix is configured to give 10% "ATK Adjustment Rate",
  then [output:Affix_Value] returns `0.1`, not `10.0`.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:get_equipment_affix_list]
* [node:get_equipment_affix_config_id]
* [node:set_equipment_affix_value]

# Authors
* kokokokomi222
