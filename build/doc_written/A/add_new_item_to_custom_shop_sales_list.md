# Summary
Adds a shop item to a custom shop.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Shop_Item_Config_ID] (Config ID) - Configuration ID of the item. e.g. `1107296257`
* [input:Sell_Currency_Dictionary] (Dictionary) - Dictionary of the price the shop asks for the item. Keys are configuration IDs of currencies and values are the amounts of currencies.
* [input:Affiliated_Tab_ID] (Integer) - ID of the affiliated tab of the item, as configured in "Shop Template Management". This input parameter is only meaningful if the shop template's "Shop item Tab Type" is configured as "Custom Tabs".
* [input:Limit_Purchase] (Boolean) - `Yes` to limit the number of the items purchasable.
* [input:Purchase_Limit] (Integer) - Purchase limit of the item.
* [input:Sort_Priority] (Integer) - Sort priority of the item. Higher priority means the item shows up earlier in the list.
* [input:Can_Be_Sold] (Boolean) - `Yes` if the item is sold by this shop.

# Output Values
* [output:Item_Index] (Integer) - Shop ID of the item. e.g. `2`

# Usage
Entities can have shop components that can sell or buy items from characters.
[node:open_shop] is used to open the shop for a player.
There are two types of shops: inventory shop and custom shop.
Inventory shop sells the items in their inventory,
while custom shop sells the items configured in the shop template.
[image:shop_demo]

Each custom shop maintains a sales list,
a list of items and the information about each item,
such as the sale price of the item,
the tab the item belongs to,
whether to limit the purchase of the item and what that limit is,
sort priority of the item in the shop listing,
and whether the item is listed in the shop to be sold.
Use this node to add an item to the sales list of a custom shop.

Use [node:add_new_item_to_inventory_shop_sales_list] instead for an inventory shop.

# Example
In this example, we have a node graph mounted on an entity
with a shop component that has a custom shop.
When the tab is selected,
we add an item with configuration ID `1107296257` to the shop.
The item will cost 100 of the currency
with configuration ID `1115684865` to buy from this shop.
Tab of the item is set to `1`, but this will only take effect
if the shop template's "Shop item Tab Type" is configured as "Custom Tabs".
We limit the purchase of this item to `20`.
Sort priority is set to `10` and the item can be sold.
[image:add_new_item_to_custom_shop_sales_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns `0`.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error and returns `0`.
* If [input:Shop_ID] is not an ID of a shop,
  this node does not add a shop item and returns `0`.
* If the shop is not a custom shop,
  this node does not add a shop item and returns `0`.
* If [input:Shop_Item_Config_ID] is not a configuration ID of an item,
  this node does not add a shop item and returns `0`.
* If [input:Shop_Item_Config_ID] is a configuration ID of an item,
  this node does not add a shop item and returns `0`.
* If a key of [input:Sell_Currency_Dictionary] is not a configuration ID of a currency,
  this node does not add a shop item and returns `0`.
* If a value of [input:Sell_Currency_Dictionary] is negative,
  this entry is removed from the dictionary and
  this currency is set to 0 for the price of the item.
  There is no upper bound for the value of [input:Sell_Currency_Dictionary];
  even the largest signed 32-bit integer `2147483647` works.
* If the shop template's "Shop item Tab Type" is not configured as "Custom Tabs",
  [input:Affiliated_Tab_ID] is ignored.
  If [input:Affiliated_Tab_ID] is not a custom tab ID for the shop template,
  this node does not add a shop item and returns `0`.
* If [input:Purchase_Limit] is negative,
  this node does not add a shop item and returns `0`.
  [input:Purchase_Limit] can be zero,
  but the item will appear in the shop as sold out with 0 item available.
  There is no upper limit to [input:Purchase_Limit];
  even the largest signed 32-bit integer `2147483647` works.
* If [input:Sort_Priority] is not positive,
  this node sets the sort priority as the non-positive value,
  even though sort priorities cannot be configured as
  non-positive values in "Shop Management".

# Performance
This node took ~11 units to run on average.

# See Also
* [node:set_custom_shop_item_sales_info]
* [node:remove_item_from_custom_shop_sales_list]
* [node:query_custom_shop_item_sales_list]
* [node:query_custom_shop_item_sales_info]
* [node:when_custom_shop_item_is_sold]

# Authors
* kokokokomi222
