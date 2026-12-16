# Summary
Gets GUID of an entity.

# Input Parameters
* [input:Entity] (Entity) - Entity to query.

# Output Values
* [output:GUID] (GUID) - GUID of the entity. `0` if the entity was created dynamically.

# Usage
GUID stands for "globally unique identifier".
Entities that are statically created on the stage each have a unique ID value that is fixed.
This GUID value can be used to find the entity.

Use this node to get GUID of an entity.
If the entity was created dynamically
(using [node:create_prefab] or [node:create_prefab_group]),
this node will return `0`.

# Example
In this example, when the tab is selected,
we check whether the entity with the tab
is the specific entity with the GUID.
If it is that specific entity,
we show a text bubble on an entity.
[image:query_guid_by_entity_example]

# Notes
* If [input:Entity] is not an entity,
  this node raises "Entity does not exist" error and returns `0`.
* If [input:Entity] was created dynamically, this node returns `0`.
* Character entities are created dynamically, so it does not have a GUID.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:query_entity_by_guid]

# Authors
* kokokokomi222
