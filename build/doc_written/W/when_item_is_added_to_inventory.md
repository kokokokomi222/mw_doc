# Summary
Triggers when an item is added to an inventory.

# Output Values
* [output:Item_Owner_Entity] (Entity) - Entity with an inventory component.
* [output:Item_Owner_GUID] (GUID) - GUID of the above entity. `0` if the entity was created dynamically.
* [output:Item_Config_ID] (Config ID) - Configuration ID of the item that was added. e.g. `1107296257`
* [output:Quantity_Obtained] (Integer) - Number of items added to the inventory.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to listen to the event
when an item is added to an inventory.
This node only triggers if the number of the item goes from zero to a positive number.
For example, this node does not trigger
if 5 apples are gained for an inventory that already has 10 apples.

It is important that this node must be in an item node graph,
not the entity node graph mounted to the entity with the inventory component.
This is configured in the item detail panel.
[image:item_node_graph_configure]

# Example
**TO BE ADDED**

# Notes
* The official documentation says
  "The Owner of the Inventory Component will receive it", but this is not true.
  This node must be in an item node graph, mounted to the item.
  This node does not trigger in an entity node graph.
* This node triggers when an entity is created
  with an inventory component configured with the item.
  In particular, it also triggers when a character is created
  with an inventory component configured with the item.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:when_item_is_lost_from_inventory]
* [node:when_the_quantity_of_inventory_item_changes]

# Authors
* kokokokomi222
