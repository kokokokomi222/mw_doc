# Summary
Gets the sale info of an item in an inventory shop.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Item_Config_ID] (Config ID) - Configuration ID of the item to query. e.g. `1107296257`

# Output Values
* [output:Sell_Currency_Dictionary] (Dictionary) - Dictionary of the price the shop asks for the item. Keys are configuration IDs of currencies and values are the amounts of currencies. See notes for detail. e.g. `{1115684865: 100, 1115684866: 0}`
* [output:Sort_Priority] (Integer) - Sort priority of the item. Higher priority means the item shows up earlier in the list.
* [output:Can_Be_Sold] (Boolean) - `Yes` if the item is sold by this shop.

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
Use this node to query the information about an item in the sales list of an inventory shop.

Use [node:query_custom_shop_item_sales_info] instead for a custom shop.

# Example
In this example, we have a node graph mounted on an entity
with a shop component that has an inventory shop.
We increase the price of the item by `10*N`
when `N` items are bought from this inventory shop.
[image:set_inventory_shop_item_sales_info_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the default values.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error and returns the default values.
* If [input:Shop_ID] is not an ID of a shop,
  this node returns the default values.
* If the shop is not an inventory shop,
  this node returns the default values.
* If [input:Item_Config_ID] is not a configuration ID of an item,
  this node returns the default values.
* If [input:Item_Config_ID] is not a configuration ID of an item
  that is in the sell list of the shop,
  this node returns the default values.
* [output:Sell_Currency_Dictionary] will return the empty dictionary
  on all errors above.
* If the item was configured in the "Shop Management",
  then [output:Sell_Currency_Dictionary] will return a dictionary
  with an entry for each configured currencies,
  even if the item costs zero of that currency
  (e.g. `{1115684865: 100, 1115684866: 0, 1115684867: 20}`). <br>
  Otherwise, if the item's sale info was set using 
  [node:set_inventory_shop_item_sales_info] or 
  [node:add_new_item_to_inventory_shop_sales_list],
  then [output:Sell_Currency_Dictionary] will return the dictionary
  that was passed to the node that set the sale info
  (with any negative value entries removed).

# Performance
This node took ~12 units to run on average.

# See Also
* [node:add_new_item_to_inventory_shop_sales_list]
* [node:set_inventory_shop_item_sales_info]
* [node:remove_item_from_inventory_shop_sales_list]
* [node:query_inventory_shop_item_sales_list]
* [node:when_selling_inventory_items_in_the_shop]

# Authors
* kokokokomi222
