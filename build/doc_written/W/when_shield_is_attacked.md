# Summary
Triggers when a shield is attacked.

# Output Values
* [output:Event_Source_Entity] (Entity) - Entity that has a shield effect.
* [output:Event_Source_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.
* [output:Attacker_Entity] (Entity) - Entity that attacked the shield.
* [output:Attacker_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.
* [output:Unit_Status_Config_ID] (Config ID) - Configuration ID of the unit status that has the shield effect. e.g. `1077936129`
* [output:Pre-Attack_Layers] (Integer) - Number of the unit status stacks before the attack.
* [output:Post-Attack_Layers] (Integer) - Number of the unit status stacks after the attack.
* [output:Shield_Value_of_this_Unit_Status_Before_Attack] (Floating Point Numbers) - Amount of hit point on the shield before the attack.
* [output:Shield_Value_of_this_Unit_Status_After_Attack] (Floating Point Numbers) - Amount of hit point on the shield after the attack.

# Usage
Shields can be added to entities using the unit status effect named "Shield".
The shield used by the effect can be configured in Shield Management.
[image:shield_management]

Use this node to listen to the event where a shield is attacked.

Note that unlike other unit status event nodes,
this node can be mounted either on a status node graph and on an entity node graph.

# Example
**TO BE ADDED**

# Notes
* [output:Event_Source_Entity] and [output:Event_Source_GUID] may not be the same as the self entity,
  if it was forwarded by [node:forwarding_event].
* When a shield layer is lost,
  it triggers [node:when_unit_status_changes].
  When all shield layers are lost,
  it triggers [node:when_unit_status_changes] and [node:when_unit_status_ends].

# Performance
This node took ~3 units to run on average.

# See Also
* [node:when_attacked]
* [node:when_unit_status_changes]
* [node:when_unit_status_ends]

# Authors
* kokokokomi222
