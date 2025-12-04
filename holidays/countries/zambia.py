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
from holidays.constants import MAR, APR, JUL, AUG, SEP, OCT, MON
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class Zambia(HolidayBase, ChristianHolidays, InternationalHolidays):
    """
    https://www.officeholidays.com/countries/zambia/
    https://www.timeanddate.com/holidays/zambia/
    https://en.wikipedia.org/wiki/Public_holidays_in_Zambia
    https://www.parliament.gov.zm/sites/default/files/documents/acts/Public%20Holidays%20Act.pdf
    """

    country = "ZM"
    special_holidays = {
        2016: (
            (AUG, 11, "General elections and referendum"),
            (
                SEP,
                13,
                "Inauguration ceremony of President-elect and Vice President-elect",
            ),
        ),
        2018: (
            (MAR, 9, "Public holiday"),
            (JUL, 26, "Lusaka mayoral and other local government elections"),
        ),
        2021: (
            (JUL, 2, "Memorial service for Kenneth Kaunda"),
            (JUL, 7, "Funeral of Kenneth Kaunda"),
            (AUG, 12, "General elections"),
            (AUG, 13, "Counting in general elections"),
            (AUG, 24, "Presidential inauguration"),
        ),
        2022: (MAR, 18, "Funeral of Rupiah Banda"),
    }

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _add_observed(self, dt: date) -> None:
        # whenever a public holiday falls on a Sunday,
        # it rolls over to the following Monday
        if self.observed and self._is_sunday(dt):
            self._add_holiday("%s (Observed)" % self[dt], dt + td(days=+1))

    def _populate(self, year):
        """TODO: Implement this function"""
        if year <= 1964:
            return None

        super()._populate(year)

        # New Year's Day
        self._add_observed(self._add_new_years_day("New Year's Day"))

        # Youth Day
        if year >= 1966:
            self._add_observed(self._add_holiday("Youth Day", MAR, 12))

        # Easter
        self._add_good_friday("Good Friday")
        self._add_easter_monday("Easter Monday")

        # Labour Day
        self._add_observed(self._add_labour_day("Labour Day"))

        # Africa Day
        if year >= 1966:
            self._add_observed(self._add_holiday("Africa Day", MAY, 25))

        # Heroes' Day (1st Monday of July)
        if year >= 1965:
            self._add_holiday(
                "Heroes' Day",
                _get_nth_weekday_of_month(1, MON, JUL, year),
            )

        # Unity Day (Tuesday after Heroes' Day)
        if year >= 1965:
            self._add_holiday(
                "Unity Day",
                _get_nth_weekday_of_month(1, MON, JUL, year) + td(days=+1),
            )

        # Farmers' Day (1st Monday of August)
        if year >= 1965:
            self._add_holiday(
                "Farmers' Day",
                _get_nth_weekday_of_month(1, MON, AUG, year),
            )

        # Independence Day
        if year >= 1964:
            self._add_observed(self._add_holiday("Independence Day", OCT, 24))

        # Christmas Day
        self._add_christmas_day("Christmas Day")

        # Special holidays
        if year in self.special_holidays:
            for month, day, name in self.special_holidays[year]:
                self._add_holiday(name, month, day)


class ZM(Zambia):
    pass


class ZMB(Zambia):
    pass
