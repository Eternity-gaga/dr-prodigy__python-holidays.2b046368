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
from holidays.constants import JAN, APR, MAY, JUN, JUL, AUG, OCT, MON
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class Uruguay(HolidayBase, ChristianHolidays, InternationalHolidays):
    """
    https://en.wikipedia.org/wiki/Public_holidays_in_Uruguay
    """
    country = 'UY'
    default_language = 'es'
    supported_languages = 'en_US', 'es', 'uk'

    def __init__(self, *args, **kwargs) -> None:
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day
        self._add_new_years_day(tr("Año Nuevo"))

        # Epiphany
        self._add_epiphany_day(tr("Día de los Niños"))

        # Carnival (48 days before Easter)
        self._add_carnival_monday(tr("Día de Carnaval"))
        self._add_carnival_tuesday(tr("Día de Carnaval"))

        # Easter related
        self._add_good_friday(tr("Viernes Santo"))
        self._add_holy_thursday(tr("Jueves Santo"))

        # Landing of the 33 Patriots
        self._add_holiday_apr_19(tr("Desembarco de los 33 Orientales"))

        # Labor Day
        self._add_labor_day(tr("Día de los Trabajadores"))

        # Battle of Las Piedras
        self._add_holiday_may_18(tr("Batalla de Las Piedras"))

        # Birthday of José Gervasio Artigas
        self._add_holiday_jun_19(tr("Natalicio de Artigas"))

        # Constitution Day
        self._add_holiday_jul_18(tr("Jura de la Constitución"))

        # Independence Day
        self._add_holiday_aug_25(tr("Día de la Independencia"))

        # Day of the Race
        self._add_columbus_day(tr("Día de la Raza"))

        # Day of the Dead
        self._add_all_souls_day(tr("Día de los Difuntos"))

        # Christmas Day
        self._add_christmas_day(tr("Día de Navidad"))

        # Tourism Week (first week of April)
        if year >= 2006:
            tourism_week_start = date(year, APR, 1)
            while tourism_week_start.weekday() != MON:
                tourism_week_start = date(year, APR, tourism_week_start.day + 1)
            self._add_holiday(tr("Semana de Turismo"), tourism_week_start)


class UY(Uruguay):
    pass


class URY(Uruguay):
    pass
