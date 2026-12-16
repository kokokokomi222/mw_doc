# Summary
Gets the number of waypoints in a path.

# Input Parameters
* [input:Path_Index] (Integer) - ID of a path, as found in Path Management. e.g. `1073741825`

# Output Values
* [output:Number_of_Waypoints] (Integer) - Number of waypoints in the path.

# Usage
Path is a sequence of waypoints on the scene.
Path can be used by basic motion device component to follow along.
Path can also be used by creations for patrolling.
Paths are created and configured from Path Management.

Use this node get the number of waypoints of a path.
[node:get_specified_waypoint_info] can be used
to query the location and rotation of each waypoint.

# Example
In this example, we calculate the length of a path.
We get the number of waypoints in the path, say N, and iterate from 2 to N.
For loop value i, We get the locations of ith and i+1th waypoints of the path,
take the distance between the two points and add that result to the local variable.
After the loop is complete, we print the local variable value.
[image:get_specified_waypoint_info_example]

# Notes
* [input:Path_Index] is not an ID of a path, this node returns `0`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:get_specified_waypoint_info]

# Authors
* kokokokomi222