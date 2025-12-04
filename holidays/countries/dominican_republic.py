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
from gettext import gettext as tr

from holidays.calendars import _get_nth_weekday_from
from holidays.constants import JAN, FEB, MAY, JUN, AUG, SEP, NOV, MON
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class DominicanRepublic(HolidayBase, ChristianHolidays, InternationalHolidays):
    """
    http://ojd.org.do/Normativas/LABORAL/Leyes/Ley%20No.%20%20139-97.pdf
    https://es.wikipedia.org/wiki/Rep%C3%BAblica_Dominicana#D%C3%ADas_festivos_nacionales
    """

    country = "DO"
    default_language = "es"
    supported_languages = ("en_US", "es", "uk")

    def _add_movable_holiday(self, name: str, dt: date, include_sun: bool = False) -> None:
        # Law No. 139-97 - Holidays Dominican Republic - Jun 27, 1997
        if dt >= date(1997, JUN, 27):
            if self._is_tuesday(dt) or self._is_wednesday(dt):
                dt = _get_nth_weekday_from(-1, MON, dt)
            elif (
                self._is_thursday(dt)
                or self._is_friday(dt)
                or (include_sun and self._is_sunday(dt))
            ):
                dt = _get_nth_weekday_from(1, MON, dt)
        self._add_holiday(name, dt)


class DO(DominicanRepublic):
    pass


class DOM(DominicanRepublic):
    pass
