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

from holidays.countries.united_states import US


class HolidaysAS(US):
    # Alias of a US subdivision that is also officially assigned its own
    # country code in ISO 3166-1.  See
    # https://en.wikipedia.org/wiki/ISO_3166-2:US#Subdivisions_included_in_ISO_3166-1

    country = "AS"
    subdivisions = ()  # Override US subdivisions.

    def _populate(self, year: int) -> None:
        """Populate the holidays for American Samoa."""
        super()._populate(year)
    
        # Flag Day
        self[date(year, 4, 17)] = "Flag Day"
    
        # Manu'a Cession Day
        self[date(year, 7, 16)] = "Manu'a Cession Day"
    
        # Constitution Day (observed on following Monday if on weekend)
        constitution_day = date(year, 6, 1)
        if constitution_day.weekday() in (5, 6):  # Saturday or Sunday
            constitution_day += timedelta(days=(7 - constitution_day.weekday()))
        self[constitution_day] = "Constitution Day"


class AS(HolidaysAS):
    pass


class ASM(HolidaysAS):
    pass


class AmericanSamoa(HolidaysAS):
    pass
