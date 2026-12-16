# Summary
Applies environment configuration to players.

# Input Parameters
* [input:Environment_Config_Index] (Integer) - ID of an environment configuration. e.g. `1186988033`
* [input:Target_Player_List] (Entity List) - List of players to apply the environment configuration for.
* [input:Enable_Weather_Config] (Boolean) - `Yes` to enable the weather.
* [input:Weather_Config_Index] (Integer) - ID of the weather. e.g. `1`

# Usage
Environment can be set to change

* Global lighting
* Sky color
* Appearance and behavior of sun, moon, stars, galaxy, and clouds
* Light sources
* Weather (as of version 7.2, only fogs)

It can be configured in the terrain editor.
[image:environment_config]

Use this node to apply environment configuration to players.

# Example
In this example, we set environment configuration to all players on the field
when the tab is selected.
Weather with ID 1 will be enabled.
[image:set_environment_configuration_example]

# Notes
* If [input:Environment_Config_Index] is not an ID for an environment configuration,
  this node is no-op.
* If an entity in [input:Target_Player_List] is not a player entity,
  this node raises "Entity does not exist" error,
  but this node still functions correctly
  for the player entities in [input:Target_Player_List].
* If [input:Enable_Weather_Config] is `No`,
  weather is not enabled and [input:Weather_Config_Index] can be any value.
* If [input:Enable_Weather_Config] is `Yes`
  and [input:Weather_Config_Index] is not an ID of a weather,
  then this node is no-op.
  In particular, the environment configuration is not applied, not just weather.

# Performance
This node took ~3 units to run on average.

# See Also
* **TO BE ADDED**

# Authors
* kokokokomi222
