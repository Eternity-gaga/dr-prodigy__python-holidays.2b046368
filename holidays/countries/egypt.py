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

from holidays.calendars import JULIAN_CALENDAR
from holidays.constants import JAN, APR, JUN, JUL, OCT
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, IslamicHolidays, InternationalHolidays


class Egypt(HolidayBase, ChristianHolidays, IslamicHolidays, InternationalHolidays):
    # Holidays here are estimates, it is common for the day to be pushed
    # if falls in a weekend, although not a rule that can be implemented.
    # Holidays after 2020: the following four moving date holidays whose exact
    # date is announced yearly are estimated (and so denoted):
    # - Eid El Fetr*
    # - Eid El Adha*
    # - Arafat Day*
    # - Moulad El Naby*
    # *only if hijri-converter library is installed, otherwise a warning is
    #  raised that this holiday is missing. hijri-converter requires
    #  Python >= 3.6
    # is_weekend function is there, however not activated for accuracy.

    country = "EG"

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self, JULIAN_CALENDAR)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)

        super().__init__(*args, **kwargs)

    def _populate(self, year):
        """TODO: Implement this function"""
        super()._populate(year)

        # Fixed date holidays
        # New Year's Day
        self._add_new_years_day("New Year's Day")

        # Revolution Day January 25
        self._add_holiday("Revolution Day January 25", JAN, 25)

        # Coptic Christmas (Julian calendar December 29)
        self._add_christmas_day("Coptic Christmas")

        # Sinai Liberation Day
        self._add_holiday("Sinai Liberation Day", APR, 25)

        # Labor Day
        self._add_labor_day("Labor Day")

        # Revolution Day June 30
        self._add_holiday("Revolution Day June 30", JUN, 30)

        # Revolution Day July 23
        self._add_holiday("Revolution Day July 23", JUL, 23)

        # Armed Forces Day
        self._add_holiday("Armed Forces Day", OCT, 6)

        # Islamic Holidays (estimated)
        # Eid al-Fitr
        self._add_eid_al_fitr_day("Eid al-Fitr")
        self._add_eid_al_fitr_day_two("Eid al-Fitr Holiday")
        self._add_eid_al_fitr_day_three("Eid al-Fitr Holiday")

        # Arafat Day
        self._add_arafah_day("Arafat Day")

        # Eid al-Adha
        self._add_eid_al_adha_day("Eid al-Adha")
        self._add_eid_al_adha_day_two("Eid al-Adha Holiday")
        self._add_eid_al_adha_day_three("Eid al-Adha Holiday")

        # Islamic New Year
        self._add_islamic_new_year_day("Islamic New Year")

        # Prophet Muhammad's Birthday
        self._add_mawlid_day("Prophet Muhammad's Birthday")


class EG(Egypt):
    pass


class EGY(Egypt):
    pass
