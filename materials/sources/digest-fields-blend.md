# Digest: building reports - fields, calculated fields, charts, controls, parameters, blending

Source set: official Data Studio (formerly Looker Studio, renamed April 2026) help pages, markdown exports in this folder.
URL pattern: https://docs.cloud.google.com/data-studio/<slug>. Read date: 2026-12-13. No web fetch; every quote below is copied from the local `<slug>.txt` file named after it.
Tier tags: [FREE] = page describes it with no Pro gate; [PRO ONLY] = page says it is a Data Studio Pro feature; [NOT STATED] = page is silent on tier. Only two pages in this set mention Pro at all: `create-alerts-on-a-chart` and `report-settings`. Everything else in this set carries no tier statement, so it is [NOT STATED] on paper; treat it as part of the standard product unless another page says otherwise.

---

## 1. Full function list (85 functions)

Source: `function-list`. The page filter offers seven types: "Narrow by type ... Aggregation Arithmetic Conditional Date Geo Miscellaneous Text" (function-list).
Counts by category, from the table: Aggregation 11, Arithmetic 16, Conditional 6, Date 27, Geo 5, Miscellaneous 4, Text 16 = 85.
Aggregation functions (11): `APPROX_COUNT_DISTINCT`, `AVG`, `COUNT`, `COUNT_DISTINCT`, `MAX`, `MEDIAN`, `MIN`, `PERCENTILE`, `STDDEV`, `SUM`, `VARIANCE`.
Notes on exact spelling: names are copied from the page. Four entries carry a trailing space in the source (`ENDS_WITH `, `LEFT_TEXT `, `RIGHT_TEXT `, `STARTS_WITH `), trimmed here. `NARY_MAX` / `NARY_MIN` are typed Arithmetic, not Aggregation. `DAY` syntax is printed as `Day(date_expression)` in the source. `TOCITY` is the only row without a "Learn more" link. Looker connector caveat: "For a list of the functions that the Looker connector supports for calculated fields, see the Overview of Looker connector requirements, limits, and feature support" (function-list) - not in this source set.

