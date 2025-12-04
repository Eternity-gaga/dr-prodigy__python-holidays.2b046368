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

from dateutil.easter import easter

from holidays.constants import JAN, MAY, JUN, AUG, NOV, DEC
from holidays.holiday_base import HolidayBase


class Luxembourg(HolidayBase):
    """
    https://en.wikipedia.org/wiki/Public_holidays_in_Luxembourg
    """
    country = 'LU'

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day
        self[date(year, JAN, 1)] = "New Year's Day"

        # Easter Monday
        easter_date = easter(year)
        self[easter_date + td(days=1)] = "Easter Monday"

        # Labour Day
        self[date(year, MAY, 1)] = "Labour Day"

        # Europe Day
        self[date(year, MAY, 9)] = "Europe Day"

        # Ascension Day
        self[easter_date + td(days=39)] = "Ascension Day"

        # Whit Monday
        self[easter_date + td(days=50)] = "Whit Monday"

        # National Day
        self[date(year, JUN, 23)] = "National Day"

        # Assumption Day
        self[date(year, AUG, 15)] = "Assumption Day"

        # All Saints' Day
        self[date(year, NOV, 1)] = "All Saints' Day"

        # Christmas Day
        self[date(year, DEC, 25)] = "Christmas Day"

        # St. Stephen's Day
        self[date(year, DEC, 26)] = "St. Stephen's Day"


class LU(Luxembourg):
    pass


class LUX(Luxembourg):
    pass


class LU(Luxembourg):
    pass


class LUX(Luxembourg):
    pass
