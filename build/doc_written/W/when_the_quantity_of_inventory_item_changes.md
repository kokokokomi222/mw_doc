# Summary
Triggers when the number of an item changes in an inventory.

# Output Values
* [output:Item_Owner_Entity] (Entity) - Entity with an inventory component.
* [output:Item_Owner_GUID] (GUID) - GUID of the above entity. `0` if the entity was created dynamically.
* [output:Item_Config_ID] (Config ID) - Configuration ID of the item that changed quantity. e.g. `1107296257`
* [output:Pre-Change_Quantity] (Integer) - Number of the item in the inventory before the change.
* [output:Post-Change_Quantity] (Integer) - Number of the item in the inventory after the change.
* [output:Reason_for_Change] (Enumeration) - One of `Destroy`, `Discard`, `Use`, `Defeat Drops`, `Shop Trade`, `Node Graph Operation`, `Pick Up`, `Default`. See notes for detail.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to listen to the event
when the number of an item changes in an inventory.

It is important that this node must be in an item node graph,
not the entity node graph mounted to the entity with the inventory component.
This is configured in the item detail panel.
[image:item_node_graph_configure]

# Example
In this example, we have an item node graph mounted on an item.
If the changed item has a certain configuration ID, and the reason for the change was `Discard`,
then we print the number of discarded item.
[image:when_the_quantity_of_inventory_item_changes_example]

# Notes
* The official documentation says
  "The Owner of the Inventory Component will receive it", but this is not true.
  This node must be in an item node graph, mounted to the item.
  This node does not trigger in an entity node graph.
* This node triggers when an entity is created
  with an inventory component configured with the item.
  In particular, it also triggers when a character is created
  with an inventory component configured with the item.
* [output:Reason_for_Change] outputs as described below:
  <table><tbody>
    <tr>
        <th>Reason for Change</th>
        <th>Description</th>
    </tr>
    <tr>
        <td>Destroy</td>
        <td>This output could not be produced in testing.</td>
    </tr>
    <tr>
        <td>Discard</td>
        <td>Occurs when the item is discarded from a character.</td>
    </tr>
    <tr>
        <td>Use</td>
        <td>Occurs when the item is used by a character.</td>
    </tr>
    <tr>
        <td>Defeat Drops</td>
        <td>
            Occurs when a character is destroyed and lose their inventory.
            This node does not trigger if the character's inventory template has
            "Destruction Debris" configured as "Save".
            This node does not appear to trigger for creations.
        </td>
    </tr>
    <tr>
        <td>Shop Trade</td>
        <td>
            Occurs when a player purchases or sells an item at a shop.
            This node triggers twice,
            once for the player and once for the shop entity.
        </td>
    </tr>
    <tr>
        <td>Node Graph Operation</td>
        <td>
            Occurs when the number of the item is changed by 
            [node:increase_inventory_item_quantity].
        </td>
    </tr>
    <tr>
        <td>Pick Up</td>
        <td>Occurs when the character picks up the item from a loot.</td>
    </tr>
    <tr>
        <td>Default</td>
        <td>Occurs when an entity is created with the item in the inventory.</td>
    </tr>
  </tbody></table>

# Performance
This node took ~4 units to run on average.

# See Also
* [node:when_item_is_added_to_inventory]
* [node:when_item_is_lost_from_inventory]
* [node:when_items_in_the_inventory_are_used]
* [node:when_the_quantity_of_inventory_currency_changes]

# Authors
* kokokokomi222
