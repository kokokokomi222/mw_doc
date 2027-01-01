# Summary
Open a shop for a player.

# Input Parameters
* [input:Player_Entity] (Entity) - Player entity to open the shop for.
* [input:Shop_Owner_Entity] (Entity) - Entity that has a shop component.
* [input:Shop_ID] (Integer) - ID of the shop to open. e.g. `1`

# Usage
Entities can have shop components that can sell or buy items from characters.
[image:shop_demo]

Use this node to open the shop for a player.
Use [node:close_shop] to close the shop from a node graph.

# Example
In this example, we have a node graph mounted on an entity that has a shop component.
We open the shop for the player that selects the tab.
[image:open_shop_example]

# Notes
* If [input:Player_Entity] is not a player entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Shop_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Shop_Owner_Entity] does not have a shop component,
  this node raises "Entity component does not exist" error.
* If [input:Shop_ID] is not an ID of a shop,
  this node is no-op.
* If there is a shop already opened for the player,
  this node closes the opened shop first, so only one shop is open at a time.
* The behavior of the shops appears buggy
  (sometimes an empty shop appears after closing a shop)
  when a multiple shop is opened in one node graph execution.
  We recommend that only one shop is opened at a time.

# Performance
This node took ~50 units to run on average.

# See Also
* [node:close_shop]

# Authors
* kokokokomi222
