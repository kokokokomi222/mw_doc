# Summary
Gets the sale info of a shop item in a custom shop.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Shop_Item_ID] (Integer) - ID of the shop item to query, as configured in "Price Settings" of "Shop Template Management". e.g. `2`

# Output Values
* [output:Item_Config_ID] (Config ID) - Configuration ID of the item. e.g. `1107296257`
* [output:Sell_Currency_Dictionary] (Dictionary) - Dictionary of the price the shop asks for the item. Keys are configuration IDs of currencies and values are the amounts of currencies. See notes for detail. e.g. `{1115684865: 100, 1115684866: 0}`
* [output:Affiliated_Tab_ID] (Integer) - ID of the affiliated tab of the item, as configured in "Price Settings" of "Shop Template Management".
* [output:Limit_Purchase] (Boolean) - `Yes` to limit the number of the items purchasable.
* [output:Purchase_Limit] (Integer) - Purchase limit of the item.
* [output:Sort_Priority] (Integer) - Sort priority of the item. Higher priority means the item shows up earlier in the list.
* [output:Can_Be_Sold] (Boolean) - `Yes` if the item is sold by this shop.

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
Use this node to query the information about an item in the sales list of a custom shop.

Use [node:query_inventory_shop_item_sales_info] instead for an inventory shop.

# Example
In this example, we have a node graph mounted on an entity
with a shop component that has a custom shop.
We increase the price of the item by `10*N`
when `N` items are bought from this custom shop.
[image:set_custom_shop_item_sales_info_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the default values.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error and returns the default values.
* If [input:Shop_ID] is not an ID of a shop,
  this node returns the default values.
* If the shop is not a custom shop,
  this node returns the default values.
* If [input:Shop_Item_ID] is not an ID of a shop item,
  this node returns the default values.
* [output:Sell_Currency_Dictionary] will return the empty dictionary
  on all errors above.
* If the item was configured in the "Shop Management",
  then [output:Sell_Currency_Dictionary] will return a dictionary
  with an entry for each configured currencies,
  even if the item costs zero of that currency
  (e.g. `{1115684865: 100, 1115684866: 0, 1115684867: 20}`). <br>
  Otherwise, if the item's sale info was set using 
  [node:set_custom_shop_item_sales_info] or 
  [node:add_new_item_to_custom_shop_sales_list],
  then [output:Sell_Currency_Dictionary] will return the dictionary
  that was passed to the node that set the sale info
  (with any negative value entries removed).

# Performance
This node took ~13 units to run on average.

# See Also
* [node:add_new_item_to_custom_shop_sales_list]
* [node:set_custom_shop_item_sales_info]
* [node:remove_item_from_custom_shop_sales_list]
* [node:query_custom_shop_item_sales_list]
* [node:when_custom_shop_item_is_sold]

# Authors
* kokokokomi222
