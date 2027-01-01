# Summary
Removes an item from a shop's purchase list.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Shop_Item_Config_ID] (Config ID) - Configuration ID of the item to remove. e.g. `1107296257`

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
Use this node to remove an item from the purchase list of a shop.

# Example
In this example, we have a node graph mounted on an entity with a shop component.
When the tab is selected,
we first store the list of all configuration IDs of items in the purchase list of the shop.
We iterate over the list and remove each item from the purchase list.
As the result, the shop will have no items left in its purchase list.
[image:remove_item_from_purchase_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error.
* If [input:Shop_ID] is not an ID of a shop, this node is no-op.
* If [input:Shop_Item_Config_ID] is not a configuration ID of an item
  in the purchase list of the shop, this node is no-op.

# Performance
This node took ~4 units to run on average.

# See Also
* [node:add_items_to_the_purchase_list]
* [node:set_item_purchase_info_in_the_purchase_list]
* [node:query_shop_purchase_item_list]
* [node:query_shop_item_purchase_info]
* [node:when_selling_items_to_the_shop]

# Authors
* kokokokomi222
