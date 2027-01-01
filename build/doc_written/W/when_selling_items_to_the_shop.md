# Summary
Triggers when an item is purchased by a shop.

# Output Values
* [output:Shop_Owner] (Entity) - Entity that has the shop component.
* [output:Shop_Owner_GUID] (GUID) - GUID of the above entity. `0` if created dynamically.
* [output:Seller_Entity] (Entity) - Character entity that sold the item.
* [output:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [output:Purchase_Item_Dictionary] (Dictionary) - Dictionary of the items purchased by the shop. Keys are the configuration ID of the items, values are the numbers of the items. This dictionary can have more than one entry when a bulk sale occurs.

# Usage
Entities can have shop components that can sell or buy items from characters.
[node:open_shop] is used to open the shop for a player.
There are two types of shops: inventory shop and custom shop.
Inventory shop sells the items in their inventory,
while custom shop sells the items configured in the shop template.
[image:shop_demo]

Use this node to listen to the event when an item is purchased by a shop.
This node must be in a node graph mounted on the entity that has the shop component.

Use [node:when_selling_inventory_items_in_the_shop] or
[node:when_custom_shop_item_is_sold]
for the event when an item is sold from a shop.
Use [node:when_equipment_is_purchased] to get the IDs of the equipment purchased.

# Example
In this example, we have a node graph mounted on an entity with a shop component.
This node graph prints the amount of a currency
gained by the character that sold items to this shop.
We have a local variable that keeps the total currency gained that is initialized to 0.
We iterate over keys of [output:Purchase_Item_Dictionary],
getting the price of the item from the purchase list
and also the number of the items sold.
We multiply those two numbers and add it to the local variable.
Finally, when the loop is finished, we print the local variable.
[image:when_selling_items_to_the_shop_example]

# Notes
* This node was renamed from "When selling items to the shop"
  to "When the Shop Buys an Item",
  making which entity mounts this node more clear.
* A bulk sale triggers this node only once.

# Performance
This node took ~18 units to run on average.

# See Also
* [node:add_items_to_the_purchase_list]
* [node:set_item_purchase_info_in_the_purchase_list]
* [node:remove_item_from_purchase_list]
* [node:query_shop_purchase_item_list]
* [node:query_shop_item_purchase_info]
* [node:when_equipment_is_purchased]

# Authors
* kokokokomi222