| # | Function (exact) | Category | Aggregation fn? | Syntax (as listed) | Official one-line description |
|---|---|---|---|---|---|
| 1 | `ABS` | Arithmetic | no | `ABS(X)` | Returns the absolute value of number. |
| 2 | `ACOS` | Arithmetic | no | `ACOS(X)` | Returns the inverse of the cosine of X. |
| 3 | `APPROX_COUNT_DISTINCT` | Aggregation | YES | `APPROX_COUNT_DISTINCT(X)` | Returns the approximate number of unique values of X. |
| 4 | `ASIN` | Arithmetic | no | `ASIN(X)` | Returns the inverse of the sine of X. |
| 5 | `ATAN` | Arithmetic | no | `ATAN(X)` | Returns the inverse of the tangent of X. |
| 6 | `AVG` | Aggregation | YES | `AVG(X)` | Returns the average of all values of X. |
| 7 | `CASE (Simple)` | Conditional | no | `CASE input_expression WHEN expression_to_match THEN result [WHEN expression_to_match THEN result] [...] [ELSE result] END` | Compares `input_expression` to `expression_to_match` of each successive WHEN clause and returns the first `result` where this comparison returns true. |
| 8 | `CASE` | Conditional | no | `CASE WHEN condition THEN result [WHEN condition THEN result] [...] [ELSE else_result] END` | Evaluates the `condition` of each successive WHEN clause and returns the first `result` where the `condition` is true; any remaining WHEN and ELSE clauses are not evaluated. If all conditions are false or NULL, returns `else_result` if present; if not present, returns NULL. |
| 9 | `CAST` | Miscellaneous | no | `CAST(field_expression AS TYPE)` | Cast field or expression into TYPE. Aggregated fields are not allowed inside CAST.`TYPE` can be `NUMBER`, `TEXT`, or `DATETIME`. |
| 10 | `CEIL` | Arithmetic | no | `CEIL(X)` | Returns the nearest integer greater than X. For example, if the value of X is v, CEIL(X) is greater than or equal to v. |
| 11 | `COALESCE` | Conditional | no | `COALESCE(field_expression[,field_expression, ...])` | Returns the first non-missing value found in a list of fields. |
| 12 | `CONCAT` | Text | no | `CONCAT(X, Y)` | Returns a text that is the concatenation of *X* and *Y* . |
| 13 | `CONTAINS_TEXT` | Text | no | `CONTAINS_TEXT(X, text)` | Returns true if *X* contains text, otherwise returns false. Case-sensitive. |
| 14 | `COS` | Arithmetic | no | `COS(X)` | Returns the cosine of X. |
| 15 | `COUNT` | Aggregation | YES | `COUNT(X)` | Returns the number of values of X. |
| 16 | `COUNT_DISTINCT` | Aggregation | YES | `COUNT_DISTINCT(X)` | Returns the number of unique values of X. |
| 17 | `CURRENT_DATE` | Date | no | `CURRENT_DATE([time_zone])` | Returns the current date as of the specified or default timezone. |
| 18 | `CURRENT_DATETIME` | Date | no | `CURRENT_DATETIME([time_zone])` | Returns the current date and time as of the specified or default timezone. |
| 19 | `DATE` | Date | no | `DATE(year, month, day)` | Constructs a Date field or value from numbers or from a Date \& Time field or expression. |
| 20 | `DATE_DIFF` | Date | no | `DATE_DIFF(X, Y)` | Returns the difference in days between X and Y (X - Y). |
| 21 | `DATE_FROM_UNIX_DATE` | Date | no | `DATE_FROM_UNIX_DATE(integer)` | Interprets an integer as the number of days since 1970-01-01. |
| 22 | `DATETIME` | Date | no | `DATETIME(year, month, day, hour, minute, second)` | Constructs a Date \& Time field or value from numbers. |
| 23 | `DATETIME_ADD` | Date | no | `DATETIME_ADD(datetime_expression, INTERVAL integer part)` | Adds a specified time interval to a date. |
| 24 | `DATETIME_DIFF` | Date | no | `DATETIME_DIFF(date_expression, date_expression, part)` | Returns the number of part boundaries between two dates. |
| 25 | `DATETIME_SUB` | Date | no | `DATETIME_SUB(datetime_expression, INTERVAL integer part)` | Subtracts a specified time interval from a date. |
| 26 | `DATETIME_TRUNC` | Date | no | `DATETIME_TRUNC(date_expression, part)` | Truncates a date to the specified granularity. |
| 27 | `DAY` | Date | no | `Day(date_expression)` | Returns the day of a Date or Date \& Time. |
| 28 | `ENDS_WITH` | Text | no | `ENDS_WITH(X, text)` | Returns true if *X* ends with text, otherwise returns false. Case-sensitive. |
| 29 | `EXTRACT` | Date | no | `EXTRACT(part FROM date_expression)` | Returns part of a Date or Date \& Time. |
| 30 | `FLOOR` | Arithmetic | no | `FLOOR(X)` | Returns the nearest integer less than X. For example, if the value X is v, FLOOR(X) is equal to or less than v. |
| 31 | `FORMAT_DATETIME` | Date | no | `FORMAT_DATETIME(format_string, datetime_expression)` | Returns a formatted date string. |
| 32 | `HOUR` | Date | no | `HOUR(datetime_expression)` | Returns the hour of a date and time. |
| 33 | `HYPERLINK` | Miscellaneous | no | `HYPERLINK(URL, link label)` | Returns a hyperlink to the URL, labeled with the link label. |
| 34 | `IF` | Conditional | no | `IF(condition, true_result, false_result)` | If `condition` is true, returns `true_result`, else returns `false_result`. `false_result` is not evaluated if `condition` is true. `true_result` is not evaluated if `condition` is false or NULL. |
| 35 | `IFNULL` | Conditional | no | `IFNULL(input_expression, null_result)` | Returns a result if the input is null, otherwise, returns the input. |
| 36 | `IMAGE` | Miscellaneous | no | `IMAGE(Image URL, [Alternative Text])` | Creates Image fields in your data source |
| 37 | `LEFT_TEXT` | Text | no | `LEFT_TEXT(X, length)` | Returns a number of characters from the beginning of *X* . The number of characters is specified by *length* . |
| 38 | `LENGTH` | Text | no | `LENGTH(X)` | Returns the number of characters in *X* . |
| 39 | `LOG` | Arithmetic | no | `LOG(X)` | Returns the base-*e* or base-2 logarithm of X, depending on the connector being used. |
| 40 | `LOG10` | Arithmetic | no | `LOG10(X)` | Returns the logarithm to base 10 of X. |
| 41 | `LOWER` | Text | no | `LOWER(X)` | Converts *X* to lowercase. |
| 42 | `MAX` | Aggregation | YES | `MAX(X)` | Returns the maximum value of X. |
| 43 | `MEDIAN` | Aggregation | YES | `MEDIAN(X)` | Returns the median of all values of X. |
| 44 | `MIN` | Aggregation | YES | `MIN(X)` | Returns the minimum value of X. |
| 45 | `MINUTE` | Date | no | `MINUTE(datetime_expression)` | Returns the minutes component of a given date and time. |
| 46 | `MONTH` | Date | no | `MONTH(date_expression)` | Returns the month from a Date \& Time value. |
| 47 | `NARY_MAX` | Arithmetic | no | `NARY_MAX(X, Y [,Z]*)` | Returns the maximum value of X, Y, \[,Z\]\*. All input arguments must be of the same type: all numbers. At least one input argument must be a field or an expression containing a field. |
| 48 | `NARY_MIN` | Arithmetic | no | `NARY_MIN(X, Y [,Z]*)` | Returns the minimum value of X, Y, \[,Z\]\*. All input arguments must be of the same type, all numbers. At least one input argument must be a field or an expression containing a field. |
| 49 | `NATIVE_DIMENSION` | Miscellaneous | no | `NATIVE_DIMENSION("JSON_VALUE('{"name": "Dana"}', '$.name')","STRING")` | Returns the result of a SQL expression as evaluated by the underlying dataset. The expression cannot include any aggregations. |
| 50 | `NULLIF` | Conditional | no | `NULLIF(input_expression, expression_to_match)` | Returns null if the input matches an expression, otherwise returns the input. |
| 51 | `PARSE_DATE` | Date | no | `PARSE_DATE(format_string, text)` | Converts text to a date. |
| 52 | `PARSE_DATETIME` | Date | no | `PARSE_DATETIME(format_string, text)` | Converts text to a date with time. |
| 53 | `PERCENTILE` | Aggregation | YES | `PERCENTILE(X,N)` | Returns the percentile rank N of field X. |
| 54 | `POWER` | Arithmetic | no | `POWER(X, Y)` | Returns result of raising X to the power Y. |
| 55 | `QUARTER` | Date | no | `QUARTER(date_expression)` | Returns the quarter of the year for a given date. |
| 56 | `REGEXP_CONTAINS` | Text | no | `REGEXP_CONTAINS(X, regular_expression)` | Returns true if *X* contains the regular expression pattern, otherwise returns false. |
| 57 | `REGEXP_EXTRACT` | Text | no | `REGEXP_EXTRACT(X, regular_expression)` | Returns first matching substring in *X* which matches the regular expression pattern. |
| 58 | `REGEXP_MATCH` | Text | no | `REGEXP_MATCH(X, regular_expression)` | Returns true if *X* matches the regular expression pattern, otherwise returns false. |
| 59 | `REGEXP_REPLACE` | Text | no | `REGEXP_REPLACE(X, regular_expression, replacement)` | Replaces all occurrences of text which matches the regular expression pattern in *X* with the *replacement* string. |
| 60 | `REPLACE` | Text | no | `REPLACE(X, Y, Z)` | Returns a copy of *X* with all occurrences of *Y* in *X* replaced by *Z* . |
| 61 | `RIGHT_TEXT` | Text | no | `RIGHT_TEXT(X, length)` | Returns a number of characters from the end of *X* . The number of characters is specified by *length* . |
| 62 | `ROUND` | Arithmetic | no | `ROUND(X, Y)` | Returns X rounded to Y precision digits. |
| 63 | `SECOND` | Date | no | `SECOND(datetime_expression)` | Returns the seconds component of a given date and time. |
| 64 | `SIN` | Arithmetic | no | `SIN(X)` | Returns the sine of X. |
| 65 | `SQRT` | Arithmetic | no | `SQRT(X)` | Returns the square root of X. Note that X must be non-negative. |
| 66 | `STARTS_WITH` | Text | no | `STARTS_WITH(X, text)` | Returns true if *X* starts with text. Otherwise, returns false. Case-sensitive. |
| 67 | `STDDEV` | Aggregation | YES | `STDDEV(X)` | Returns the standard deviation of X. |
| 68 | `SUBSTR` | Text | no | `SUBSTR(X, start index, length)` | Returns a text that is a substring of *X* . The substring begins at *start index* and is *length* characters long. |
| 69 | `SUM` | Aggregation | YES | `SUM(X)` | Returns the sum of all values of X. |
| 70 | `TAN` | Arithmetic | no | `TAN(X)` | Returns the tangent of X. |
| 71 | `TOCITY` | Geo | no | `TOCITY(X [,Input Format])` | Returns the city name for X. |
| 72 | `TOCONTINENT` | Geo | no | `TOCONTINENT(X [,Input Format])` | Returns the continent name for X. |
| 73 | `TOCOUNTRY` | Geo | no | `TOCOUNTRY(X [,Input Format])` | Returns the country name for X. |
| 74 | `TODATE` | Date | no | `TODATE(X, Input Format, Output Format)` | Returns a formatted compatibility mode Date. |
| 75 | `TODAY` | Date | no | `TODAY([time_zone])` | Returns the current date as of the specified or default timezone. |
| 76 | `TOREGION` | Geo | no | `TOREGION(X [,Input Format])` | Returns the region name for X. |
| 77 | `TOSUBCONTINENT` | Geo | no | `TOSUBCONTINENT(X [,Input Format])` | Returns the sub-continent name for X. |
| 78 | `TRIM` | Text | no | `TRIM(X)` | Returns *X* with leading and trailing spaces removed. |
| 79 | `UNIX_DATE` | Date | no | `UNIX_DATE(date_expression)` | Returns the number of days since 1970-01-01. |
| 80 | `UPPER` | Text | no | `UPPER(X)` | Converts *X* to uppercase. |
| 81 | `VARIANCE` | Aggregation | YES | `VARIANCE(X)` | Returns the variance of X. |
| 82 | `WEEK` | Date | no | `WEEK(Date)` | Returns the week number for a given date. |
| 83 | `WEEKDAY` | Date | no | `WEEKDAY(Date)` | Returns a number representing the day of the week for a given date. |
| 84 | `YEAR` | Date | no | `YEAR(Date)` | Returns the year of a given date. |
| 85 | `YEARWEEK` | Date | no | `YEARWEEK(Date)` | Returns the year and week number of a given date. |

