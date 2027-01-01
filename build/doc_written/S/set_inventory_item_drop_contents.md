# Summary
Drops a loot from an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.
* [input:Item_Drop_Dictionary] (Dictionary) - Dictionary of items and currencies to drop. Keys are configuration IDs of the item/currency. Values are amount of the item/currency.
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
Consider using [node:set_inventory_drop_items_currency_amount] instead 
if the loot only consists of one item or currency.

# Example
In this example, we drop a loot from the character that selects the tab.
The loot contains 100 of a currency (with configuration ID `1115684865`)
and 5 of an item (with configuration ID `1107296257`).
[image:set_inventory_item_drop_contents_example]

# Notes
* This node was renamed from "Set Inventory Item Drop Contents"
  to "Set Inventory Item Drop Content".
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error.
* If a key of [input:Item_Drop_Dictionary] is
  not a configuration ID of an item or a currency,
  this dictionary entry is ignored.
* If a value of [input:Item_Drop_Dictionary] is not positive,
  this dictionary entry is ignored.
* If a value of [input:Item_Drop_Dictionary] is greater than
  the amount available in the inventory for that item/currency,
  the entire amount of the item/currency in the inventory is dropped for the loot.
* If [input:Loot_Type] is `Shared Reward`,
  one loot entity is shared between players.
  For example, if 3 apples and 10 mora are dropped using this node,
  player 1 could pick up 1 apple
  (perhaps because this player's inventory is full and can't pick up more apples),
  player 2 could pick up 2 apples,
  and player 3 could pick up 10 mora,
  then the loot disappears for all players.
* If [input:Loot_Type] is `Individualized Reward`,
  each player gets a separate loot entity.
  For example, if 3 apples and 10 mora are dropped using this node,
  each player can pick up this loot
  and each player can gain 3 apples and 10 mora.
* The loot prefab used for this node is configured
  at Currency and Inventory menu for the inventory template
  of the inventory component of [input:Inventory_Owner_Entity].
  Note that this behavior differs from [node:set_inventory_drop_items_currency_amount].
  [image:inventory_loot_config]

# Performance
The performance of this node appears to depend on many factors, such as
the number of players, [input:Loot_Type], and the size of [input:Item_Drop_Dictionary].
Profile it for your own use case.

# See Also
* [node:set_inventory_drop_items_currency_amount]
* [node:set_loot_drop_content]
* [node:trigger_loot_drop]

# Authors
* kokokokomi222
