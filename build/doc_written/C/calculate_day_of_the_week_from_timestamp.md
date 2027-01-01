# Summary
Converts a timestamp to the day of the week.

# Input Parameters
* [input:Timestamp] (Integer) - [https://en.wikipedia.org/wiki/Unix_time:Unix time], number of seconds since 00:00:00 UTC+0 on January 1, 1970.

# Output Values
* [output:Day] (Integer) - Ranges from 1 to 7, 1 representing Monday. See usage below for detail.

# Usage
This node returns the day of the week, given a timestamp from
[node:query_timestamp_utc0] or [node:calculate_timestamp_from_formatted_time].

[output:Day] values are as follows:
<table><tbody>
<tr>
    <th>Output value</th>
    <th>Day of the week</th>
</tr>
<tr>
    <td>1</td>
    <td>Monday</td>
</tr>
<tr>
    <td>2</td>
    <td>Tuesday</td>
</tr>
<tr>
    <td>3</td>
    <td>Wednesday</td>
</tr>
<tr>
    <td>4</td>
    <td>Thursday</td>
</tr>
<tr>
    <td>5</td>
    <td>Friday</td>
</tr>
<tr>
    <td>6</td>
    <td>Saturday</td>
</tr>
<tr>
    <td>7</td>
    <td>Sunday</td>
</tr>
</tbody></table>

# Example
In this example, the node graph prints the current day of the week.
[image:calculate_day_of_the_week_from_timestamp_example]

# Notes
* The output was renamed from "Weekday" to "Day".
* Note that the output is for UTC+0,
  so you may have to account for timezone differences
  by adding/subtracting from the timestamp.
  Add correction by using [node:query_server_time_zone].

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:query_timestamp_utc0]
* [node:query_server_time_zone]
* [node:calculate_formatted_time_from_timestamp]
* [node:calculate_timestamp_from_formatted_time]

# Authors
* kokokokomi222
