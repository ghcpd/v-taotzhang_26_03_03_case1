"""
Test script for datetime timestamp formatting functionality.
This script validates that timestamps are correctly formatted according to RFC 3339 format.
"""

import sys
import os

# Add the basecode path to import sentry_sdk
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "basecode"))

from datetime import datetime, timezone, timedelta
from sentry_sdk.utils import format_timestamp


def test_utc_timestamp_formatting():
    """Test that UTC timestamps are formatted correctly."""
    dt = datetime(2021, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
    result = format_timestamp(dt)
    expected = "2021-01-01T00:00:00.000000Z"
    
    assert result == expected, f"UTC timestamp formatting failed: expected {expected}, got {result}"
    print("✓ UTC timestamp formatting test passed")


def test_positive_offset_timezone_formatting():
    """Test that timestamps with positive UTC offset are correctly converted to UTC."""
    # UTC+2 timezone: 2021-01-01 00:00:00+02:00 should become 2020-12-31 22:00:00Z
    tz_plus_2 = timezone(timedelta(hours=2))
    dt = datetime(2021, 1, 1, 0, 0, 0, tzinfo=tz_plus_2)
    result = format_timestamp(dt)
    expected = "2020-12-31T22:00:00.000000Z"
    
    assert result == expected, f"Positive offset timezone formatting failed: expected {expected}, got {result}"
    print("✓ Positive offset timezone formatting test passed")


def test_negative_offset_timezone_formatting():
    """Test that timestamps with negative UTC offset are correctly converted to UTC."""
    # UTC-7 timezone: 2021-01-01 00:00:00-07:00 should become 2021-01-01 07:00:00Z
    tz_minus_7 = timezone(timedelta(hours=-7))
    dt = datetime(2021, 1, 1, 0, 0, 0, tzinfo=tz_minus_7)
    result = format_timestamp(dt)
    expected = "2021-01-01T07:00:00.000000Z"
    
    assert result == expected, f"Negative offset timezone formatting failed: expected {expected}, got {result}"
    print("✓ Negative offset timezone formatting test passed")


def test_timestamp_with_microseconds():
    """Test that timestamps with microseconds are formatted correctly."""
    dt = datetime(2021, 2, 3, 4, 56, 7, 890123, tzinfo=timezone.utc)
    result = format_timestamp(dt)
    expected = "2021-02-03T04:56:07.890123Z"
    
    assert result == expected, f"Microseconds formatting failed: expected {expected}, got {result}"
    print("✓ Microseconds formatting test passed")


def run_all_tests():
    """Run all timestamp formatting tests."""
    tests = [
        test_utc_timestamp_formatting,
        test_positive_offset_timezone_formatting,
        test_negative_offset_timezone_formatting,
        test_timestamp_with_microseconds,
    ]
    
    passed = 0
    failed = 0
    
    print("Running timestamp formatting tests...\n")
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} ERROR: {e}")
            failed += 1
    
    print(f"\n{'='*50}")
    print(f"Results: {passed} passed, {failed} failed")
    
    if failed > 0:
        print("\nSome tests failed. Please fix the issues and try again.")
        sys.exit(1)
    else:
        print("\nAll tests passed!")
        sys.exit(0)


if __name__ == "__main__":
    run_all_tests()
