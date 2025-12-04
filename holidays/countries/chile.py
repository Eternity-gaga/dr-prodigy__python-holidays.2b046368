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
from gettext import gettext as tr
from typing import Tuple

from holidays.calendars import _get_nth_weekday_from, _get_nth_weekday_of_month
from holidays.constants import JAN, MAY, JUN, JUL, AUG, SEP, OCT, MON
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class Chile(HolidayBase, ChristianHolidays, InternationalHolidays):
    """
    https://www.feriados.cl
    http://www.feriadoschilenos.cl/ (excellent history)
    https://es.wikipedia.org/wiki/Anexo:D%C3%ADas_feriados_en_Chile
    """

    country = "CL"
    default_language = "es"
    special_holidays = {
        2022: (SEP, 16, tr("Feriado nacional")),
    }
    subdivisions = (
        "AI",
        "AN",
        "AP",
        "AR",
        "AT",
        "BI",
        "CO",
        "LI",
        "LL",
        "LR",
        "MA",
        "ML",
        "NB",
        "RM",
        "TA",
        "VS",
    )
    supported_languages = ("en_US", "es", "uk")

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        """TODO: Implement this function"""
        super()._populate(year)

        if year <= 1914:
            return None

        # New Year's Day.
        self._add_new_years_day(tr("Año Nuevo"))

        # Good Friday.
        self._add_good_friday(tr("Viernes Santo"))

        # Holy Saturday.
        self._add_holy_saturday(tr("Sábado Santo"))

        # Labor Day.
        self._add_labor_day(tr("Día Nacional del Trabajo"))

        # Naval Glories Day.
        self._add_holiday(tr("Día de las Glorias Navales"), MAY, 21)

        # Saint Peter and Saint Paul.
        self._add_saints_peter_and_paul_day(tr("San Pedro y San Pablo"))

        # Day of Virgin of Carmen.
        self._add_holiday(tr("Día de la Virgen del Carmen"), JUL, 16)

        # Assumption Day.
        self._add_assumption_of_mary_day(tr("Asunción de la Virgen"))

        # Independence Day.
        name = tr("Día de la Independencia")
        if year >= 2007:
            # Monday in September 17-21 range.
            self._add_holiday(
                name,
                _get_nth_weekday_of_month(1, MON, SEP, year),
            )
        else:
            self._add_holiday(name, SEP, 18)

        # Army Day.
        self._add_holiday(tr("Día de las Glorias del Ejército"), SEP, 19)

        # Columbus Day.
        if year >= 1922 and year != 1973:
            if year >= 2000:
                # Monday in October 9-15 range.
                self._add_holiday(
                    tr("Día del Encuentro de Dos Mundos"),
                    _get_nth_weekday_of_month(2, MON, OCT, year),
                )
            else:
                self._add_holiday(tr("Día de la Raza"), OCT, 12)

        # Reformation Day.
        if year >= 2008:
            self._add_holiday(
                tr("Día Nacional de las Iglesias Evangélicas y Protestantes"),
                _get_nth_weekday_of_month(-1, FRI, OCT, year),
            )

        # All Saints' Day.
        self._add_all_saints_day(tr("Día de Todos los Santos"))

        # Immaculate Conception.
        self._add_immaculate_conception_day(tr("Inmaculada Concepción"))

        # Christmas Day.
        self._add_christmas_day(tr("Navidad"))

        # Regional holidays.
        if self.subdiv == "AP":
            self._add_subdiv_ap_holidays()
        elif self.subdiv == "NB":
            self._add_subdiv_nb_holidays()

    def _add_subdiv_ap_holidays(self):
        # Law 20.663.
        if self._year >= 2013:
            # Región de Arica y Parinacota.
            self._add_holiday(tr("Asalto y Toma del Morro de Arica"), JUN, 7)

    def _add_subdiv_nb_holidays(self):
        # Law 20.678.
        if self._year >= 2014:
            # Región de Ñuble
            self._add_holiday(
                tr("Nacimiento del Prócer de la Independencia (Chillán y Chillán Viejo)"),
                AUG,
                20,
            )

    @property
    def _summer_solstice_date(self) -> Tuple[int, int]:
        day = 20
        if (self._year % 4 > 1 and self._year <= 2046) or (
            self._year % 4 > 2 and self._year <= 2075
        ):
            day = 21
        return JUN, day


class CL(Chile):
    pass


class CHL(Chile):
    pass
