# Summary
Triggers when the amount of a currency changes in an inventory.

# Output Values
* [output:Currency_Owner_Entity] (Entity) - Entity with an inventory component.
* [output:Currency_Owner_GUID] (GUID) - GUID of the above entity. `0` if the entity was created dynamically.
* [output:Currency_Config_ID] (Config ID) - Configuration ID of the currency that changed, as configured in Currency and Inventory. e.g. `1115684865`
* [output:Currency_Change_Value] (Integer) - The amount of changes of the currency. This value can be negative if the amount of currency decreased.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
The inventory component can additionally hold currencies.
Players can interact with their character's inventory
and see the amounts of currencies they are holding
by opening the inventory menu in the game.
[image:currency_demo]

Use this node to listen to the event
when the amount of currency changes in an inventory.
Mount this node to the entity that mounts the inventory component.

# Example
In this example, we check whether the inventory owner gained more than 10000 of a certain currency.
If they did, we print `"Gained a lot of mora!"`.
[image:when_the_quantity_of_inventory_currency_changes_example]

# Notes
* [output:Currency_Owner_Entity] and [output:Currency_Owner_GUID] may not be the same as the self entity,
  if it was forwarded by [node:forwarding_event].
* This node triggers when an entity is created
  with an inventory component configured with currencies.
  In particular, it also triggers when a character is created
  with an inventory component configured with currencies.
* This node does not trigger
  if [node:increase_inventory_currency_quantity] is called
  with increase value set to `0`.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:when_the_quantity_of_inventory_item_changes]

# Authors
* kokokokomi222
