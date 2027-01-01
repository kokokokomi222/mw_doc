# Summary
Rounds a floating point number to an integer.

# Input Parameters
* [input:Input] (Floating Point Numbers) - Value to round.
* [input:Rounding_Mode] (Enumeration) - One of `Round Up`, `Round Down`, `Round to Nearest`, or `Truncate`. See usage for detail.

# Output Values
* [output:Result] (Integer) - Rounded input value as integer.

# Usage
Use this node to round a floating point number to an integer.
This node provides four different rounding mode, described in the below table with examples.
<table><tbody>
<tr>
    <th>Rounding Mode</th>
    <th>Description</th>
    <th>1.3</th>
    <th>1.7</th>
    <th>-4.3</th>
    <th>-4.7</th>
</tr>
<tr>
    <td>Round Up</td>
    <td>Rounded up to the smallest integer that is greater than or equal to the input. Also known as the ceiling function.</td>
    <td>2</td>
    <td>2</td>
    <td>-4</td>
    <td>-4</td>
</tr>
<tr>
    <td>Round Down</td>
    <td>Rounded down to the largest integer that is less than or equal to the input. Also known as the floor function.</td>
    <td>1</td>
    <td>1</td>
    <td>-5</td>
    <td>-5</td>
</tr>
<tr>
    <td>Round to Nearest</td>
    <td>Rounded to the nearest integer. If the input is exactly 0.5 more than a non-negative integer, it rounds up (e.g. 1.5 → 2). If the input is exactly 0.5 less than a non-positive integer, it rounds down (e.g. -4.5 → -5).</td>
    <td>1</td>
    <td>2</td>
    <td>-4</td>
    <td>-5</td>
</tr>
<tr>
    <td>Truncate</td>
    <td>Rounded toward 0, rounding down positive numbers and rounding up negative numbers.</td>
    <td>1</td>
    <td>1</td>
    <td>-4</td>
    <td>-4</td>
</tr>
</tbody></table>

# Example
In this example, we want to get the number of digits of a positive integer.
First we convert the number to float,
then we evaluate the logarithm of that number in base 10.
After the number is rounded down and add 1,
we get the number of digits of the input number.
[image:logarithm_operation_example]

# Notes
* If the result overflows or underflows the 32-bit signed integer,
  this node returns `-2147483648`, the smallest 32-bit signed integer.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:data_type_conversion]

# Authors
* kokokokomi222
