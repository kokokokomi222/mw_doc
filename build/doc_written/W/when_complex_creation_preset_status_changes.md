# Summary
Triggers when the preset status of a complex creation changes.

# Output Values
* [output:Event_Source_Entity] (Entity) - Complex creation entity that changes its preset status.
* [output:Event_Source_GUID] (GUID) - GUID of the above entity. `0` if dynamically created.
* [output:Preset_Status_Index] (Integer) - ID of the preset status. e.g. `100050110`
* [output:Pre-Change_Value] (Integer) - Value of the preset status before the change. e.g. `1`
* [output:Post-Change_Value] (Integer) - Value of the preset status after the change. e.g. `2`

# Usage
Some complex creations come with built-in preset status.
These are different states that the model can be in
(e.g. a ruin grader can be in kneeling pose)
and transitioning animation is shown when preset state changes.
This node listens to the change to this preset status.

Use [node:when_preset_status_changes] instead for objects.

# Example
In this example, we have a Snow-Winged Goose complex creation entity
that has two preset status states:
`1` for standing and `2` for crouched.
[image:complex_creation_preset_status_config]
When the preset status changes on this creation to `2` (which means it is crouched),
we play a VFX effect.
[image:when_complex_creation_preset_status_changes_example]

# Notes
* [output:Event_Source_Entity] and [output:Event_Source_GUID] may not be the same as the self entity,
  if it was forwarded by [node:forwarding_event].
* If the previous preset status and the new preset status is the same,
  it still triggers this event.
* This node has a [output:Preset_Status_Index] output
  because some complex creations may have multiple preset statuses.
  As of version 7.2, the only complex creation with multiple preset statuses
  is "Floating Hydro Fungus".
* There are only 8 complex creations that have a preset status as of version 7.2.
  <table><tbody>
    <tr>
        <th>Model Name</th>
        <th>Model ID</th>
        <th>Preset Status Index</th>
        <th>Preset Status Values</th>
    </tr>
    <tr>
        <td>Hilichurl Fighter</td>
        <td>30007001</td>
        <td>100070010</td>
        <td>
            1 - Right hand clenched <br>
            2 - Right hand opened
        </td>
    </tr>
    <tr>
        <td>Pyro Hilichurl Shooter</td>
        <td>30006001</td>
        <td>100060010</td>
        <td>
            1 - Holding a weapon with two hands <br>
            2 - Arms dropped
        </td>
    </tr>
    <tr>
        <td>Wooden Shieldwall Mitachurl</td>
        <td>30006005</td>
        <td>100060050</td>
        <td>
            1 - Turned to side in a fighting stance <br>
            2 - Standing straight
        </td>
    </tr>
    <tr>
        <td>Blazing Axe Mitachurl</td>
        <td>30005002</td>
        <td>100050020</td>
        <td>
            1 - Standing straight <br>
            2 - Slightly crouched
        </td>
    </tr>
    <tr>
        <td>Ruin Grader</td>
        <td>30005011</td>
        <td>100050110</td>
        <td>
            1 - Standing straight <br>
            2 - Kneeling on right leg <br>
            3 - Kneeling on left leg
        </td>
    </tr>
    <tr>
        <td>Floating Hydro Fungus</td>
        <td>30006021</td>
        <td>100060210</td>
        <td>
            1 - On ground <br>
            2 - Floating
        </td>
    </tr>
    <tr>
        <td>Floating Hydro Fungus</td>
        <td>30006021</td>
        <td>100060211</td>
        <td>
            1 - Default <br>
            2 - Glowing <br>
            3 - Darkened
        </td>
    </tr>
    <tr>
        <td>Snow-Winged Goose</td>
        <td>30006025</td>
        <td>100060250</td>
        <td>
            1 - standing <br>
            2 - crouched or swimming
        </td>
    </tr>
    <tr>
        <td>Darkwing Goose</td>
        <td>30006026</td>
        <td>100060260</td>
        <td>
            1 - standing <br>
            2 - crouched or swimming
        </td>
    </tr>
  </tbody></table>

# Performance
This node took ~2 units to run on average.

# See Also
* [node:get_the_preset_status_value_of_the_complex_creation]
* [node:set_the_preset_status_value_of_the_complex_creation]

# Authors
* kokokokomi222
