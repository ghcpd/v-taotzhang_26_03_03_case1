# Timestamp Timezone Formatting Fix

## Problem
The `format_timestamp` function in `sentry_sdk/utils.py` was not correctly handling datetime objects with non-UTC timezone offsets. When a datetime with a timezone offset (e.g., UTC+2 or UTC-7) was passed to the function, the output timestamp was incorrect. The timezone information was being ignored, resulting in the local time values being used instead of converting to UTC first.

## Root Cause
The original implementation simply called `strftime()` on the datetime object without first converting it to UTC:

```python
def format_timestamp(value):
    # type: (datetime) -> str
    return value.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
```

The `%Z` format code is meant to display the timezone name (not the offset), and subsequent formatting was done on the raw datetime values without timezone conversion. This meant timezone offsets were effectively ignored.

## Solution
The fix involved two changes to `sentry_sdk/utils.py`:

1. **Added timezone import**: Updated the import statement to include `timezone` from the datetime module:
   ```python
   from datetime import datetime, timezone
   ```

2. **Updated format_timestamp function**: Modified the function to convert any datetime with timezone info to UTC before formatting:
   ```python
   def format_timestamp(value):
       # type: (datetime) -> str
       # Convert to UTC if the datetime has timezone info
       if value.tzinfo is not None and value.utcoffset() is not None:
           value = value.astimezone(timezone.utc)
       return value.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
   ```

## How It Works
- The fix checks if the datetime object has tzinfo and a non-None UTC offset
- If it does, it uses `astimezone(timezone.utc)` to convert the datetime to UTC
- The datetime is then formatted to an RFC 3339 format string ending with `Z` (UTC indicator)
- This ensures that the formatted timestamp represents the same moment in time, expressed in UTC

## Test Results
All tests now pass successfully:
- ✓ UTC timestamp formatting (already working)
- ✓ Positive offset timezone formatting (UTC+2)
- ✓ Negative offset timezone formatting (UTC-7)
- ✓ Microseconds precision handling (already working)

## Example
```python
from datetime import datetime, timezone, timedelta

# UTC+2 timezone: 2021-01-01 00:00:00+02:00
tz_plus_2 = timezone(timedelta(hours=2))
dt = datetime(2021, 1, 1, 0, 0, 0, tzinfo=tz_plus_2)

# Before fix: output was 2021-01-01T00:00:00.000000Z (incorrect)
# After fix: output is 2020-12-31T22:00:00.000000Z (correct - same moment in UTC)
```
