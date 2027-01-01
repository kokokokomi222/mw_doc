# Summary
Gets all currencies in a loot component.

# Input Parameters
* [input:Dropper_Entity] (Entity) - Entity that is an instance of a loot prefab.

# Output Values
* [output:Currency_Dictionary] (Dictionary) - Dictionary of currencies in the loot of the entity. Keys are configuration IDs of the currencies and values are the number of currencies.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to get all currencies in a loot component.
Consider using [node:get_loot_component_currency_quantity] instead
if you just need the amount of a specific currency.

# Example
In this example, we get a loot entity by its GUID
then print the amount of a currency (with configuration ID `1115684865`) in that loot.
[image:get_all_currency_from_loot_component_example]

# Notes
* If [input:Dropper_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the empty dictionary.
* IF [input:Dropper_Entity] does not have a loot component,
  this node raises "Entity component does not exist" error and returns the empty dictionary.

# Performance
This node took ~15 units to run on average
when there are 5 different currencies in the loot component.

# See Also
* [node:get_all_items_from_loot_component]
* [node:get_loot_component_currency_quantity]
* [node:increase_loot_component_currency_quantity]

# Authors
* kokokokomi222
