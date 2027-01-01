# Summary
Drops a loot from an entity.

# Input Parameters
* [input:Dropper_Entity] (Entity) - Entity with a trophies component.
* [input:Loot_Type] (Enumeration) - Type of the loot. One of `Shared Reward` or `Individualized Reward`. See notes for detail.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to drop a loot from an entity that has a trophies component.
The entity retains the content of the trophies component.
The loot is dropped at the current position of the entity.
It is unnecessary to call this node on destruction of an entity,
because the loot from the trophies component is automatically dropped on destruction.

# Example
In this example, we have a creation that has a trophies component
and has this node graph mounted.
When the creation is attacked,
we drop the contents of the trophies component as a loot
if the damage is greater or equal to 100000.
[image:trigger_loot_drop_example]

# Notes
* If [input:Dropper_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Dropper_Entity] does not have a trophies component,
  this node raises "Entity component does not exist" error.
* If [input:Loot_Type] is `Shared Reward`,
  one loot entity is shared between players.
  For example, if 3 apples and 10 mora are dropped using this node,
  player 1 could pick up 1 apple
  (perhaps because this player's inventory is full and can't pick up more apples),
  player 2 could pick up 2 apples,
  and player 3 could pick up 10 mora,
  then the loot disappears for all players.
* If [input:Loot_Type] is `Individualized Reward`,
  each player gets a separate loot entity.
  For example, if 3 apples and 10 mora are dropped using this node,
  each player can pick up this loot
  and each player can gain 3 apples and 10 mora.
* [input:Dropper_Entity] retains the content of the trophies component.
  If this node is called again or the entity is destroyed,
  another loot drops.

# Performance
The performance of this node appears to depend on the number of players
and on [input:Loot_Type].
This node took ~65 units to run on average for one player.
This node took ~85 units to run on average for two players
with `Shared Reward` as [input:Loot_Type].
This node took ~115 units to run on average for two players
with `Individualized Reward` as [input:Loot_Type].

# See Also
* [node:set_inventory_drop_items_currency_amount]
* [node:set_inventory_item_drop_contents]
* [node:set_loot_drop_content]

# Authors
* kokokokomi222
