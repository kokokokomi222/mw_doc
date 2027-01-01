# Summary
Close the open shop for a player.

# Input Parameters
* [input:Player_Entity] (Entity) - Player entity to close the shops for.

# Usage
Entities can have shop components that can sell or buy items from characters.
[image:shop_demo]

Use this node to close the shop for a player.
Use [node:open_shop] to open the shop.

# Example
In this example, we close the shop for all players when the timer is triggered.
[image:close_shop_example]

# Notes
* If [input:Player_Entity] is not a player entity,
  this node raises "Entity does not exist" error, which can be misleading.
* Opening a shop appears to have a small delay,
  so closing the shop immediately after calling [node:open_shop]
  in the same node graph execution does not work.

# Performance
This node took ~10 units to run on average.

# See Also
* [node:open_shop]

# Authors
* kokokokomi222
