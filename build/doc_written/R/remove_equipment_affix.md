# Summary
Removes an affix from equipment.

# Input Parameters
* [input:Equipment_ID] (Integer) - ID of the equipment to remove the affix from. e.g. `3`
* [input:Affix_ID] (Integer) - ID of the affix of the equipment to remove. This is **NOT** the index of the affix in the affix list. e.g. `9`

# Usage
Equipments can have affixes,
which can provide the character with attribute bonus, unit status, or custom effect using a node graph.
Equipment affixes can be configured at Manage Equipment Data and be seen in-game.
[image:affix_demo]

Use this node to remove an affix.
Use [node:get_equipment_affix_list] to get the affix ID needed for this node.
[node:when_equipment_affix_value_changes] also provides the affix ID for the changed affix.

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
* If [input:Affix_ID] is not an ID of an affix of this equipment,
  this node is no-op.

# Performance
This node took ~15 units to run on average.

# See Also
* [node:add_affix_to_equipment_at_specified_id]
* [node:add_affix_to_equipment]
* [node:get_equipment_affix_list]

# Authors
* kokokokomi222
