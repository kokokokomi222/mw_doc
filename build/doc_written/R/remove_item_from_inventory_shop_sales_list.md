# Summary
Remove an item from an inventory shop.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Item_Config_ID] (Config ID) - Configuration ID of the item to remove. e.g. `1107296257`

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
Use this node to remove an item from the sales list of an inventory shop.

Use [node:remove_item_from_custom_shop_sales_list] instead for a custom shop.

# Example
In this example, we have a node graph mounted on an entity
with a shop component that has an inventory shop.
When the tab is selected,
we first store the list of all configuration IDs of items in the sales list of the shop.
We iterate over the list and remove each item from the sales list.
As the result, the shop will have no items left in its sales list.
[image:remove_item_from_inventory_shop_sales_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error.
* If [input:Shop_ID] is not an ID of a shop, this node is no-op.
* If the shop is not an inventory shop, this node is no-op.
* If [input:Item_Config_ID] is not a configuration ID of an item
  in the sales list of the shop, this node is no-op.

# Performance
This node took ~4 units to run on average.

# See Also
* [node:add_new_item_to_inventory_shop_sales_list]
* [node:set_inventory_shop_item_sales_info]
* [node:query_inventory_shop_item_sales_list]
* [node:query_inventory_shop_item_sales_info]
* [node:when_selling_inventory_items_in_the_shop]

# Authors
* kokokokomi222
