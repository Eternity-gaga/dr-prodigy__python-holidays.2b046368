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

from holidays.constants import FEB, MAR, APR, SEP, NOV, DEC
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class Angola(HolidayBase, ChristianHolidays, InternationalHolidays):
    """
    https://www.officeholidays.com/countries/angola/
    https://www.timeanddate.com/holidays/angola/
    """

    country = "AO"

    def _add_observed_holiday(self, dt, before: bool = True) -> None:
        # As of 1995/1/1, whenever a public holiday falls on a Sunday,
        # it rolls over to the following Monday
        # Since 2018 when a public holiday falls on the Tuesday or Thursday
        # the Monday or Friday is also a holiday
        if self.observed and self._year >= 1995:
            for name in self.get_list(dt):
                if self._year <= 2017:
                    if self._is_sunday(dt):
                        self._add_holiday("%s (Observed)" % name, dt + td(days=+1))
                else:
                    if self._is_tuesday(dt) and before:
                        self._add_holiday("%s (Day off)" % name, dt + td(days=-1))
                    elif self._is_thursday(dt):
                        self._add_holiday("%s (Day off)" % name, dt + td(days=+1))


class AO(Angola):
    pass


class AGO(Angola):
    pass
