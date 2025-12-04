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

from gettext import gettext as tr

from holidays.calendars import JULIAN_CALENDAR
from holidays.constants import MAR, MAY, SEP
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays, IslamicHolidays

# Ethiopian holidays are estimated: it is common for the day to be pushed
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


class Ethiopia(HolidayBase, ChristianHolidays, InternationalHolidays,
    IslamicHolidays):
    country = 'ET'
    default_language = 'am'
    estimated_label = tr('%s* (*ግምት)')
    supported_languages = 'am', 'ar', 'en_US'

    @staticmethod
    def _is_leap_year(year):
        """
        Ethiopian leap years are coincident with leap years in the Gregorian
        calendar until the end of February 2100. It starts earlier from new
        year of western calendar.
        Ethiopian leap year starts on Sep 11, so it has an effect on
        holidays between Sep 11 and Jan 1. Therefore, here on the following
        function we intentionally add 1 to the leap year to offset the
        difference.
        """
        return (year + 1) % 4 == 0 and ((year + 1) % 100 != 0 or (year + 1) % 400 == 0)

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self, JULIAN_CALENDAR)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # Fixed date holidays
        self._add_new_years_day(tr("አዲስ ዓመት በዓል"))
        self._add_holiday(tr("የተርካ ስቅለት"), MAR, 2)
        self._add_holiday(tr("አድዋ ድል"), MAR, 2)
        self._add_labor_day(tr("የሰራተኞች ቀን"))
        self._add_holiday(tr("የድል ቀን"), MAY, 5)
        self._add_holiday(tr("የአብይ አገር ወራሾች ቀን"), MAY, 28)
        
        # Christian holidays
        self._add_good_friday(tr("ስቅለት"))
        self._add_easter_sunday(tr("ፋሲካ"))
        self._add_easter_monday(tr("ፋሲካ ሰኞ"))
        self._add_christmas_day(tr("ገና"))
        self._add_epiphany_day(tr("ጥምቀት"))
        
        # Islamic holidays (estimated)
        self._add_eid_al_fitr_day(tr("ኢድ አልፈጥር*"))
        self._add_eid_al_adha_day(tr("ኢድ አልአድሓ*"))
        self._add_arafah_day(tr("የአረፋ ቀን*"))
        self._add_mawlid_day(tr("መውሊድ ነቢ*"))


class ET(Ethiopia):
    pass


class ETH(Ethiopia):
    pass
