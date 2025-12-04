#  python-holidays
#  ---------------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Authors: dr-prodigy <maurizio.montel@gmail.com> (c) 2017-2022
#           ryanss <ryanssdev@icloud.com> (c) 2014-2017
#  Website: https://github.com/dr-prodigy/python-holidays
#  License: MIT (see LICENSE file)

from datetime import date
from datetime import timedelta as td

from dateutil.easter import EASTER_ORTHODOX, EASTER_WESTERN, easter

from holidays.calendars import GREGORIAN_CALENDAR, JULIAN_CALENDAR
from holidays.constants import JAN, FEB, MAR, APR, JUN, JUL, AUG, SEP, NOV, DEC


class ChristianHolidays:
    """
    Christian holidays.
    """

    def __init__(self, calendar=GREGORIAN_CALENDAR) -> None:
        self.__verify_calendar(calendar)
        self._calendar = calendar

    def __get_christmas_day(self, calendar=None):
        calendar = self.__verify_calendar(calendar or self._calendar)
        return date(self._year, DEC, 25) if self.__is_gregorian_calendar(calendar) else date(self._year, JAN, 7)

    def __get_easter_sunday(self, calendar=None):
        calendar = self.__verify_calendar(calendar or self._calendar)
        return easter(self._year, EASTER_WESTERN if self.__is_gregorian_calendar(calendar) else EASTER_ORTHODOX)

    @staticmethod
    def __is_gregorian_calendar(calendar):
        return calendar == GREGORIAN_CALENDAR

    @staticmethod
    def __verify_calendar(calendar):
        if calendar not in (GREGORIAN_CALENDAR, JULIAN_CALENDAR):
            raise ValueError("Unknown calendar: %s" % calendar)
        return calendar

    @property
    def _christmas_day(self):
        return self.__get_christmas_day()

    @property
    def _easter_sunday(self):
        return self.__get_easter_sunday()

    def _add_all_saints_day(self, name) -> date:
        return self._add_holiday(name, NOV, 1)

    def _add_all_souls_day(self, name) -> date:
        return self._add_holiday(name, NOV, 2)

    def _add_ascension_thursday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=+39))

    def _add_ash_monday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=-48))

    def _add_ash_wednesday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=-46))

    def _add_assumption_of_mary_day(self, name) -> date:
        return self._add_holiday(name, AUG, 15)

    def _add_candlemas(self, name) -> date:
        return self._add_holiday(name, FEB, 2)

    def _add_carnival_monday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=-48))

    def _add_carnival_tuesday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=-47))

    def _add_christmas_day(self, name, calendar=None) -> date:
        return self._add_holiday(name, self.__get_christmas_day(calendar))

    def _add_christmas_day_two(self, name, calendar=None) -> date:
        return self._add_holiday(name, self.__get_christmas_day(calendar) + td(days=+1))

    def _add_christmas_day_three(self, name, calendar=None) -> date:
        return self._add_holiday(name, self.__get_christmas_day(calendar) + td(days=+2))

    def _add_christmas_eve(self, name, calendar=None) -> date:
        return self._add_holiday(name, self.__get_christmas_day(calendar) + td(days=-1))

    def _add_corpus_christi_day(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=+60))

    def _add_easter_monday(self, name, calendar=None) -> date:
        return self._add_holiday(name, self.__get_easter_sunday(calendar) + td(days=+1))

    def _add_easter_sunday(self, name, calendar=None) -> date:
        return self._add_holiday(name, self.__get_easter_sunday(calendar))

    def _add_epiphany_day(self, name, calendar=None) -> date:
        calendar = self.__verify_calendar(calendar or self._calendar)
        return self._add_holiday(name, JAN, 6 if self.__is_gregorian_calendar(calendar) else JAN, 19)

    def _add_good_friday(self, name, calendar=None) -> date:
        return self._add_holiday(name, self.__get_easter_sunday(calendar) + td(days=-2))

    def _add_holy_saturday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=-1))

    def _add_holy_thursday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=-3))

    def _add_immaculate_conception_day(self, name) -> date:
        return self._add_holiday(name, DEC, 8)

    def _add_nativity_of_mary_day(self, name) -> date:
        return self._add_holiday(name, SEP, 8)

    def _add_palm_sunday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=-7))

    def _add_rejoicing_day(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=+9))

    def _add_saint_georges_day(self, name) -> date:
        return self._add_holiday(name, APR, 23)

    def _add_saint_james_day(self, name) -> date:
        return self._add_holiday(name, JUL, 25)

    def _add_saint_johns_day(self, name) -> date:
        return self._add_holiday(name, JUN, 24)

    def _add_saint_josephs_day(self, name) -> date:
        return self._add_holiday(name, MAR, 19)

    def _add_saints_peter_and_paul_day(self, name) -> date:
        return self._add_holiday(name, JUN, 29)

    def _add_whit_monday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=+50))

    def _add_whit_sunday(self, name) -> date:
        return self._add_holiday(name, self._easter_sunday + td(days=+49))
