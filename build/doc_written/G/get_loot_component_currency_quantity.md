# Summary
Gets the amount of a currency in a loot.

# Input Parameters
* [input:Loot_Entity] (Entity) - Entity that is an instance of a loot prefab.
* [input:Currency_Config_ID] (Config ID) - Configuration ID of the currency to query, as configured in Currency and Inventory. e.g. `1115684865`

# Output Values
* [output:Currency_Amount] (Integer) - Amount of the currency in the loot of the entity.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to get the amount of a currency in a loot component.
Consider using [node:get_all_currency_from_loot_component] instead
if you need the amount of all currencies in the loot component.

# Example
In this example, we have a character skill that sends a signal.
When the signal is received,
we double the amount of currency (with configuration ID `1115684865`)
in loots that are 10 meters within the character that used the skill.
[image:increase_loot_component_currency_quantity_example]

# Notes
* If [input:Loot_Entity] does not exist,
  this node raises "Entity does not exist" error and returns `0`.
* If [input:Loot_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error and returns `0`.
* If [input:Currency_Config_ID] is not a configuration ID of a currency,
  this node returns `0`.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:get_all_currency_from_loot_component]
* [node:increase_loot_component_currency_quantity]

# Authors
* kokokokomi222
