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
#  Copyright: Kateryna Golovanova <kate@kgthreads.com>, 2022

from datetime import timedelta as td

from holidays.calendars import GREGORIAN_CALENDAR, JULIAN_CALENDAR
from holidays.constants import JAN, MAR, NOV
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, IslamicHolidays, InternationalHolidays


class BosniaAndHerzegovina(HolidayBase, ChristianHolidays,
    InternationalHolidays, IslamicHolidays):
    """
    https://en.wikipedia.org/wiki/Public_holidays_in_Bosnia_and_Herzegovina
    https://www.paragraf.ba/neradni-dani-fbih.html
    https://www.paragraf.ba/neradni-dani-republike-srpske.html
    https://www.paragraf.ba/neradni-dani-brcko.html
    """
    country = 'BA'
    subdivisions = 'BD', 'FBiH', 'RS'

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self, JULIAN_CALENDAR)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day
        self._add_new_years_day("New Year's Day")
        self._add_new_years_day_two("New Year's Day (Day 2)")

        # International Workers' Day
        self._add_labor_day("International Workers' Day")
        self._add_labor_day_two("International Workers' Day (Day 2)")

        # Statehood Day (FBiH only)
        if self.subdiv == 'FBiH':
            self._add_holiday_nov_25("Statehood Day")

        # Independence Day (FBiH only)
        if self.subdiv == 'FBiH':
            self._add_holiday_mar_1("Independence Day")

        # Republic Day (RS only)
        if self.subdiv == 'RS':
            self._add_holiday_jan_9("Republic Day")

        # Christmas (RS and BD only)
        if self.subdiv in ('RS', 'BD'):
            self._add_christmas_day("Christmas Day (Orthodox)")
            self._add_christmas_day_two("Christmas Day (Orthodox) (Day 2)")

        # Catholic Christmas (FBiH and BD only)
        if self.subdiv in ('FBiH', 'BD'):
            self._add_christmas_day("Christmas Day (Catholic)", GREGORIAN_CALENDAR)

        # Easter (RS and BD only - Orthodox)
        if self.subdiv in ('RS', 'BD'):
            self._add_easter_sunday("Easter Sunday (Orthodox)")
            self._add_easter_monday("Easter Monday (Orthodox)")

        # Catholic Easter (FBiH and BD only)
        if self.subdiv in ('FBiH', 'BD'):
            self._add_easter_sunday("Easter Sunday (Catholic)", GREGORIAN_CALENDAR)
            self._add_easter_monday("Easter Monday (Catholic)", GREGORIAN_CALENDAR)

        # Islamic holidays
        self._add_eid_al_fitr_day("Eid al-Fitr")
        self._add_eid_al_fitr_day_two("Eid al-Fitr (Day 2)")
        self._add_eid_al_adha_day("Eid al-Adha")
        self._add_eid_al_adha_day_two("Eid al-Adha (Day 2)")

        # Victory Day (FBiH and BD only)
        if self.subdiv in ('FBiH', 'BD'):
            self._add_holiday_apr_16("Victory Day")

        # All Souls' Day (RS only)
        if self.subdiv == 'RS':
            self._add_all_souls_day("All Souls' Day")

    def _add_subdiv_holidays(self):
        if self.subdiv == 'BD':
            self._add_subdiv_bd_holidays()
        elif self.subdiv == 'FBiH':
            self._add_subdiv_fbih_holidays()
        elif self.subdiv == 'RS':
            self._add_subdiv_rs_holidays()

    def _add_subdiv_bd_holidays(self):
        # Brčko District specific holidays
        pass  # Already handled in _populate

    def _add_subdiv_fbih_holidays(self):
        # Federation of Bosnia and Herzegovina specific holidays
        pass  # Already handled in _populate

    def _add_subdiv_rs_holidays(self):
        # Republika Srpska specific holidays
        pass  # Already handled in _populate


class BA(BosniaAndHerzegovina):
    pass


class BIH(BosniaAndHerzegovina):
    pass
