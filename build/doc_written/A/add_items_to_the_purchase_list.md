# Summary
Adds an item that a shop can purchase.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Shop_Item_Config_ID] (Config ID) - Configuration ID of the item. e.g. `1107296257`
* [input:Purchase_Currency_Dictionary] (Dictionary) - Dictionary of the price the shop pays out for the item. Keys are configuration IDs of currencies and values are the amounts of currencies.
* [input:Purchasable] (Boolean) - `Yes` if the item is purchasable by this shop.

# Usage
Entities can have shop components that can sell or buy items from characters.
[node:open_shop] is used to open the shop for a player.
There are two types of shops: inventory shop and custom shop.
Inventory shop sells the items in their inventory,
while custom shop sells the items configured in the shop template.
[image:shop_demo]

Each shop maintains a purchase list,
a list of items and the information about each item,
such as the purchase price of the item
and whether the item can be purchased by the shop.
Use this node to add an item to the purchase list of a shop.

# Example
In this example, we have a node graph mounted on an entity with a shop component.
When the tab is selected,
we add an item with configuration ID `1107296257` to the shop.
The item will cost 100 of the currency
with configuration ID `1115684865` to sell to this shop.
[image:add_items_to_the_purchase_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error.
* If [input:Shop_ID] is not an ID of a shop, this node is no-op.
* If [input:Shop_Item_Config_ID] is not a configuration ID of an item,
  this node is no-op.
* If [input:Shop_Item_Config_ID] is a configuration ID of an item
  that is already in the shop's purchase list, this node is no-op.
* If a key of [input:Purchase_Currency_Dictionary] is not a configuration ID of a currency,
  this node is no-op.
* If a value of [input:Purchase_Currency_Dictionary] is negative,
  this entry is removed from the dictionary and
  this currency is set to 0 for the price of the item.
  There is no upper bound for the value of [input:Purchase_Currency_Dictionary];
  even the largest signed 32-bit integer `2147483647` works.

# Performance
This node took ~11 units to run on average.

# See Also
* [node:set_item_purchase_info_in_the_purchase_list]
* [node:remove_item_from_purchase_list]
* [node:query_shop_purchase_item_list]
* [node:query_shop_item_purchase_info]
* [node:when_selling_items_to_the_shop]

# Authors
* kokokokomi222
