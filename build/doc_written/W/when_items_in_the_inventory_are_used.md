# Summary
Triggers when an item is used from an inventory.

# Output Values
* [output:Item_Owner_Entity] (Entity) - Entity with an inventory component.
* [output:Item_Owner_GUID] (GUID) - GUID of the above entity. `0` if the entity was created dynamically.
* [output:Item_Config_ID] (Config ID) - Configuration ID of the item that was used. e.g. `1107296257`
* [output:Amount_Used] (Integer) - Number of items used from the inventory.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to listen to the event
when an item is used from an inventory.
This is where the behavior of a consumable item would be programmed at.

It is important that this node must be in an item node graph,
not the entity node graph mounted to the entity with the inventory component.
This is configured in the item detail panel.
[image:item_node_graph_configure]

# Example
In this example, we have an item node graph mounted on an item.
When the inventory item is used,
we check whether the item configuration ID is the correct one.
If it is, we heal the character by 100 HP for each used item.
[image:when_inventory_item_is_used_example]

# Notes
* This node was renamed from "When Items in the Inventory Are Used" to
  "When Inventory Item is Used".
* The official documentation says
  "The Owner of the Inventory Component will receive it", but this is not true.
  This node must be in an item node graph, mounted to the item.
  This node does not trigger in an entity node graph.
* [node:when_the_quantity_of_inventory_item_changes] also triggers with this node
  with the reason for change set to "Use".

# Performance
This node took ~3 units to run on average.

# See Also
* [node:when_item_is_added_to_inventory]
* [node:when_item_is_lost_from_inventory]
* [node:when_the_quantity_of_inventory_item_changes]

# Authors
* kokokokomi222
