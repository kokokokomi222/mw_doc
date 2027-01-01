# Summary
Drops a loot of an item or a currency from an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.
* [input:Item/Currency_Config_ID] (Config ID) - Configuration ID of the item to drop, or configuration ID of the currency to drop.
* [input:Quantity_Dropped] (Integer) - Amount of the item or the currency to drop in the loot.
* [input:Loot_Type] (Enumeration) - Type of the loot. One of `Shared Reward` or `Individualized Reward`. See notes for detail.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to drop a loot from an entity that has an inventory component.
The item or currency dropped will be subtracted from the inventory.
The loot is dropped at the current position of the entity.
Use [node:set_inventory_item_drop_contents] instead
to drop a loot with multiple items/currencies.

# Example
In this example, we have a creation that has some currency in its inventory
and has this node graph mounted.
When the creation is attacked,
we drop 10 of this currency (with configuration ID `1115684865`) as a loot.
[image:set_inventory_drop_items_currency_amount_example]

# Notes
* This node was renamed from "Set Inventory Drop Items/Currency Amount"
  to "Set Inventory Loot Item/Currency Quantity".
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error.
* If [input:Item/Currency_Config_ID] is
  not a configuration ID of an item or a currency,
  this node is no-op.
* If [input:Quantity_Dropped] is not positive,
  this node is no-op.
* If [input:Quantity_Dropped] is greater than
  the amount available in the inventory for that item/currency,
  the entire amount of the item/currency in the inventory is dropped as the loot.
* If [input:Loot_Type] is `Shared Reward`,
  one loot entity is shared between players and only one player can pick it up.
  For example, if 3 apples are dropped using this node,
  player 1 could pick up 1 apple
  (perhaps because this player's inventory is full and can't pick up more apples),
  and player 2 could pick up 2 apples,
  then the loot disappears for all players.
* If [input:Loot_Type] is `Individualized Reward`,
  each player gets a separate loot entity.
  For example, if 3 apples are dropped using this node,
  each player can pick up this loot
  and each player can gain 3 apples.
* The loot prefab used for this node is configured
  at the item detail panel for item and
  Currency and Inventory menu for currency.
  Note that this behavior differs from [node:set_inventory_item_drop_contents].
  [image:item_loot_config]
  [image:currency_loot_config]

# Performance
The performance of this node appears to depend on the number of players
and on [input:Loot_Type].
This node took ~80 units to run on average for one player.
This node took ~100 units to run on average for two players
with `Shared Reward` as [input:Loot_Type].
This node took ~130 units to run on average for two players
with `Individualized Reward` as [input:Loot_Type].

# See Also
* [node:set_inventory_item_drop_contents]
* [node:set_loot_drop_content]
* [node:trigger_loot_drop]

# Authors
* kokokokomi222
