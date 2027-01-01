# Summary
Triggers when the value of an equipment affix changes.

# Output Values
* [output:Equipment_Owner] (Entity) - Entity that has the equipment in its inventory component.
* [output:Equipment_Owner_GUID] (GUID) - GUID of the above entity. `0` if created dynamically.
* [output:Equipment_Index] (Integer) - ID of the equipment.
* [output:Affix_ID] (Integer) - ID of the affix that changed.
* [output:Pre-Change_Value] (Floating Point Numbers) - Value of the affix before the change.
* [output:Post-Change_Value] (Floating Point Numbers) - Value of the affix after the change.

# Usage
Equipments can have affixes,
which can provide the character with attribute bonus, unit status, or custom effect using a node graph.
Equipment affixes can be configured at Manage Equipment Data and be seen in-game.
[image:affix_demo]

Use this node to listen to the event when an affix of equipment is changed.
This can occur from [node:set_equipment_affix_value].
This event does not trigger if an affix is initialized, added, or removed.

This node triggers on

* The entity node graph mounted on the entity that has the equipment in its inventory
* The item node graph mounted on the equipment

# Example
In this example, we test whether the affix that changed is the specific affix configuration.
If it is, we take the difference between the previous affix value and the new affix value,
then print the difference.
[image:when_equipment_affix_value_changes_example]

# Notes
* For basic attribute percentage values,
  [output:Pre-Change_Value] and [output:Post-Change_Value] are not in the unit of percentage.
  For example, if an affix is changed to give 10% "ATK Adjustment Rate",
  then [output:Post-Change_Value] returns `0.1`, not `10.0`.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:set_equipment_affix_value]

# Authors
* kokokokomi222
