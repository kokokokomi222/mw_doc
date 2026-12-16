# Summary
Gets the entity by GUID.

# Input Parameters
* [input:GUID] (GUID) - GUID of an entity.

# Output Values
* [output:Entity] (Entity) - Entity that has the GUID.

# Usage
GUID stands for "globally unique identifier".
Entities that are statically created on the stage each have a unique ID value that is fixed.
This GUID value can be used to find the entity.

Use this node to find the entity with the GUID.
This is a very common operation.

# Example
In this example, we want to show a text bubble on a specific entity when the tab is selected.
We find the entity using GUID.
[image:query_entity_by_guid_example]

# Notes
* [input:GUID] can be selected by clicking on the magnifier icon on the right.
* If [input:GUID] is not a GUID for an entity that is on the field,
  this node raises "Entity does not exist" error
  and returns the default entity `0`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:query_guid_by_entity]

# Authors
* kokokokomi222
