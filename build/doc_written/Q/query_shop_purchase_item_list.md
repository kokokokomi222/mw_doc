# Summary
Gets the list of items that a shop would purchase.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`

# Output Values
* [output:Item_Config_ID_List] (Config ID List) - List of configuration IDs of items on sale from the shop. e.g. `[1107296257, 1107296260]`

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
Use this node to get the purchase list from a shop.

# Example
In this example, we have a node graph mounted on an entity with a shop component.
When the tab is selected,
we iterate over the purchase list of the shop.
If an item in the purchase list is set to not purchasable,
we set that item to be purchasable.
[image:set_item_purchase_info_in_the_purchase_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the empty list.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error and returns the empty list.
* If [input:Shop_ID] is not an ID of a shop,
  this node returns the empty list.

# Performance
This node took ~6 units to run on average when [output:Item_Config_ID_List] has 10 items.

# See Also
* [node:add_items_to_the_purchase_list]
* [node:set_item_purchase_info_in_the_purchase_list]
* [node:remove_item_from_purchase_list]
* [node:query_shop_item_purchase_info]
* [node:when_selling_items_to_the_shop]

# Authors
* kokokokomi222
