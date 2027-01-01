# Summary
Remove a shop item from a custom shop.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Shop_Item_ID] (Integer) - Shop ID of the item. e.g. `2`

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
Use this node to remove an item from the sales list of a custom shop.

Use [node:remove_item_from_inventory_shop_sales_list] instead for an inventory shop.

# Example
In this example, we have a node graph mounted on an entity
with a shop component that has a custom shop.
When the tab is selected,
we first store the list of all shop item IDs of items in the sales list of the shop.
We iterate over the list and remove each item from the sales list.
As the result, the shop will have no items left in its sales list.
[image:remove_item_from_customshop_sales_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error.
* If [input:Shop_ID] is not an ID of a shop, this node is no-op.
* If the shop is not a custom shop, this node is no-op.
* If [input:Shop_Item_ID] is not an ID of a shop item, this node is no-op.
* This node does not change the shop item ID of any existing shop items of this shop.
  For example, if the shop was configured to sell 4 items,
  the shop will start with the shop ID list `[1, 2, 3, 4]`.
  If the shop item with ID 3 was removed with this node,
  the shop's ID list will now be `[1, 2, 4]`.
  If a new item is added using [node:add_new_item_to_custom_shop_sales_list],
  the shop ID of the new item is `5`.

# Performance
This node took ~4 units to run on average.

# See Also
* [node:add_new_item_to_custom_shop_sales_list]
* [node:set_custom_shop_item_sales_info]
* [node:query_custom_shop_item_sales_list]
* [node:query_custom_shop_item_sales_info]
* [node:when_custom_shop_item_is_sold]

# Authors
* kokokokomi222
