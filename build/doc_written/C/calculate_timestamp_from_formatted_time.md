# Summary
Converts a formatted time to a timestamp.

# Input Parameters
* [input:Year] (Integer) - Year. Ranges from 1901 to 2038, inclusive of both ends.
* [input:Month] (Integer) - Month. Ranges from 1 to 12, inclusive of both ends.
* [input:Day] (Integer) - Day. Ranges from 1 to 31, inclusive of both ends.
* [input:Hour] (Integer) - Hour. Ranges from 0 to 23, inclusive of both ends.
* [input:Minute] (Integer) - Minute. Ranges from 0 to 59, inclusive of both ends.
* [input:Second] (Integer) - Second. Ranges from 0 to 59, inclusive of both ends.

# Output Values
* [output:Timestamp] (Integer) - [https://en.wikipedia.org/wiki/Unix_time:Unix time], number of seconds since 00:00:00 UTC+0 on January 1, 1970.

# Usage
Use this node to create a timestamp from human-readable date/time values.

# Example
In this example, we print the timestamp for 
2026-02-22T23:59:59Z
(23:59:59 on February 22nd, 2026 in UTC+0).
It outputs `1771804799`.
[image:calculate_timestamp_from_formatted_time_example]

# Notes
* If the timestamp overflows the signed 32-bit integer,
  this node raises "Timestamp exceeds the allowed range" error and returns `0`.
  December 14, 1901 to January 18, 2038 are safe and within the range.
* If [input:Month] is less than 1 or greater than 12,
  this node returns `0`.
* If [input:Day] is less than 1 or greater than 31,
  this node returns `0`.
* If [input:Day] results in a day that does not exist (such as April 31),
  this node returns `0`.
  This node accounts for the leap years:
  if [input:Month] is 2 and [input:Day] is 29,
  this node produces timestamp only for years that are leap years
  and returns `0` for non-leap years.
* If [input:Hour] is less than 0 or greater than 23,
  this node returns `0`.
* If [input:Minute] is less than 0 or greater than 59,
  this node returns `0`.
* If [input:Second] is less than 0 or greater than 59,
  this node returns `0`.
  Even if there is a leap second present at the given time,
  [input:Second] cannot be 60.
* The input time is in UTC+0, so it will be incorrect for your server's timezone.
  Add correction by using [node:query_server_time_zone].

# Performance
This node took ~3 units to run on average.

# See Also
* [node:query_timestamp_utc0]
* [node:query_server_time_zone]
* [node:calculate_day_of_the_week_from_timestamp]
* [node:calculate_formatted_time_from_timestamp]

# Authors
* kokokokomi222
