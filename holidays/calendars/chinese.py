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
from typing import Optional, Tuple

from holidays.calendars.custom import _CustomCalendar
from holidays.constants import JAN, FEB, MAR, APR, MAY, JUN, SEP, OCT, NOV

BUDDHA_BIRTHDAY = "BUDDHA_BIRTHDAY"
DOUBLE_NINTH = "DOUBLE_NINTH"
DRAGON_BOAT = "DRAGON_BOAT"
HUNG_KINGS = "HUNG_KINGS"
LUNAR_NEW_YEAR = "LUNAR_NEW_YEAR"
MID_AUTUMN = "MID_AUTUMN"


class _ChineseLunisolar:
    # ... (existing class variables remain the same)

    def _get_holiday(self, holiday: str, year: int) -> Tuple[Optional[date], bool]:
        """Get the date for a specific holiday in a given year.
        
        Args:
            holiday: Name of the holiday (must match the class variable name)
            year: Year to get the holiday date for
            
        Returns:
            Tuple containing:
            - The date object if found, None otherwise
            - Boolean indicating if the date exists in the data
        """
        dates_dict = getattr(self, f"{holiday}_DATES", None)
        if dates_dict is None or year not in dates_dict:
            return None, False
        
        month, day = dates_dict[year]
        return date(year, month, day), True

    def buddha_birthday_date(self, year: int) -> Tuple[Optional[date], bool]:
        """Get Buddha's Birthday date for a given year.
        
        Args:
            year: Year to get the date for
            
        Returns:
            Tuple containing:
            - The date object if found, None otherwise
            - Boolean indicating if the date exists in the data
        """
        return self._get_holiday("BUDDHA_BIRTHDAY", year)

    def double_ninth_date(self, year: int) -> Tuple[Optional[date], bool]:
        """Get Double Ninth Festival date for a given year.
        
        Args:
            year: Year to get the date for
            
        Returns:
            Tuple containing:
            - The date object if found, None otherwise
            - Boolean indicating if the date exists in the data
        """
        return self._get_holiday("DOUBLE_NINTH", year)

    def dragon_boat_date(self, year: int) -> Tuple[Optional[date], bool]:
        """Get Dragon Boat Festival date for a given year.
        
        Args:
            year: Year to get the date for
            
        Returns:
            Tuple containing:
            - The date object if found, None otherwise
            - Boolean indicating if the date exists in the data
        """
        return self._get_holiday("DRAGON_BOAT", year)

    def hung_kings_date(self, year: int) -> Tuple[Optional[date], bool]:
        """Get Hung Kings' Commemoration Day date for a given year.
        
        Args:
            year: Year to get the date for
            
        Returns:
            Tuple containing:
            - The date object if found, None otherwise
            - Boolean indicating if the date exists in the data
        """
        return self._get_holiday("HUNG_KINGS", year)

    def lunar_new_year_date(self, year: int) -> Tuple[Optional[date], bool]:
        """Get Lunar New Year date for a given year.
        
        Args:
            year: Year to get the date for
            
        Returns:
            Tuple containing:
            - The date object if found, None otherwise
            - Boolean indicating if the date exists in the data
        """
        return self._get_holiday("LUNAR_NEW_YEAR", year)

    def mid_autumn_date(self, year: int) -> Tuple[Optional[date], bool]:
        """Get Mid-Autumn Festival date for a given year.
        
        Args:
            year: Year to get the date for
            
        Returns:
            Tuple containing:
            - The date object if found, None otherwise
            - Boolean indicating if the date exists in the data
        """
        return self._get_holiday("MID_AUTUMN", year)


class _CustomChineseCalendar(_CustomCalendar, _ChineseLunisolar):
    pass
