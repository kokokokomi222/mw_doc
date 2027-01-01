# Summary
Triggers when an item is sold from a custom shop.

# Output Values
* [output:Shop_Owner] (Entity) - Entity that has the shop component.
* [output:Shop_Owner_GUID] (GUID) - GUID of the above entity. `0` if created dynamically.
* [output:Buyer_Entity] (Entity) - Character entity that bought the item.
* [output:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [output:Shop_Item_ID] (Integer) - ID of the shop item that was sold, as configured in "Price Settings" of "Shop Template Management". e.g. `2`
* [output:Purchase_Quantity] (Integer) - Number of the item bought.

# Usage
Entities can have shop components that can sell or buy items from characters.
[node:open_shop] is used to open the shop for a player.
There are two types of shops: inventory shop and custom shop.
Inventory shop sells the items in their inventory,
while custom shop sells the items configured in the shop template.
[image:shop_demo]

Use this node to listen to the event when an item is sold from a custom shop.
This node must be in a node graph mounted on the entity that has the shop component.

Use [node:when_selling_inventory_items_in_the_shop] instead for an inventory shop.
Use [node:when_selling_items_to_the_shop] for the event when an item is purchased by a shop.

# Example
In this example, we have a node graph mounted on an entity
with a shop component that has a custom shop.
We increase the price of the item by `10*N`
when `N` items are bought from this custom shop.
[image:set_custom_shop_item_sales_info_example]

# Notes
* This node was renamed from "When Custom Shop Item Is Sold"
  to "When Custom Shop Item Is Sold in the Shop",
  making the name consistent with [node:when_selling_inventory_items_in_the_shop].

# Performance
This node took ~3 units to run on average.

# See Also
* [node:add_new_item_to_custom_shop_sales_list]
* [node:set_custom_shop_item_sales_info]
* [node:remove_item_from_custom_shop_sales_list]
* [node:query_custom_shop_item_sales_list]
* [node:query_custom_shop_item_sales_info]

# Authors
* kokokokomi222
