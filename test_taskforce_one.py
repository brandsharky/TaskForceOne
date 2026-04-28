"""
test_taskforce_one.py

Brandon Arroyo
12/3/2025
"""

import taskforce_one
from datetime import date
import pytest



def test_format_date_for_display():
  dates = date(2025, 12, 5)
  result = taskforce_one.format_date_for_display(dates)
  assert result == "12/5/2025"

  dates = date(3145, 10, 13)
  result = taskforce_one.format_date_for_display(dates)
  assert result == "10/13/3145"



def test_parse_time_string():
  assert taskforce_one.parse_time_string("7 pm") == "7:00 PM"
  assert taskforce_one.parse_time_string("19:45") == "7:45 PM"
  assert taskforce_one.parse_time_string("12 pm") == "12:00 PM"
  assert taskforce_one.parse_time_string("12:00") == "12:00 PM"


def test_minutes_to_duration_str():
  assert taskforce_one.minutes_to_duration_str(125) == "2 hr(s) 5 min(s)"
  assert taskforce_one.minutes_to_duration_str(0) == "0 hr(s) 0 min(s)"
  assert taskforce_one.minutes_to_duration_str(60) == "1 hr(s) 0 min(s)"
  assert taskforce_one.minutes_to_duration_str(30) == "0 hr(s) 30 min(s)"

pytest.main(["-v", "--tb=line", "-rN", __file__])