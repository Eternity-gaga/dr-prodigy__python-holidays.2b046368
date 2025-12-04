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

from holidays.calendars import _get_nth_weekday_of_month
from holidays.constants import JAN, MAR, MAY, JUN, AUG, NOV, DEC, SUN
from holidays.holiday_base import HolidayBase


class Madagascar(HolidayBase):
    """
    https://www.officeholidays.com/countries/madagascar
    https://www.timeanddate.com/holidays/madagascar/
    """

    country = "MG"

    def _populate(self, year):
        """TODO: Implement this function"""
        # New Year's Day
        self[date(year, JAN, 1)] = "New Year's Day"

        # Martyrs' Day (March 29)
        self[date(year, MAR, 29)] = "Martyrs' Day"

        # Easter Monday (movable)
        easter_date = easter(year)
        self[easter_date + td(days=+1)] = "Easter Monday"

        # Labor Day (May 1)
        self[date(year, MAY, 1)] = "Labor Day"

        # Ascension Day (39 days after Easter)
        self[easter_date + td(days=+39)] = "Ascension Day"

        # Whit Monday (50 days after Easter)
        self[easter_date + td(days=+50)] = "Whit Monday"

        # Independence Day (June 26)
        self[date(year, JUN, 26)] = "Independence Day"

        # Assumption Day (August 15)
        self[date(year, AUG, 15)] = "Assumption Day"

        # All Saints' Day (November 1)
        self[date(year, NOV, 1)] = "All Saints' Day"

        # Republic Day (December 11)
        self[date(year, DEC, 11)] = "Republic Day"

        # Christmas Day
        self[date(year, DEC, 25)] = "Christmas Day"


class MG(Madagascar):
    pass


class MDG(Madagascar):
    pass
