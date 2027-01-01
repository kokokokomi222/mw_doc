# Summary
Adds an item to an inventory shop.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Shop_Item_Config_ID] (Config ID) - Configuration ID of the item. e.g. `1107296257`
* [input:Sell_Currency_Dictionary] (Dictionary) - Dictionary of the price the shop asks for the item. Keys are configuration IDs of currencies and values are the amounts of currencies.
* [input:Affiliated_Tab_ID] (Integer) - ID of the affiliated tab of the item, as configured in "Shop Template Management". This input parameter is only meaningful if the shop template's "Shop item Tab Type" is configured as "Custom Tabs".
* [input:Sort_Priority] (Integer) - Sort priority of the item. Higher priority means the item shows up earlier in the list.
* [input:Can_Be_Sold] (Boolean) - `Yes` if the item is sold by this shop.

# Usage
Entities can have shop components that can sell or buy items from characters.
[node:open_shop] is used to open the shop for a player.
There are two types of shops: inventory shop and custom shop.
Inventory shop sells the items in their inventory,
while custom shop sells the items configured in the shop template.
[image:shop_demo]

Each inventory shop maintains a sales list,
a list of items and the information about each item,
such as the sale price of the item,
the tab the item belongs to,
sort priority of the item in the shop listing,
and whether the item is listed in the shop to be sold.
Use this node to add an item to the sales list of an inventory shop.

Use [node:add_new_item_to_custom_shop_sales_list] instead for a custom shop.

# Example
In this example, we have a node graph mounted on an entity
with a shop component that has an inventory shop.
When the tab is selected,
we add an item with configuration ID `1107296257` to the shop.
The item will cost 100 of the currency
with configuration ID `1115684865` to buy from this shop.
Tab of the item is set to `1`, but this will only take effect
if the shop template's "Shop item Tab Type" is configured as "Custom Tabs".
Sort priority is set to `10` and the item can be sold.
[image:add_new_item_to_inventory_shop_sales_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error.
* If [input:Shop_ID] is not an ID of a shop, this node is no-op.
* If the shop is not an inventory shop, this node is no-op.
* If [input:Shop_Item_Config_ID] is not a configuration ID of an item,
  this node is no-op.
* If [input:Shop_Item_Config_ID] is a configuration ID of an item
  that is already in the shop's sale list, this node is no-op.
* If a key of [input:Sell_Currency_Dictionary] is not a configuration ID of a currency,
  this node is no-op.
* If a value of [input:Sell_Currency_Dictionary] is negative,
  this entry is removed from the dictionary and
  this currency is set to 0 for the price of the item.
  There is no upper bound for the value of [input:Sell_Currency_Dictionary];
  even the largest signed 32-bit integer `2147483647` works.
* If the shop template's "Shop item Tab Type" is not configured as "Custom Tabs",
  [input:Affiliated_Tab_ID] is ignored.
  If [input:Affiliated_Tab_ID] is not a custom tab ID for the shop template,
  this node is no-op.
* If [input:Sort_Priority] is not positive,
  this node sets the sort priority as the non-positive value,
  even though sort priorities cannot be configured as
  non-positive values in "Shop Management".
* Remember that inventory shop must have the item in the inventory
  in order for it to appear in the shop.

# Performance
This node took ~12 units to run on average.

# See Also
* [node:set_inventory_shop_item_sales_info]
* [node:remove_item_from_inventory_shop_sales_list]
* [node:query_inventory_shop_item_sales_list]
* [node:query_inventory_shop_item_sales_info]
* [node:when_selling_inventory_items_in_the_shop]

# Authors
* kokokokomi222
