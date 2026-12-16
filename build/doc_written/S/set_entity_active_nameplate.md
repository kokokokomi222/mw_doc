# Summary
Sets active nameplates.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity with a nameplate component.
* [input:Nameplate_Config_ID_List] (Config ID List) - List of nameplate IDs to activate.

# Usage
Nameplate is a component that can show various information on the entity.
It can be configured to show text, icon, progress bar, timer,
HP and shield bar, or interrupt intake value.
[image:nameplate_showcase]
Use this node to activate and deactivate nameplates for an entity.
All nameplates that have the ID in [input:Nameplate_Config_ID_List]
will be activated, and all other nameplates will be deactivated.

You might want to use text bubble instead using [node:switch_active_text_bubble].

# Example
In this example, we have an entity that has three nameplates configured.
[image:nameplate_config]
When the tab is selected, we activate the nameplates with ID 1 and 2,
but deactivate the nameplate with ID 3.
[image:set_entity_active_nameplate_example]

# Notes
* If [input:Target_Entity] is not an entity,
  this node raises "Entity does not exist" error.
* If [input:Target_Entity] does not have a nameplate component,
  this node raises "Entity component does not exist" error.
* If [input:Nameplate_Config_ID_List] contains a nameplate ID that is out of range,
  the out-of-range ID is discarded from the list.

# Performance
This node took ~4 units to run on average.

# See Also
* **TO BE ADDED**

# Authors
* kokokokomi222