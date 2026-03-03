# Timestamp Formatting Fix

## Problem

The `format_timestamp` function in `sentry_sdk/utils.py` was producing incorrect UTC timestamps for datetime objects with non-UTC timezone offsets. The function appended a `Z` suffix (indicating UTC) but never actually converted the datetime to UTC first, effectively discarding the timezone offset.

For example, `2021-01-01T00:00:00+02:00` was formatted as `2021-01-01T00:00:00.000000Z` instead of the correct `2020-12-31T22:00:00.000000Z`.

## Changes

### `basecode/sentry_sdk/utils.py`

1. **Added `timezone` to the `datetime` import** (line 14) so it can be used for UTC conversion.
2. **Updated `format_timestamp`** to call `value.astimezone(timezone.utc)` before formatting when the datetime has timezone info. This ensures the timestamp is converted to UTC before the `Z` suffix is applied.

```python
# Before (broken)
def format_timestamp(value):
    return value.strftime("%Y-%m-%dT%H:%M:%S.%fZ")

# After (fixed)
def format_timestamp(value):
    if value.tzinfo is not None:
        value = value.astimezone(timezone.utc)
    return value.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
```

## Verification

Run the test script to confirm all cases pass:

```bash
python test_timestamp_formatting.py
```
