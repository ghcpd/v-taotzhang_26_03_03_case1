# Timestamp Timezone Handling Fix

## Summary

The `format_timestamp` utility in `sentry_sdk/utils.py` previously formatted
`datetime` objects by simply calling ``strftime``.
This approach ignored any timezone offsets present on the object, leading to
incorrect UTC strings when the input wasn't already in UTC. For example,
`2021-01-01T00:00:00+02:00` would be formatted as
`2021-01-01T00:00:00.000000Z` instead of the correct
`2020-12-31T22:00:00.000000Z`.

## Changes

* **Imports**: Added ``timezone`` to the datetime import list.
* **Behavior**: `format_timestamp` now:
  * Converts timezone-aware datetimes to UTC via ``astimezone``.
  * Assumes naive datetimes are already UTC (preserving previous behaviour).
  * Includes extensive docstring explaining the new logic.

These modifications ensure that the formatted string always represents the same
instant in time, regardless of the original timezone of the `datetime` object.

## Verification

A standalone test script (`test_timestamp_formatting.py`) was added and used to
exercise various timezone scenarios. All four tests (UTC, positive offset,
negative offset, and microseconds) now pass.

## Why

Accurate event timestamps are critical for Sentry's timeline, alerts, and
debugging features. The previous bug could lead to misleading event times in
the dashboard, especially when SDK consumers instantiated datetimes in local
timezones. This fix eliminates that class of errors.