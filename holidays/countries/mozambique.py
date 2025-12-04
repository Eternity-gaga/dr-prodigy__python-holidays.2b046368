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

from holidays.constants import FEB, APR, MAY, JUN, SEP, OCT
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class Mozambique(HolidayBase, ChristianHolidays, InternationalHolidays):
    country = "MZ"

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _add_observed(self, dt: date) -> None:
        # whenever a public holiday falls on a Sunday,
        # it rolls over to the following Monday
        if self.observed and self._is_sunday(dt):
            self._add_holiday("%s (PONTE)" % self[dt], dt + td(days=+1))

    def _populate(self, year):
        """TODO: Implement this function"""
        if year <= 1974:
            return

        super()._populate(year)

        # New Year's Day
        self._add_observed(self._add_new_years_day("Ano Novo"))

        # Heroes' Day
        self._add_observed(self._add_holiday("Dia dos Heróis Moçambicanos", FEB, 3))

        # Women's Day
        self._add_observed(self._add_holiday("Dia da Mulher Moçambicana", APR, 7))

        # Workers' Day
        self._add_observed(self._add_labor_day("Dia Internacional dos Trabalhadores"))

        # Independence Day
        self._add_observed(self._add_holiday("Dia da Independência Nacional", JUN, 25))

        # Victory Day
        self._add_observed(self._add_holiday("Dia da Vitória", SEP, 7))

        # Armed Forces Day
        self._add_observed(self._add_holiday("Dia das Forças Armadas", SEP, 25))

        # Peace and Reconciliation Day
        self._add_observed(self._add_holiday("Dia da Paz e Reconciliação", OCT, 4))

        # Family Day
        self._add_observed(self._add_holiday("Dia da Família", DEC, 25))

        # Add Christian holidays
        self._add_good_friday("Sexta-feira Santa")
        self._add_easter_monday("Segunda-feira de Páscoa")


class MZ(Mozambique):
    pass


class MOZ(Mozambique):
    pass
