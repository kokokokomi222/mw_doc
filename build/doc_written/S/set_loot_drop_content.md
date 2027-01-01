# Summary
Sets the loot content of a trophies component.

# Input Parameters
* [input:Dropper_Entity] (Entity) - Entity with a trophies component.
* [input:Loot_Drop_Dictionary] (Dictionary) - Dictionary of items and currencies to drop. Keys are configuration IDs of item/currency. Values are amount of the item/currency.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to set the loot content of the trophies component of an entity.
This node will completely override the current content in the trophies component,
removing all items and currencies previously in it.

# Example
In this example, we have a character skill that sends a signal.
When the signal is received,
we set the loot content of the trophies components of creations
that are 10 meters within the character that used the skill.
The loot that drops when the creation is destroyed
will now contain exactly 100 of a currency (with configuration ID `1115684865`)
and 5 of an item (with configuration ID `1107296257`)
and nothing else.
[image:set_loot_drop_content_example]

# Notes
* If [input:Dropper_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Dropper_Entity] does not have a trophies component,
  this node raises "Entity component does not exist" error.
* If a key of [input:Loot_Drop_Dictionary] is
  not a configuration ID of an item or a currency,
  this dictionary entry is ignored.
* If a value of [input:Loot_Drop_Dictionary] is not positive,
  this dictionary entry is ignored.

# Performance
This node took ~8 units to run on average with 5 entries in [input:Loot_Drop_Dictionary].

# See Also
* [node:set_inventory_drop_items_currency_amount]
* [node:set_inventory_item_drop_contents]
* [node:trigger_loot_drop]

# Authors
* kokokokomi222
