# Summary

[early_info]

Gets custom material properties.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to get the custom material properties from.

# Output Values
* [output:Enable_Custom_Model_Parameters?] (Boolean) - `Yes` if custom model properties are enabled for the entity
* [output:Parameter_Application_Type] (Enumeration) - One of `Override` or `Additive`, but it can also return `Empty enumeration`.
* [output:Metallic_(%)] (Floating Point Numbers) - How metallic the custom material is. `0.0` for not metallic, and `100.0` for fully metallic.
* [output:Smoothness_(%)] (Floating Point Numbers) - How smooth the metallic material is. `0.0` for most rough, and `100.0` for most smooth.

# Usage
Version 7.3 introduced custom material properties,
which can be set how metal and smooth the material is.
[image:custom_material_parameter_config]
See [node:edit_object_model_parameters] for details on 
how this affects the visual appearance.

Use this node to get the properties for the custom material of an entity.

# Example
In this example, we follow from the example in [node:edit_object_model_parameters].
When the tab is selected, we check whether this object
has the custom material properties enables,
and whether the metallic value is equal to 70%.
If both are true, we show a text bubble on this object.
[image:retrieve_object_model_parameters_example]

# Notes
* If [input:Target_Entity] does not exist,
  this node raises "Entity does not exist" error
  and returns `No`, `Empty enumeration`, `0`, `0`.
* If [input:Target_Entity] is not an object entity,
  this node raises "Entity does not exist" error, which is misleading,
  and returns `No`, `Empty enumeration`, `0`, `0`.
* If [input:Target_Entity] is an object entity
  but does not have custom model properties available;
  such as Normal Cube (model ID 20001875), Block Figure (model ID 20005071)
  Adult Male (model ID 10010030), or Empty Model;
  this node returns `No`, `Empty enumeration`, `0`, `0`.
* If [input:Target_Entity] was never configured for custom material properties,
  this node returns `No`, `Empty enumeration`, `0`, `0`.
* Even when [input:Target_Entity] has "Enable Custom Material Properties" disabled,
  this node can output the property values that were previously configured before disabling.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:edit_object_model_parameters]

# Authors
* kokokokomi222