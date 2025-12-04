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

from datetime import timedelta as td
from gettext import gettext as tr

from holidays.calendars import KHMER_CALENDAR
from holidays.constants import JAN, APR, MAY, JUN, AUG, SEP, OCT, NOV, DEC
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import InternationalHolidays, ThaiCalendarHolidays


class Cambodia(HolidayBase, InternationalHolidays, ThaiCalendarHolidays):
    """
    A subclass of :py:class:`HolidayBase` representing public holidays
    in Cambodia.

    References:

    - Based on: https://www.nbc.gov.kh/english/news_and_events/official_holiday.php
                https://www.nbc.gov.kh/news_and_events/official_holiday.php
                https://en.wikipedia.org/wiki/Public_holidays_in_Cambodia

    - Checked with: https://asean.org/wp-content/uploads/2021/12/ASEAN-National-Holidays-2022.pdf  # noqa: E501
                    https://asean.org/wp-content/uploads/2022/12/ASEAN-Public-Holidays-2023.pdf  # noqa: E501
                    https://www.timeanddate.com/holidays/cambodia/

    Limitations:

    - Cambodian holidays only works from 1993 onwards.

    - Exact Public Holidays as per Cambodia's Official Gazette are only
      available from 2015 onwards.

    - Cambodian Lunar Calendar Holidays only work from 1941 (B.E. 2485) onwards
      until 2057 (B.E. 2601) as we only have Thai year-type data for
      cross-checking until then for Cambodian Buddhist Holidays.


    Country created by: `PPsyrius <https://github.com/PPsyrius>`__

    Country maintained by: `PPsyrius <https://github.com/PPsyrius>`__
    """
    country = 'KH'
    default_language = 'km'
    sangkranta_in_lieu_covid = tr(
        'ថ្ងៃឈប់សម្រាកសងជំនួសឲ្យពិធីបុណ្យចូលឆ្នាំថ្មីប្រពៃណីជាតិ')
    special_in_lieu_holidays = tr('ថ្ងៃឈប់សម្រាកសងជំនួស')
    special_holidays = {(2016): ((MAY, 2, special_in_lieu_holidays), (MAY, 
        16, special_in_lieu_holidays)), (2018): (MAY, 21,
        special_in_lieu_holidays), (2019): (SEP, 30,
        special_in_lieu_holidays), (2020): ((MAY, 11,
        special_in_lieu_holidays), (AUG, 17, sangkranta_in_lieu_covid), (
        AUG, 18, sangkranta_in_lieu_covid), (AUG, 19,
        sangkranta_in_lieu_covid), (AUG, 20, sangkranta_in_lieu_covid), (
        AUG, 21, sangkranta_in_lieu_covid))}
    supported_languages = 'en_US', 'km', 'th'

    def __init__(self, *args, **kwargs):
        InternationalHolidays.__init__(self)
        ThaiCalendarHolidays.__init__(self, KHMER_CALENDAR)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        if year <= 1992:
            return None

        # Fixed date holidays
        # International New Year's Day
        self._add_new_years_day(tr("ទិវាចូលឆ្នាំសាកល"))

        # Victory Over Genocide Day
        self._add_holiday(tr("ទិវាជ័យជម្នះលើរបបប្រល័យពូជសាសន៍"), JAN, 7)

        # International Women's Day
        self._add_womens_day(tr("ទិវានារីអន្តរជាតិ"))

        # Khmer New Year (3 days)
        name = tr("ពិធីបុណ្យចូលឆ្នាំថ្មីប្រពៃណីជាតិ")
        apr_14 = self._add_holiday(name, APR, 14)
        apr_15 = self._add_holiday(name, APR, 15)
        apr_16 = self._add_holiday(name, APR, 16)

        # International Labor Day
        self._add_labor_day(tr("ទិវាពលកម្មអន្តរជាតិ"))

        # Royal Ploughing Ceremony
        self._add_thai_calendar_holiday(
            tr("ព្រះរាជពិធីច្រត់ព្រះនង្គ័ល"), MAY, 4
        )

        # King's Birthday
        self._add_holiday(tr("ព្រះរាជពិធីបុណ្យចម្រើនព្រះជន្មព្រះករុណាព្រះបាទសម្តេចព្រះបរមនាថ នរោត្តម សីហមុនី"), MAY, 14)

        # International Children's Day
        self._add_holiday(tr("ទិវាកុមារអន្តរជាតិ"), JUN, 1)

        # Queen Mother's Birthday
        self._add_holiday(tr("ព្រះរាជពិធីបុណ្យចម្រើនព្រះជន្មសម្តេចព្រះមហាក្សត្រីនរោត្តម មុនីនាថ សីហនុ"), JUN, 18)

        # Constitution Day
        self._add_holiday(tr("ទិវាប្រកាសរដ្ឋធម្មនុញ្ញ"), SEP, 24)

        # Pchum Ben (15th day of 10th month)
        name = tr("ពិធីបុណ្យភ្ជុំបិណ្ឌ")
        self._add_thai_calendar_holiday(name, OCT, 15)

        # Paris Peace Agreement Day
        self._add_holiday(tr("ទិវារំលឹកអនុស្សាវរីយ៍អំពីកិច្ចព្រមព្រៀងសន្តិភាពទីក្រុងប៉ារីស"), OCT, 23)

        # King's Coronation Day
        self._add_holiday(tr("ព្រះរាជពិធីគ្រងព្រះបរមរាជសម្បត្តិរបស់ព្រះករុណាព្រះបាទសម្តេចព្រះបរមនាថ នរោត្តម សីហមុនី"), OCT, 29)

        # Independence Day
        self._add_holiday(tr("ទិវាបុណ្យឯករាជ្យជាតិ"), NOV, 9)

        # Water Festival (3 days)
        name = tr("ព្រះរាជពិធីបុណ្យអុំទូក បណ្តែតប្រទីប និងសំពះព្រះខែ")
        nov_14 = self._add_thai_calendar_holiday(name, NOV, 15)
        nov_15 = self._add_thai_calendar_holiday(name, NOV, 16)
        nov_16 = self._add_thai_calendar_holiday(name, NOV, 17)

        # Special in-lieu holidays
        for month, day, name in self.special_holidays.get(year, ()):
            self._add_holiday(name, month, day)


class KH(Cambodia):
    pass


class KHM(Cambodia):
    pass