### Per-function details from the dedicated pages

- `SUM`: "`X` cannot be an aggregated field or the result of an aggregation function." Example: "`SUM(Quantity Sold)` | - 95 - 100 - 92 | 287" (sum).
- `COUNT`: "`COUNT` returns the total number of items in that field or expression, including duplicates." and "a formula such as `COUNT(SUM(x))` will produce an error." (count)
- `COUNT_DISTINCT`: "You can't apply this function to metrics, including fields with an **Aggregation** type of **Auto**" ; BigQuery tip: "To avoid possibly incurring higher query costs when using BigQuery data sources, consider using `APPROX_COUNT_DISTINCT`." ; pushdown warning: "the results can vary depending on how that system implements distinct counting." (countdistinct)
- `AVG`: "You can't apply this function to a pre-aggregated field (Aggregation equals `Auto`), or to an expression which is the result of another aggregation function." Example "`AVG(Latency)` | - 0.02 - 0.07 - 0.09 | 0.06" (avg)
- `DATETIME_TRUNC`: parts MICROSECOND, MILLISECOND, SECOND, MINUTE, HOUR (Date & Time only), DAY, WEEK ("This date part begins on Sunday."), ISOWEEK ("ISO weeks begin on Monday."), MONTH, QUARTER, YEAR, ISOYEAR. "Return data type ... Date \& Time". "This function is not available for compatibility mode date types." Example "`DATETIME_TRUNC(DATE '2008-12-25', MONTH)` | 2008-12-01 00:00:00" (datetimetrunc)
- `DATE_DIFF`: "This function supports only compatibility mode dates. We recommend upgrading any older date fields in your data sources to the new Date or Date \& Time types and using the DATETIME_DIFF function instead." ; "`DATE_DIFF` calculates `X` - `Y`." Example Sep 28 2019 minus Sep 10 2019 = 18 (datediff)
- `PARSE_DATE`: "Return data type ... Date" ; "Any unspecified field is initialized from 1970-01-01." Example "`PARSE_DATE("%m/%d/%y", DateText)` | `12/25/08` | 2008-12-25" (parsedate)
- `TODATE`: "This function only supports compatibility mode dates." ; syntax "`TODATE(field_expression, input_date_format, output_date_format)`" ; "`TODATE` returns compatibility mode Date data types." (todate)
- `NULLIF`: "If the two are equal, `NULLIF` returns null, otherwise it returns the `input_expression`." Example `NULLIF(Discount, -1)` then `AVG(Discount With Nulls)` (nullif)
- `IFNULL`: "The value to return if `input_expression` is null." Example "`IFNULL(MetricA, 0) + IFNULL(MetricB, 0)`" (ifnull)
- `COALESCE`: "All `field_expressions` must be of the same type." Example `COALESCE(Heat1, Heat2, Heat3)` gives Racer X 38.22, Racer Y 41.33, Racer Z 39.27 (coalesce)

---

## 2. Dimensions, metrics, aggregation, field types

- Dimension: "A set of values by which you can group your data." ... "Dimensions also include unaggregated numbers, such as price or a street number." (dimension)
- Metric: "A specific aggregation applied to a set of values." ... "The metric itself has no defined set of values, so you can't group by a metric as you can with a dimension." (metric)
- Aggregation methods, exactly as listed: `Average`, `Count`, `Count Distinct`, `Max`, `Min`, `Sum`, `Auto`, `None` (aggregation).
- Auto: "`Auto` is applied by Data Studio and can't be changed." (aggregation)
- Default aggregation: "`None` is applied to dimensions and unaggregated metrics. You can change this for metrics in the data source and report. If left as None in the data source, the default aggregation in reports is`Sum`." (aggregation) [typo "is`Sum`" is in the source]
- Explicit aggregation sets Auto: "When you explicitly specify the aggregation method, the field's default aggregation is set to `Auto`." (about-calculated-fields)
- Field types, exactly as named in the table (12): **Number**, **Percent**, **Duration**, **Currency**, **Text**, **Date \& Time**, **Boolean**, **Geo**, **URL**, **Hyperlink**, **Image**, **Image Link** (data-types). There is NO separate "Date" row in the data-types table. The page says Date & Time covers "An actual calendar date, a calendar date with time, or an abstract date or time index." (data-types). Other pages do speak of "Date" vs "Date \& Time" as distinct types: `PARSE_DATE` returns "Date" (parsedate) and DATETIME_TRUNC accepts "a Date or a Date \& Time field or expression" (datetimetrunc).
- Currency trap: "Changing the currency type doesn't convert to the new type or change the decimal and comma placement. It simply applies the specified currency symbol to the metric value." (data-types)
- Duration: "An integer representing a length of time in seconds." (data-types)
- Boolean from CASE: "you can create a **Boolean** data type field by using a calculated field with a ` CASE ` statement" (data-types)

