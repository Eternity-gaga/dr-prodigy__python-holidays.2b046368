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

from holidays.calendars import _get_nth_weekday_of_month
from holidays.constants import FEB, APR, AUG, DEC, MON
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class Zimbabwe(HolidayBase, ChristianHolidays, InternationalHolidays):
    """
    https://en.wikipedia.org/wiki/Public_holidays_in_Zimbabwe
    https://en.wikipedia.org/wiki/Robert_Gabriel_Mugabe_National_Youth_Day
    """
    country = 'ZW'

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _add_observed(self, dt: date, days: int = +1) -> None:
        if self.observed and self._is_weekend(dt):
            self._add_holiday(
                "%s (Observed)" % self[dt],
                dt + td(days=+2 if self._is_saturday(dt) else +1)
            )

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day
        self._add_observed(self._add_new_years_day("New Year's Day"))

        # Robert Gabriel Mugabe National Youth Day
        if year >= 2018:
            self._add_observed(self._add_holiday(
                "Robert Gabriel Mugabe National Youth Day",
                date(year, FEB, 21)
            ))

        # Easter Holidays
        self._add_good_friday("Good Friday")
        self._add_easter_monday("Easter Monday")

        # Independence Day
        self._add_observed(self._add_holiday(
            "Independence Day",
            date(year, APR, 18)
        ))

        # Workers' Day
        self._add_observed(self._add_labor_day("Workers' Day"))

        # Africa Day
        self._add_observed(self._add_holiday(
            "Africa Day",
            date(year, MAY, 25)
        ))

        # Heroes' Day (2nd Monday of August)
        heroes_day = _get_nth_weekday_of_month(2, MON, AUG, year)
        self._add_holiday("Heroes' Day", heroes_day)

        # Defense Forces Day (Tuesday after Heroes' Day)
        self._add_holiday(
            "Defense Forces Day",
            heroes_day + td(days=+1)
        )

        # Unity Day
        self._add_observed(self._add_holiday(
            "Unity Day",
            date(year, DEC, 22)
        ))

        # Christmas Day
        self._add_observed(self._add_christmas_day("Christmas Day"), days=+2)

        # Boxing Day
        self._add_observed(self._add_christmas_day_two("Boxing Day"))


class ZW(Zimbabwe):
    pass


class ZWE(Zimbabwe):
    pass
