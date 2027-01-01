# Summary
Gets the purchase info of an item in a shop.

# Input Parameters
* [input:Shop_Owner_Entity] (Entity) - Entity that has the shop component.
* [input:Shop_ID] (Integer) - ID of the shop in the shop component. e.g. `1`
* [input:Item_Config_ID] (Config ID) - Configuration ID of the item to query. e.g. `1107296257`

# Output Values
* [output:Purchase_Currency_Dictionary] (Dictionary) - Dictionary of the price the shop pays out for the item. Keys are configuration IDs of currencies and values are the amounts of currencies. See notes for detail. e.g. `{1115684865: 100, 1115684866: 0}`
* [output:Purchasable] (Boolean) - `Yes` if the item is purchasable by this shop.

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
Use this node to query the information about an item in the purchase list of a shop.

# Example
In this example, we have a node graph mounted on an entity with a shop component.
When the tab is selected,
we iterate over the purchase list of the shop.
If an item in the purchase list is set to not purchasable,
we set that item to be purchasable.
[image:set_item_purchase_info_in_the_purchase_list_example]

# Notes
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the default values.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error and returns the default values.
* If [input:Shop_ID] is not an ID of a shop,
  this node returns the default values.
* If [input:Item_Config_ID] is not a configuration ID of an item,
  this node returns the default values.
* If [input:Item_Config_ID] is not a configuration ID of an item
  that is in the purchase list of the shop,
  this node returns the default values.
* [output:Purchase_Currency_Dictionary] will return the empty dictionary
  on all errors above.
* If the purchase item was configured in the "Shop Management",
  then [output:Purchase_Currency_Dictionary] will return a dictionary
  with an entry for each configured currencies,
  even if the item pays zero of that currency
  (e.g. `{1115684865: 100, 1115684866: 0, 1115684867: 20}`). <br>
  Otherwise, if the item's purchase info was set using 
  [node:set_item_purchase_info_in_the_purchase_list] or 
  [node:add_items_to_the_purchase_list],
  then [output:Sell_Currency_Dictionary] will return the dictionary
  that was passed to the node that set the purchase info
  (with any negative value entries removed).

# Performance
This node took ~12 units to run on average.

# See Also
* [node:add_items_to_the_purchase_list]
* [node:set_item_purchase_info_in_the_purchase_list]
* [node:remove_item_from_purchase_list]
* [node:query_shop_item_purchase_info]
* [node:when_selling_items_to_the_shop]

# Authors
* kokokokomi222
