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
from typing import Optional

from holidays.constants import FEB, APR, JUN, JUL, OCT
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, IslamicHolidays, InternationalHolidays


class Burundi(HolidayBase, ChristianHolidays, InternationalHolidays, IslamicHolidays):
    """
    Burundian holidays
    Note that holidays falling on a sunday maybe observed
    on the following Monday.
    This depends on formal annoucemnts by the government,
    which only happens close to the date of the holiday.

    Primary sources:
    https://www.officeholidays.com/countries/burundi
    """

    country = "BI"

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, *args) -> Optional[date]:
        dt = super()._add_holiday(*args)
        if self.observed and dt and self._is_sunday(dt):
            super()._add_holiday(
                "%s (Observed)" % self[dt],  # type: ignore[index]
                dt + td(days=+1),  # type: ignore[operator]
            )
        return dt

    def _populate(self, year):
        """TODO: Implement this function"""
        super()._populate(year)

        # New Year's Day
        self._add_holiday("New Year's Day", JAN, 1)

        # Unity Day
        self._add_holiday("Unity Day", FEB, 5)

        # President Ntaryamira Day
        self._add_holiday("President Ntaryamira Day", APR, 6)

        # Labour Day
        self._add_holiday("Labour Day", MAY, 1)

        # Ascension Day
        self._add_easter_holiday("Ascension Day", 39)

        # Independence Day
        self._add_holiday("Independence Day", JUL, 1)

        # Assumption Day
        self._add_holiday("Assumption Day", AUG, 15)

        # Prince Louis Rwagasore Day
        self._add_holiday("Prince Louis Rwagasore Day", OCT, 13)

        # President Ndadaye's Day
        self._add_holiday("President Ndadaye's Day", OCT, 21)

        # All Saints' Day
        self._add_holiday("All Saints' Day", NOV, 1)

        # Christmas Day
        self._add_holiday("Christmas Day", DEC, 25)

        # Islamic Holidays
        # Eid al-Fitr
        self._add_eid_al_fitr_day("Eid al-Fitr")

        # Eid al-Adha
        self._add_eid_al_adha_day("Eid al-Adha")

        # Islamic New Year
        self._add_islamic_new_year_day("Islamic New Year")

        # Prophet's Birthday
        self._add_mawlid_day("Prophet's Birthday")


class BI(Burundi):
    pass


class BDI(Burundi):
    pass
