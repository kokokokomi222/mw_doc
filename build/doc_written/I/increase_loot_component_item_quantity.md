# Summary
Changes the number of an item in a loot.

# Input Parameters
* [input:Loot_Entity] (Entity) - Entity that is an instance of a loot prefab.
* [input:Item_Config_ID] (Config ID) - Configuration ID of the item to change. e.g. `1107296257`
* [input:Increase_Value] (Integer) - The value to add to the number of the item. Positive value will increase the number of the item. Negative value will decrease the number of the item.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to change the number of an item in a loot component.

# Example
In this example, we have a character skill that sends a signal.
When the signal is received,
we double the number of item (with configuration ID `1107296257`)
in loots that are 10 meters within the character that used the skill.
[image:increase_loot_component_item_quantity_example]

# Notes
* If [input:Loot_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Loot_Entity] does not have a loot component,
  this node raises "Entity component does not exist" error.
* If [input:Item_Config_ID] is not a configuration ID of an item,
  this node raises "Configuration ID does not exist" error.
* If [input:Increase_Value] would change the number of the item to negative,
  the number of the item is set to 0.
* If [input:Increase_Value] would change the number of the item
  to be greater than 4294967295 (the largest unsigned 32-bit integer),
  the number of the item is set to 4294967295.

# Performance
This node took ~4 units to run on average.

# See Also
* [node:get_loot_component_item_quantity]
* [node:get_all_items_from_loot_component]
* [node:increase_loot_component_currency_quantity]

# Authors
* kokokokomi222
