# Summary
Gets the list of affix IDs of equipment.

# Input Parameters
* [input:Equipment_Index] (Integer) - ID of the equipment to query affixes. e.g. `3`

# Output Values
* [output:Equipment_Affix_List] (Integer List) - List of affix instance IDs. e.g. `[9, 13]`

# Usage
Equipments can have affixes,
which can provide the character with attribute bonus, unit status, or custom effect using a node graph.
Equipment affixes can be configured at Manage Equipment Data and be seen in-game.
[image:affix_demo]

Use this node to get the list of affix IDs of equipment.
Each affix is an instance that have its own ID that gets initialized with the equipment
or added later from a node graph.
These affix IDs can be used to query or modify the affix using the following nodes.

* [node:get_equipment_affix_config_id]
* [node:get_equipment_affix_value]
* [node:set_equipment_affix_value]
* [node:remove_equipment_affix]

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
  this node returns the empty list.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:get_equipment_affix_config_id]
* [node:get_equipment_affix_value]
* [node:set_equipment_affix_value]
* [node:remove_equipment_affix]

# Authors
* kokokokomi222