---

## 3. Calculated fields

### Data source vs chart-specific

| | Data source calculated field | Chart-specific calculated field |
|---|---|---|
| Who can create | "Data source editors" | "Report editors" |
| Works on blended data | "No" | "Yes" |
| Include other calculated fields | "Yes" | "No" |
| Where usable | "Any report based on the data source" | "Only the specific chart in which it was created" |
(all cells quoted from the summary table in about-calculated-fields)

- Data source limits: "You can't use a data source calculated field with blended data." ; "You must have edit rights to the data source to create or edit calculated fields there." ; "You cannot apply custom value formatting when you create or edit a calculated field in a data source." (about-calculated-fields)
- Chart-specific limits: "You can't reference other chart-specific calculated fields in your formula, even if those fields are defined in the same chart." ; "To be able to create chart-specific calculated fields, you must be an editor of the report." ; "Field Editing in Reports must be enabled in the data source." (about-calculated-fields)
- Where created: data source editor or report via "**ADD A FIELD**" / "**Add a field**" then "Add calculated field"; chart-specific via "In the **Setup** tab of the **Properties** panel, click **+ Add dimension** or **+** **Add metric**" then "**+** **ADD FIELD**" (add-edit-and-troubleshoot-calculated-fields).
- Reuse: "You can't directly reuse chart-specific calculated field ... However, you can copy a chart containing chart-specific calculated fields." (add-edit-and-troubleshoot-calculated-fields)
- Field name: "The field name must be unique." and "You can't use a reserved keyword as the field name." (add-edit-and-troubleshoot-calculated-fields)
- Numeric limit on number of calculated fields: NOT STATED.
- Tier: [NOT STATED].

### CASE (searched)

Syntax (case-searched):
```
    CASE
        WHEN condition THEN result
        [WHEN condition THEN result]
        [...]
        [ELSE else_result]
    END
```
Official example (case-searched):
```
    CASE
        WHEN Country IN ("USA","Canada","Mexico") THEN "North America"
        WHEN Country IN ("England","France") THEN "Europe"
        ELSE "Other"
    END
```
- "If a `CASE` statement has no `ELSE` clause, and none of the `WHEN` clauses are true, the `CASE` statement returns `NULL`." (case-searched)
- "A `CASE` statement can have only one `ELSE` clause." (case-searched)
- "All of the `THEN` clauses in a `CASE` statement must return the same data type." (case-searched)
- Nesting is allowed: "You can nest `CASE` statements to create more complex branching logic" (case-searched)
- Parameter switch example (`CASE WHEN Breakdown = "Product Category" THEN Product Category WHEN Breakdown = "Store" THEN Store END`): "You can use this technique to let users switch the breakdown dimension used by a chart." (case-searched)

### CASE (simple)

Syntax (case-simple):
```
    CASE input_expression
        WHEN expression_to_match THEN result
        [WHEN expression_to_match THEN result]
        [...]
        [ELSE else_result]
    END
```
Official example (case-simple):
```
    CASE Payment Type
        WHEN "CC" THEN "Credit Card"
        WHEN "DC" THEN "Debit Card"
        WHEN "GC" THEN "Gift Card"
        WHEN "CA" THEN "Cash"
        ELSE "Other"
    END
```
- Difference: "Searched `CASE` statements allow you to use more sophisticated logic, while simple `CASE` statements are simpler to construct." (case-simple)

### IF

- Syntax: "`IF( condition, true_result, false_result )`" (if)
- Example: "`IF(Actual > Forecast, Bonus *1.2, Bonus)`" (if)
- Limit: "`IF` is limited to returning only one of two possible results" (if)

### Ratio of aggregates

- Recommended form: "`SUM(Profit) / SUM(Revenue)`" to "display your total profit margin in a scorecard" (about-calculated-fields).
- Why: the grand total of a row-level ratio is wrong. "All the rows of *Clicks/Impressions* have correct information except the summary row, which shows the sum of the ratio column `SUM(Clicks / Impressions)`." 0.15 + 0.16 + 0.1 = 0.41; "The correct result is **900 / 6500 = 0.14.** You can do this by calculating the ratio column values using the formula `SUM(Clicks) / SUM(Impressions)`." (use-blending-to-reaggregate-data)
- Unaggregated product: "If you create this field in the data source, the result is an unaggregated numeric dimension. Using this in a chart uses the default aggregation of Sum and calculates the total per row of your data." (about-calculated-fields, about `Price * Quantity Sold`)

### "Unable to aggregate ratio metrics" error

- Message: "**Unable to aggregate ratio metrics in the request. Please select another metric.**" (what-does-the-unable-to-aggregate-ratio-metrics-error-mean)
- Meaning: "This error means that you've asked Data Studio to do something with an already aggregated ratio metric that it can't do. For example, you've applied a filter based on a calculated field to a chart that contains a ratio metric." (same)
- Fix: "select a non-ratio field in the chart (for example, use **Impressions** instead of **CTR**), or remove or change the filter." (same)
- Root cause: "Google Ads ratio metrics are computed before Data Studio requests them. Data Studio has no way to access the raw data and recompute the new ratios" (same). Worked example: filter on concatenated `CONCAT(Campaign, " : ", Click Type)` breaks a CTR table; filtering on the plain **Click Type** field works.
- Related error: "Re-aggregating metrics is not supported." e.g. "the formula SUM( *Sessions* ) will produce an error." (add-edit-and-troubleshoot-calculated-fields)

### Mixing aggregated and non-aggregated fields

- "**An expression can have either metrics or dimensions, but not both.** You can't mix dimensions and metrics in function arguments." (add-edit-and-troubleshoot-calculated-fields)
- "**Metric expressions and aggregations are not allowed in this expression.** You're creating a new chart-specific calculated dimension, but the result of the formula you've provided would create a metric." Fix: "Try creating the new field as a metric instead." (same)
- CAST: "Aggregated fields are not allowed inside CAST." (function-list)
- Filters: "Because of the way metrics and dimensions are aggregated, they cannot be mixed in an OR clause." (about-filter-properties)

### NULL handling

- "When a calculated field applies an arithmetic, comparison, or string operator---such as `+`, `-`, `*`, or `/`---to an operand that evaluates to `NULL`, the expression returns `NULL` instead of treating the `NULL` operand as `0`." (about-calculated-fields)
- "Changing **Missing data** affects only how final `NULL` results appear in the chart; it doesn't convert `NULL` operands to `0`" (about-calculated-fields)

### Data type of a calculated field

- "Formulas that use arithmetic or aggregation functions, such as `SUM`, `COUNT`, or `MAX`, create **Number** type fields." (about-calculated-fields)

