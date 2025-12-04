#  python-holidays
#  ---------------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Authors: dr-prodigy <dr.prodigy.github@gmail.com> (c) 2017-2023
#           ryanss <ryanssdev@icloud.com> (c) 2014-2017
#  Website: https://github.com/dr-prodigy/python-holidays
#  License: MIT (see LICENSE file)

from datetime import date
from datetime import timedelta as td

from holidays.calendars import _HebrewLunisolar
from holidays.holiday_base import HolidayBase


class Israel(HolidayBase):
    country = 'IL'

    def _add_with_eve(self, name: str, dt: date) ->None:
        """Add holiday with its eve.
        
        Many Jewish holidays start at sundown on the previous day, so we add both
        the eve and the holiday itself to the holidays list.
        """
        self[dt - td(days=1)] = f"{name} Eve"
        self[dt] = name

    def _populate(self, year):
        """Populate the holidays for a given year.
        
        This method adds all the Israeli holidays for the specified year,
        using the Hebrew calendar for dates calculation.
        """
        super()._populate(year)
        hebrew_calendar = _HebrewLunisolar()
        
        # Rosh Hashanah (2 days)
        rosh_hashanah = hebrew_calendar.hebrew_holiday_date(year, "TISHREI", 1)
        self._add_with_eve("Rosh Hashanah", rosh_hashanah)
        self[rosh_hashanah + td(days=1)] = "Rosh Hashanah II"
        
        # Yom Kippur
        yom_kippur = hebrew_calendar.hebrew_holiday_date(year, "TISHREI", 10)
        self._add_with_eve("Yom Kippur", yom_kippur)
        
        # Sukkot (first day)
        sukkot = hebrew_calendar.hebrew_holiday_date(year, "TISHREI", 15)
        self._add_with_eve("Sukkot", sukkot)
        
        # Shemini Atzeret
        shemini_atzeret = hebrew_calendar.hebrew_holiday_date(year, "TISHREI", 22)
        self._add_with_eve("Shemini Atzeret", shemini_atzeret)
        
        # Simchat Torah (same day as Shemini Atzeret in Israel)
        self[shemini_atzeret] = "Simchat Torah"
        
        # Passover (first day)
        passover = hebrew_calendar.hebrew_holiday_date(year, "NISAN", 15)
        self._add_with_eve("Passover", passover)
        
        # Shavuot
        shavuot = hebrew_calendar.hebrew_holiday_date(year, "SIVAN", 6)
        self._add_with_eve("Shavuot", shavuot)
        
        # Independence Day (5 Iyar, but may be adjusted)
        independence_day = hebrew_calendar.hebrew_holiday_date(year, "IYAR", 5)
        # Adjust if falls on Sabbath
        if independence_day.weekday() == 5:  # Saturday
            independence_day += td(days=2)
        # Adjust if falls on Friday
        elif independence_day.weekday() == 4:  # Friday
            independence_day += td(days=1)
        self[independence_day] = "Independence Day"
        
        # Memorial Day (day before Independence Day)
        self[independence_day - td(days=1)] = "Memorial Day"


class IL(Israel):
    pass


class ISR(Israel):
    pass
