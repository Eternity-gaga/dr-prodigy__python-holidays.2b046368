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

from datetime import timedelta as td

from holidays.calendars import JULIAN_CALENDAR
from holidays.constants import JAN, MAR, SEP, OCT, NOV, DEC
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, IslamicHolidays, InternationalHolidays


class Albania(HolidayBase, ChristianHolidays, InternationalHolidays, IslamicHolidays):
    """
    References:
      - https://en.wikipedia.org/wiki/Public_holidays_in_Albania
    """

    country = "AL"
    special_holidays = {
        2022: ((MAR, 21, "Public Holiday"),),
    }

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        """TODO: Implement this function"""
        if year <= 1990:
            return

        super()._populate(year)

        # New Year's Day
        self._add_new_years_day("New Year's Day")
        self._add_new_years_day_two("New Year's Holiday")

        # Summer Day
        if year >= 2004:
            self._add_holiday("Summer Day", MAR, 14)

        # Nevruz
        if year >= 1996:
            self._add_holiday("Nevruz", MAR, 22)

        # Easter (Catholic and Orthodox)
        self._add_good_friday("Good Friday")
        self._add_easter_monday("Easter Monday")
        self._add_orthodox_easter("Orthodox Easter Sunday")
        self._add_orthodox_easter_monday("Orthodox Easter Monday")

        # May Day
        self._add_labor_day("May Day")

        # Mother Teresa Day
        if year >= 2005:
            self._add_holiday("Mother Teresa Day", OCT, 19)

        # Independence Day
        self._add_holiday("Independence Day", NOV, 28)

        # Liberation Day
        self._add_holiday("Liberation Day", NOV, 29)

        # National Youth Day
        if year >= 2009:
            self._add_holiday("National Youth Day", DEC, 8)

        # Christmas Day
        self._add_christmas_day("Christmas Day")
        self._add_christmas_day_two("Christmas Day Holiday")

        # Eid al-Fitr and Eid al-Adha
        self._add_eid_al_fitr_day("Eid al-Fitr")
        self._add_eid_al_adha_day("Eid al-Adha")

        # Special holidays
        if year in self.special_holidays:
            for month, day, name in self.special_holidays[year]:
                self._add_holiday(name, month, day)


class AL(Albania):
    pass


class ALB(Albania):
    pass