---

## 4. Parameters

- Three uses: "You can use parameters in calculated fields to display results that are based on user input." / "You can pass parameters back to the custom SQL query in a BigQuery data source." / "You can pass parameters back to a community connector." (parameters)
- Data types: "parameters can store text, numbers, or Boolean (true/false) values." (parameters) - so three types: Text, Number, Boolean.
- Permitted values: "**Permitted values** : specifies the values that can be input by the user." Options on the page: "Any value" (tutorial step), "To specify a list of values ... enter the acceptable value, along with an optional display name", and "To specify a range of permitted values, enter the minimum and maximum values for the range." (parameters)
- Default value: "**Default value** : specify a starting value for the parameter." (parameters)
- Where created: "A data source" and "The BigQuery Connector" (parameters). "Parameters that are added at the report level are also added into the data source automatically" (parameters).
- Appearance: "Parameters appear as purple fields." (parameters)
- BigQuery standard parameters: "pass the report's start and end date, and the user's email address, if available. You can also pass custom parameters." (parameters)
- How viewers change them: "Use a control to get input from users" - "add that parameter to a control's **Control field** property" (parameters). Input box example: "The Input box control lets you type in parameter values directly. Other types of controls let you select from a list, use a slider, or toggle Boolean values with a checkbox." (parameters)
- Via URL: "Parameters in your reports are **not editable** via the report URL by default." Enable under "**Resource \> Manage variables (parameters)**" and the "**Allow to be modified in report URL**" column (parameters). Values passed "as URL encoded JSON strings appended to report URL using the "params" query parameter." (parameters)
- Inheritance, lowest to highest: "1. Data source (default) 2. Report 3. Page 4. Group 5. Individual chart or control" (parameters)
- Parameter controls single value only: "Parameter controls only support selecting a single default value." and "Note that parameter controls only support selecting single values." (drop-down-list-and-fixed-size-list-control)
- String interpretation trap: "Parameter values will be interpreted as strings, even if the parameter type is another data type." (drop-down-list-and-fixed-size-list-control)
- Parameter ID trap: "Changing the Parameter ID will break components and calculated fields that include the parameter." (parameters)
- Hiding: "Hiding a parameter removes it from the list of fields in the **Data** panel, and will break any components that use it. If the parameter is used in a calculated field, the formula uses the parameter's default value." (parameters)
- In a chart: "If you use a numeric parameter as a metric, its value is aggregated." (parameters)
- Security: "Editors of your reports and data sources can access any data that is controlled by parameters." (parameters)
- Numeric limits (max parameters, max list items): NOT STATED. Tier: [NOT STATED].

---

## 5. Controls and filters

### Control types (about-controls)
Drop-down and fixed-size lists; Input boxes; Advanced filters; Sliders; Checkboxes; Preset filters; Date range controls; Data controls; Dimension controls; Buttons. ("Data Studio supports the following types of controls" - about-controls.) Tier for all: [NOT STATED].

- Filter vs control: "To filter data *before* viewers see it, use a filter property instead of a control." (about-controls)
- "Filters are applied at the data source level, not the chart level." ; "Filters are based on field ID, not display name." ; "Filters also apply to other controls, not just charts." ; "Filters are generally case-sensitive, but this can vary by connector." (about-controls)
- Hidden fields: "Filters aren't applied to fields that are hidden in the data source." (about-controls)
- Across sources: flexible-schema sources (Google Sheets, BigQuery) or mixed types: "**No** (Requires unifying IDs)" automatic filtering (about-controls table).
- Case-insensitive regex: "prepend the expression with `(?i)`" (about-controls)

### Scope: report vs page vs chart
- Default scope of a control on a page: "A date range control governs all the charts on the page." (date-range-control)
- Report level: "**Arrange \> Make Report-level**" - "Filters or parameters set on one page will carry over to all the pages in the report." (add-edit-controls)
- Limit to specific charts: "group the components with the control" (add-edit-controls); date range: "By grouping a date range control with a chart that limits the date range control to that chart." (date-range-control)

### Date range control
- Default: "When you first add a date range control to your report, it uses the default date range provided by the data source ... the Google Analytics connector defaults to last 28 days, whereas the Google Sheets connector defaults to providing all the data contained in the sheet." (date-range-control). Properties: "set the default date range or leave it set to **Auto date range**." (date-range-control)
- Auto per connector: "Some connectors, for example, Google Sheets and BigQuery, provide the entire range of dates contained in the underlying dataset. ... the Ads, Analytics, and YouTube connectors provide the last 28 days by default." (set-report-date-ranges)
- Requirement: "at least one of the data sources attached to the report must have a date dimension. Date range controls only affect charts built on data sources that have a date dimension." (date-range-control)
- Multiple dates: "the date range control affects only the field that you specify as the **Date Range Dimension** for that chart." (date-range-control)
- Override: "By setting a date range property for an individual chart to override the date range control" (date-range-control)
- Weeks: "Data Studio defaults to starting the weekly rolling window on Sunday." (set-report-date-ranges)
- Comparison: "While viewers and editors can use a **Date range control** to set the current period for a chart, only report editors can set the comparison date range." (set-report-date-ranges)
- Date range dimension: "must contain a complete date with year, month, and day." ; "For some data source types, such as Google Ads and Google Analytics, the date range dimension is set automatically and cannot be changed." (set-report-date-ranges)
- Advanced example "Last 30 days from today": Start Today Minus 29 Days, End Today Minus 0 Days (set-report-date-ranges).

### Drop-down / fixed-size list
- "Show top ... If the number of items available exceeds this limit, remaining items are grouped into "All others."" (drop-down-list-and-fixed-size-list-control)
- Metric: "You can use this to sort the list, however, you can't filter based on the metric value." (same)
- "Allow Select all ... This option is only displayed if the Single-select option is enabled. If this option is disabled, you must define a default selected value." (same)

### Cross-filtering
- What: "Cross-filtering lets you interact with one chart and apply that interaction as a filter to other charts in the report." Two ways: "Click one or more dimension values in the chart." / "Select an area by clicking and dragging your mouse across a time series, line chart, or area chart." (chart-cross-filtering)
- Behaves like a control: "Brushing a time series acts in the same way as a date range control." ; "Cross-filtering can be restricted to groups, just like other controls." (chart-cross-filtering)
- Default: "Cross-filtering is turned on for most connector types by default. However, to improve performance, Ads-related connectors have cross-filtering turned off." (chart-cross-filtering)
- Enable: DATA properties panel bottom, "In the **Chart** **interactions** section, click **Cross-filtering**." per chart (chart-cross-filtering)
- Limits: "Cross-filtering isn't available in scorecards or bullet charts." ; "You can't cross filter by the "Others" category." (chart-cross-filtering)

