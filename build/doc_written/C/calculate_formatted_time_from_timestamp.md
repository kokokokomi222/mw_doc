# Summary
Converts a timestamp to the formatted time.

# Input Parameters
* [input:Timestamp] (Integer) - [https://en.wikipedia.org/wiki/Unix_time:Unix time], number of seconds since 00:00:00 UTC+0 on January 1, 1970.

# Output Values
* [output:Year] (Integer) - Year. Ranges from 1901 to 2038, inclusive of both ends.
* [output:Month] (Integer) - Month. Ranges from 1 to 12, inclusive of both ends.
* [output:Day] (Integer) - Day. Ranges from 1 to 31, inclusive of both ends.
* [output:Hour] (Integer) - Hour. Ranges from 0 to 23, inclusive of both ends.
* [output:Minute] (Integer) - Minute. Ranges from 0 to 59, inclusive of both ends.
* [output:Second] (Integer) - Second. Ranges from 0 to 59, inclusive of both ends.

# Usage
Use this node to convert a timestamp to a human-readable date/time values.
Timestamp may be obtained from [node:query_timestamp_utc0]
or [node:calculate_timestamp_from_formatted_time].

# Example
This example gets the current Unix time and print what day it is.
[image:query_timestamp_utc0_example]

# Notes
* The returned time is in UTC+0, so it will be incorrect for your server's timezone.
  Add correction by using [node:query_server_time_zone].
* Negative values for [input:Timestamp] are accepted by the node.
  It will count backward from January 1, 1970 to December 13, 1901.
* Unix time do not count leap seconds, so it will not output 60 for [output:Second].

# Performance
This node took ~3 units to run on average.

# See Also
* [node:query_timestamp_utc0]
* [node:query_server_time_zone]
* [node:calculate_day_of_the_week_from_timestamp]
* [node:calculate_timestamp_from_formatted_time]

# Authors
* kokokokomi222
