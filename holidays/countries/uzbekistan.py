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

from holidays.constants import MAR, SEP, OCT, DEC
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import InternationalHolidays, IslamicHolidays


class Uzbekistan(HolidayBase, InternationalHolidays, IslamicHolidays):
    """
    https://www.officeholidays.com/countries/uzbekistan
    """

    country = "UZ"

    def __init__(self, *args, **kwargs):
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        """TODO: Implement this function"""
        super()._populate(year)

        # New Year's Day
        self._add_new_years_day("New Year's Day")

        # International Women's Day
        self._add_holiday_mar_8("International Women's Day")

        # Navruz (Persian New Year)
        self._add_holiday_mar_21("Navruz")

        # Memorial Day (changed from May 9 to previous day in 1999)
        if year >= 1999:
            self._add_holiday_may_9("Memorial Day")
        else:
            self._add_holiday("Memorial Day", MAY, 9)

        # Independence Day (changed from September 1 to August 31 in 1992)
        if year >= 1992:
            self._add_holiday_aug_31("Independence Day")
        else:
            self._add_holiday("Independence Day", SEP, 1)

        # Teachers' Day (since 1997)
        if year >= 1997:
            self._add_holiday_oct_1("Teachers' Day")

        # Constitution Day
        self._add_holiday_dec_8("Constitution Day")

        # Islamic holidays (dates vary each year)
        # Ramadan Hayit (Eid al-Fitr)
        self._add_eid_al_fitr_day("Ramadan Hayit")
        # Eid al-Adha (Kurban Hayit)
        self._add_eid_al_adha_day("Kurban Hayit")


class UZ(Uzbekistan):
    pass


class UZB(Uzbekistan):
    pass