### Filter properties
- Types: "**Include filters** retrieve only the records that *match* the conditions." / "**Exclude filters** retrieve only the records that *don't* *match* the conditions." (about-filter-properties)
- "filters don't transform your data in any way. They only reduce the amount of data that is displayed in the report." (about-filter-properties)
- Clauses: "Multiple clauses can be joined with "OR" logic ... "AND" logic ... or both." ; "You can apply filters to dimensions or metrics, or both." (about-filter-properties)
- Where: Charts, Filter controls, The Filter Bar, Groups, Pages, Reports (about-filter-properties).
- Inheritance: "**Report level \> page level \> group level \> chart/control level**" (about-filter-properties)
- Viewers: "Viewers can't change saved filter properties directly, though they can apply temporary quick filters in the filter bar when it's enabled." (about-filter-properties)
- Multiple filters: "each filter is treated like an AND clause." (about-filter-properties)
- Limits: "Report-level filters only apply to components that use the default data source." ; "A single component can have a maximum of 75 filter clauses." ; "A single filter can have a maximum of 10 OR clauses." ; "If you change a field in a data source from a metric to dimension or from a dimension to a metric, any filters that use that field are disabled." (about-filter-properties)
- Report filter in settings: "All components that share the same (or similar) data source are affected by the filter." (report-settings)

---

## 6. Blending

- Max sources: "You can blend up to five distinct data sources." (how-blends-work) ; "You can include up to five tables in a blend." (how-blends-work) ; "**Table limit**: A blend can have up to five tables." (create-edit-and-manage-blends) ; auto-blend: "You can blend up to five charts." (create-edit-and-manage-blends)
- Join operators: "Data Studio supports five join operators and the union operator" (how-blends-work):
  - "**Inner join**: Returns only matching rows from the left and right tables."
  - "**Left outer join**: Returns matching rows from the right table, plus non-matching rows from the left tables."
  - "**Right outer join**: Returns matching rows from the left tables, plus non-matching rows from the right table."
  - "**Full outer join**: Returns all rows from the left tables and the right table, whether they match or not."
  - "**Cross join**: Returns every possible combination of rows from the left and right tables."
  - "**Union**: Appends rows from the right table to the left table, stacking them vertically and removing duplicate rows."
- No mixing: "A blend must contain either all joins or all unions. You cannot mix joins and unions within the same blend." (create-edit-and-manage-blends)
- Union pairing: "both tables must include the same number of dimensions and metrics, and every field must be paired with a corresponding field of a matching data type" (create-edit-and-manage-blends)
- Join conditions: "For joins, Data Studio only supports equality between the fields in the merge condition. For example, you can create a condition for Field A = Field B, but not Field A ≠ Field B, Field A \> Field B, or Field A \< Field B." (how-blends-work). Names may differ: "The fields don't have to share the same name across tables as long as their data matches." (how-blends-work). "The cross join operator doesn't use a merge condition." (create-edit-and-manage-blends)
- Join condition limit: "each join configuration can include a maximum of 10 dimensions in its join condition." (blending-tips-and-advanced-concepts)
- Default operator: auto-blend "automatically creates a merge configuration between each table using the **Left outer** join operator." (blending-tips-and-advanced-concepts). The join-key glossary still describes only left outer: "In SQL terminology, this is known as a left outer join." (join-key)
- Evaluation order: "Data Studio evaluates merge configurations in order from left to right. The result of each merge feeds into the next merge on the right." (blending-tips-and-advanced-concepts)
- How blends aggregate (pre-aggregation, quote exactly): "Before merging, Data Studio groups and aggregates rows in each table based on its dimensions. If your dimensions don't include a unique identifier for each record, identical rows collapse during this pre-grouping phase." (how-blends-work). And: "The data for each table in a blend is grouped and aggregated based on the dimensions that you include in the table before that data is merged into the final blend." (blending-tips-and-advanced-concepts)
- Fewer rows than SQL: "This collapsing can result in a lower row count than you might get from running a SQL join query directly on the same data" ; fix: "add a unique identifier field (such as a primary key or unique row ID) to the dimensions list for each table" (blending-tips-and-advanced-concepts)
- Fan-out: "Multiple matches for the join condition can result in more rows appearing in the blended data than exist in the leftmost data source." (blending-tips-and-advanced-concepts)
- Cross join warning: "Cross joins will always return more rows than the sum of the rows in the individual data sources, which can generate a "too much data requested" error in your chart." (blending-tips-and-advanced-concepts)
- Union row count: "the final blended row count will never exceed the sum of rows across the source tables (and is lower if duplicate rows are removed)." (blending-tips-and-advanced-concepts)
- Unmatched rows: follow the operator definitions above (left outer keeps "non-matching rows from the left tables"). What value unmatched right-side fields show (null etc.): NOT STATED.
- Metrics become dimensions: "Metrics from the underlying data sources become unaggregated numeric dimensions in the blend." (how-blends-work)
- Five processing steps with inherited filters: "Step 1: The data is grouped and aggregated based on the dimensions that are specified in the **Blend Data** panel." ... "Step 3: The data is blended using the specified merge configuration." ... "Step 4: The data is grouped and aggregated based on the dimensions in the chart." ... "Step 5: Metric filters, if compatible with blended data, are applied to the chart." (blending-tips-and-advanced-concepts)
- Pre vs post blend filters: "When you apply a date range or filter to a table in the blend, it takes effect before the data is merged" vs on the chart "you're applying it to the data after the blend has been created ("post-blend")." (blending-tips-and-advanced-concepts)
- Blends are report-embedded: "Blends are always embedded in the report where you create them. While you can't share a blend across different reports, copying a report also copies its blends" (how-blends-work)
- Calculated fields in a blend table: "the formula can only reference fields from that specific table." Cross-table math: "create a chart-specific calculated field" (create-edit-and-manage-blends)
- Performance: "Charts that are based on blends calculate all rows in the blend even if they are not used in the chart." (blending-tips-and-advanced-concepts)
- Field-count limit per blend: NOT STATED (only the 10-dimension join-condition limit and the 5-table limit are stated).
- Tier: [NOT STATED].

### Ratio by auto-blend
- "Blending two scorecards automatically creates a ratio metric, using the first chart you select as the numerator and the second chart as the denominator." (create-edit-and-manage-blends)

