# Summary
Triggers when equipment is initialized.

# Output Values
* [output:Equipment_Owner] (Entity) - Entity that has the equipment in its inventory component.
* [output:Equipment_Owner_GUID] (GUID) - GUID of the above entity. `0` if created dynamically.
* [output:Equipment_Index] (Integer) - ID of the initialized equipment. 

# Usage
Use this node to listen to the event when the equipment is initialized.
Equipment initializes when it first enters an inventory,
including when an entity is created with the equipment configured in its inventory.
This node may be useful for setting up equipment affixes using
[node:add_affix_to_equipment].

If equipment is in a trophies component or a loot component,
that equipment is not initialized until it enters an inventory of an entity.
If equipment was dropped from a destroyed character to a loot,
and then picked up by a character,
it does not trigger this node again,
because the equipment is already initialized.

This node must be equipped on the item node graph mounted on the equipment,
not the entity node graph mounted on the entity that has the equipment in its inventory component.
Item node graph can be added to equipment in the item detail panel.
[image:item_node_graph_configure]

# Example
In this example, we have an item node graph mounted on equipment.
We set an affix to the equipment when the equipment is initialized.
The value of the affix is overridden
such that the value is one of 2.7%, 3.1%, 3.5%, or 3.9%,
randomly selected with uniform distribution.
[image:add_affix_to_equipment_example]

# Notes
* **TO BE ADDED**

# Performance
This node took ~2 units to run on average.

# See Also
* [node:when_equipment_is_equipped]

# Authors
* kokokokomi222
