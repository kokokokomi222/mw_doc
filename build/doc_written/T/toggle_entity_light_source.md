# Summary
Enables or disables a light source.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity with a light source component.
* [input:Light_Source_ID] (Integer) - ID of the light source.
* [input:Enable_or_Disable] (Boolean) - `Yes` to enable the light source. `No` to disable the light source.

# Usage
Entity can have a light source component,
which can be used to light the scene.
[image:light_source_config]
Use this node to turn these light sources on or off.

# Example
In this example, we have an entity with a light source component
and a collision trigger configured for characters.
When a character enters the collision trigger, we turn the light source on.
When a character leaves the collision trigger, we turn the light source off.
[image:toggle_entity_light_source_example]

# Notes
* If [input:Target_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Target_Entity] does not have a light source component,
  this node raises "Entity component does not exist" error.
* If [input:Light_Source_ID] is not an ID of a light source,
  this node is no-op.

# Performance
This node took ~3 units to run on average.

# See Also
* **TO BE ADDED**

# Authors
* kokokokomi222