### Classes, students, grades example (blending-example-classes-students-and-grades)
- Data: Classes c1 "Underwater basket weaving", c2 "Home fusion made easy", c3 "How to train an attack iguana", c4 "Learn SQL for fun and profit"; Students s1 Brett, s2 Rick, s3 Susanna, s4 Jennifer; Grades has 13 rows (s1-c1 2, s2-c1 99, s3-c1 65, s4-c1 3, s2-c2 38, s3-c2 88, s4-c2 48, s1-c3 7, s4-c3 32, s1-c4 94, s2-c4 63, s3-c4 75, s4-c4 20).
- Q1: Grades (left) joined to Students on student_id and to Classes on class_id, "Set both merge operations to **Left outer**". Output 13 rows, e.g. "| Brett | Learn SQL for fun and profit | 94 |".
- Q2: grade renamed `max_grade`, aggregation **MAX**: Underwater basket weaving 99, Learn SQL for fun and profit 94, How to train an attack iguana 32, Home fusion made easy 88.
- Q3: four tables Classes, Grades 1 (class_id, MAX grade as max_grade), Grades 2, Students; Grades 1 to Grades 2 on "`class_id = class_id`" and "`max_grade = grade`". Output: "| Rick | Underwater basket weaving | 99 |", "| Brett | Learn SQL for fun and profit | 94 |", "| Susanna | Home fusion made easy | 88 |", "| Jennifer | How to train an attack iguana | 32 |".

### Reaggregation technique (use-blending-to-reaggregate-data, blending-tips-and-advanced-concepts)
- Why: "In standard data sources, aggregated fields use the **Auto** field type, which prevents you from applying additional aggregation functions. Blending converts these into unaggregated numbers" (use-blending-to-reaggregate-data)
- Average of averages: sector averages Tech 1.75, Energy 3, Finance -6; plain average 1.25; self-blend joined on Sector; "This new metric reaggregates the numbers **1.75, 3** , and **-6** and displays their average: **-0.42**." (use-blending-to-reaggregate-data)
- Condition: "Reaggregation only happens if your blend contains a subset of the underlying data." (blending-tips-and-advanced-concepts)
- Self-blend percent of total: Table 1 State, County, Population renamed CountyPopulation; Table 2 only Population renamed StatePopulation; left outer on State; formula "`(CountyPopulation / StatePopulation)*100`". Result row "| California | Los Angeles County | 10014009 | 16499632 | 60.69 |" (blending-tips-and-advanced-concepts)
- Union then reaggregate for multi-year averages: "The first step is to union the tables to create a single unaggregated table." (use-blending-to-reaggregate-data)
- Ratio from filtered metrics tutorial: Course Completions 700, Course Registrations 2,941, blended "Course Completion Rate 23.80%" (tutorial-create-a-ratio-field-based-on-filtered-metrics).

---

## 7. Chart mechanics

### Scorecard (scorecard-reference)
- "Scorecards display a summary of a single metric."
- Primary field: "choose whether to display a **Dimension** or a **Metric** value in your scorecard chart."
- Comparison types: "**Period:** ... This option is the default." ; "**Value:** ... enter a numeric value ... in the **Target value** field." ; "**Metric:** Select another metric to compare with the primary metric." ; "**None:** Select **None** to remove the comparison".
- "The **Comparison date range** option is only available when **Period:** is set as the Comparison type."
- Show as progress: progress visual "**Bar:** ... This setting is the default." / "**Circle**" / "**None**". "If the **Show as progress** setting is enabled, you cannot add a sparkline visualization to your scorecard chart."
- Sparkline: "When **Metric** is selected as **Primary field** , you can add a sparkline".
- Style: "**Show absolute change:** Changes the comparison display from percentage of change to absolute numeric difference." ; "**Compact numbers:** ... 553,939 becomes 553.9K."
- Missing data options: Show "No data", Show "0", Show "-", Show "null", Show " " (blank).
- Cross-filtering: not available on scorecards (chart-cross-filtering).

### Time series (time-series-reference)
- "You can show up to five metrics in your time series chart. Each series can be shown as a line or a bar in the chart."
- "You can have separate left and right Y-axes"
- Breakdown dimension with Display Top N / Bottom N and "Number of series"; "Group the rest as "Others"" "is not compatible with comparison metrics".
- Trendlines: Linear, Polynomial, Exponential, Moving average; "The **Moving average** trend line type is available only for time series charts." ; "Trendlines are available only for time series charts and scatter charts."
- Series option "**Cumulative:** When enabled, data for this series is summed over time."
- Missing data: "**Line To Zero:** ... This is the default option." plus Line Breaks, Linear Interpolation.
- Also: Drill down, Optional metrics, Metric sliders, Intervals, Reference lines/bands, Zoom.
- Comparison: "In a time series, the comparison data appears as a line of a different color from the current data." (set-report-date-ranges)

### Table (table-reference)
- Limits: "Tables that are based on "fixed schema" data sources ... can have up to 10 dimensions and 20 metrics." ; "Tables that are based on "flexible schema" data sources, such as Google Sheets, BigQuery, and SQL databases, can have up to 100 dimensions and 100 metrics."
- Rows: "**Number of rows** settings include **Pagination** and **Top N.**" ; "The **Pagination** setting is enabled by default. If you select the **Top N** setting, **Pagination** is disabled."
- "**Show summary row** option displays a row at the bottom of a table that summarizes each metric column." ; "Ignore canvas filters in summary row ... ignoring any viewer-applied filters ... The total row still includes filter properties."
- "Click **Add sort** to add up to 10 sorting fields."
- Viewer sort: "Viewers of your reports can sort the data by clicking on a column header" ; Shift-click for multi-column.
- Column types include Number, Heatmap (and bars per types-of-charts "Table with bars, table with heatmap").
- Comparison: "In a table, the comparison data is shown as the delta from the current data, with an increase or decrease indicator." (set-report-date-ranges)
- Max rows rendered / per page maximum: NOT STATED.

### Bar and column (bar-chart-and-column-chart-reference)
- "For charts with a single dimension, you can have up to 20 metrics. For charts with two dimensions, you can have only one metric."
- "If you specify a breakdown dimension, the chart is limited to a single metric."
- "**Group the rest as "Others"** is enabled by default." ; "When **Group the rest as "Others"** is not enabled, depending on the chart's configuration, the chart may not display all the data."

### Optional metrics (optional-metrics)
- "**Table and pivot table:** ... The maximum typically ranges from 20-100." ; "**Bar/Line/Combo:** 20." ; "**All other chart types** : 100." ; "Optional metrics are not available for scatter charts or Google Maps."

### Chart types (types-of-charts)
Scorecard, Table, Pivot table, Time series, Bar and Column, Pie, Combo, Geo, Google Maps, Area, Scatter, Bullet, Gauge, Tree map, Sankey, Waterfall, Boxplot, Candlestick, Timeline, Funnel, Community visualizations. Tier: [NOT STATED].

