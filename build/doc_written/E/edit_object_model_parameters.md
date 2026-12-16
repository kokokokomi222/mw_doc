# Summary

[early_info]

Modifies custom material properties.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to modify the custom material properties for.
* [input:Enable_Custom_Model_Parameters?] (Boolean) - `Yes` to enable custom model properties for the entity.
* [input:Parameter_Application_Type] (Enumeration) - One of `Override` or `Additive`.
* [input:Metallic_(%)] (Floating Point Numbers) - How metallic the custom material is. `0.0` for not metallic, and `100.0` for fully metallic.
* [input:Smoothness_(%)] (Floating Point Numbers) - How smooth the metallic material is. `0.0` for roughest material, and `100.0` for smoothest material.

# Usage
Version 7.3 introduced custom material properties,
which can set how metallic and smooth the material is.
[image:custom_material_parameter_config]
See notes below for details on how this affects the visible appearance.

Use this node to set the properties for the custom material of an entity.

# Example
In this example, we have a skill
that signals the server node graph with the character location.
We iterate over all object entity on the field
that is within 10 meters of the character location,
and set its custom material properties to be 70% metallic and 70% smoothness.
We also set their model color to `16111481 = 0xF5D779`.
[image:edit_object_model_parameters_example]
The result is that all nearby objects turn into gold when the skill is used.
[image:edit_object_model_parameters_example_result]

# Notes
* If [input:Target_Entity] is not an object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Target_Entity] is an object entity
  but does not have custom model properties available;
  such as Normal Cube (model ID 20001875), Block Figure (model ID 20005071),
  Adult Male (model ID 10010030), or Empty Model;
  this node is no-op.
* If [input:Enable_Custom_Model_Parameters?] is set to `No`,
  this node does not write the custom material properties.
  i.e. [input:Enable_Custom_Model_Parameters?], [input:Metallic_(%)],
  and [input:Smoothness_(%)] values are just discarded and
  the previous values of the custom material properties are maintained.
* If [input:Enable_Custom_Model_Parameters?] is set to `No`,
  none of the custom material properties are applicable for the rendering.
  It will render normally without taking custom model properties into account.
* If [input:Metallic_(%)] is less than `0` or greater than `100`,
  this node is no-op.
* If [input:Smoothness_(%)] is less than `0` or greater than `100`,
  this node is no-op.
* The precise behavior of [input:Parameter_Application_Type]
  could not be determined from testing.
  When it is set to `Override`, it behaves as expected.
  However, when [input:Parameter_Application_Type] is `Additive`,
  the visual difference was too subtle to notice in testing.
  We recommend using `Override` in most cases.
* In typical game graphics,
  specular is the direct reflection from a light source by a material to the viewer
  (so direction of light, surface normal, and camera matter),
  but diffuse is reflection from a light source by a material at scattering angles
  (so only direction of light and surface normal matter).
  More metallic a material is, it shows more specular than diffuse.
  Reflected color also gets tinted by the base color for metals.
  Smoothness determines how sharp the specular reflection is.<br>
  Below is an example where metallic was changed from 0% to 50% to 100%.
  [image:metallic_material]
  Below is an example where smoothness was changed from 0% to 50% to 90%.
  (specular can be difficult to see when the smoothness is too high,
  because it requires precise camera angle)
  [image:smoothness_material]

# Performance
This node took ~5 units to run on average.

# See Also
* [node:retrieve_object_model_parameters]

# Authors
* kokokokomi222