---

## 8. Chart alerts [PRO ONLY]

- Tier: "**Data Studio Pro feature** The features and functionality described in this page are available to Data Studio Pro users." and "You can only create alerts on Data Studio Pro content." (create-alerts-on-a-chart)
- Who: "You must have at least the **Viewer** role on a report to create an alert." (create-alerts-on-a-chart)
- Mode: "You can't add alerts while you're in **Edit** mode." (create-alerts-on-a-chart)
- Limits: "Blended data sources aren't supported." ; "Running totals aren't supported." ; "Calculated fields aren't supported." ; "Alert conditions don't support OR logic." ; "You can include up to 50 email addresses on an alert." ; "Alert recipients must be members of your organization." ; "Alert conditions run only against default filter values." ; "You can't test alerts." ; "You can't restore a deleted alert." ; "The alert schedule is based on your operating system's time zone." (create-alerts-on-a-chart)
- Sender: "from looker-studio-noreply@google.com" (create-alerts-on-a-chart)
- Deactivation triggers include "A dimension was added to or removed from a chart with an alert." and "The default filter values of a report were changed." (create-alerts-on-a-chart)
- Cancel Pro: "all alerts will be deactivated and can't be reactivated without a Data Studio Pro subscription." (create-alerts-on-a-chart)
- Related Pro mention in this set: "If you use Data Studio Pro, organization administrators can prevent report editors from enabling the **Viewer data refresh** option" (report-settings). Viewer data refresh itself: "By default, only report editors can manually refresh report data." (report-settings) [toggle tier NOT STATED]

---

## 9. What a course teacher must not get wrong

1. Blend limit is five, not four or ten: "You can blend up to five distinct data sources." (how-blends-work)
2. Blends are no longer left-outer-only. Five joins plus union are offered (how-blends-work); left outer is only the auto-blend default. The `join-key` glossary page still describes only left outer - an outdated page; do not teach from it.
3. You cannot mix joins and unions in one blend (create-edit-and-manage-blends).
4. Join conditions support equality only (how-blends-work); max 10 dimensions per join condition (blending-tips-and-advanced-concepts).
5. Each blend table is grouped and aggregated BEFORE the merge; rows collapse unless you include a unique ID (how-blends-work). Joins can also fan out rows (blending-tips-and-advanced-concepts). Both directions can surprise students.
6. Union removes duplicate rows ("returns distinct rows") - it is not SQL UNION ALL (how-blends-work).
7. Data source calculated fields do NOT work on blended data; chart-specific ones do (about-calculated-fields). Chart-specific fields cannot reference other chart-specific fields.
8. Ratios: teach `SUM(a) / SUM(b)`, never a row-level ratio that gets summed (0.41 vs correct 0.14 in use-blending-to-reaggregate-data).
9. "Unable to aggregate ratio metrics" is about filtering/recomputing pre-aggregated ratio metrics (e.g. Google Ads CTR), not a general division error (what-does-the-unable-to-aggregate-ratio-metrics-error-mean).
10. Auto aggregation cannot be changed and blocks SUM/COUNT/AVG/COUNT_DISTINCT on it (aggregation, count, avg, countdistinct). Blending is the official workaround for reaggregation.
11. `DATE_DIFF` and `TODATE` are compatibility-mode-only; teach `DATETIME_DIFF`, `PARSE_DATE`, `FORMAT_DATETIME` instead (datediff, todate). The function-list one-liner for DATE_DIFF does not say this - the dedicated page does.
12. `DATETIME_TRUNC` WEEK starts Sunday, ISOWEEK starts Monday (datetimetrunc); rolling weekly date windows also default to Sunday (set-report-date-ranges).
13. NULL is not zero: `MetricA + MetricB` returns NULL if either is NULL; "Missing data: Show 0" is display-only (about-calculated-fields).
14. Parameter types are only Text, Number, Boolean (parameters); parameter controls are single-select only; parameter values in list controls "will be interpreted as strings" (drop-down-list-and-fixed-size-list-control). URL parameter editing is off by default.
15. Filters apply by field ID, not display name; cross-source filtering with Sheets/BigQuery needs unified IDs (about-controls). Report-level filters only hit components on the default data source (about-filter-properties).
16. Cross-filtering is off by default on Ads-related connectors, and unavailable on scorecards and bullet charts (chart-cross-filtering).
17. Only editors set comparison date ranges; viewers only change the current period (set-report-date-ranges).
18. Chart alerts are Pro only, max 50 recipients, internal recipients only, and do not support blends or calculated fields (create-alerts-on-a-chart).
19. Field types: the data-types table has no separate "Date" row; it lists **Date \& Time** (12 types total incl. Duration, Hyperlink, Image, Image Link). Do not invent a "Date" type row when quoting that table, though functions do distinguish Date from Date & Time.
20. Source-page inconsistencies to avoid repeating as fact:
    - Auto-blend ratio: create-edit-and-manage-blends says the first-selected chart is the numerator, but the ratio tutorial selects Registrations first then Completions and still shows 23.80% (= 700 / 2,941, completions over registrations). Teach the rule, test it live, and do not copy the tutorial's click order blindly.
    - Classes example Q1 says "Sort the table by `student_name`, descending" but the shown output is A to Z; Q2 says sort `max_grade` descending but shows 99, 94, 32, 88 (not sorted). Q1 screenshot alt text says the join is "between the Students and Classes tables" while the steps join Grades to Classes.
    - scorecard-reference says "This setting is the default" for both Show as progress off and on.
    - The left/right outer join one-liners in how-blends-work are phrased oddly ("Returns matching rows from the right table, plus non-matching rows from the left tables"); quote them verbatim, then explain in plain words that left outer keeps every left row.
    - case-simple says the WHEN clause "compares `input_expression` to `input_expression`" (a typo for expression_to_match).

---

## Not found in these files

- A numeric cap on calculated fields per data source or per chart.
- Max number of parameters, max permitted-value list length, or date-type parameters (only text, number, Boolean are stated).
- A per-blend field limit (only five tables and 10 join-condition dimensions are stated).
- What value unmatched rows show in the non-matching side of a blend (NULL is implied by SQL semantics but not stated in these pages).
- Max rows a table can render, or maximum rows per page.
- Max number of controls per page/report.
- Any Pro gating for blending, parameters, controls, cross-filtering, calculated fields or chart types (pages are silent; only alerts and a Viewer data refresh admin setting mention Pro).
- Full syntax pages for functions not in this set (e.g. DATETIME_DIFF, FORMAT_DATETIME, CAST details) - only the function-list one-liners are available here.
