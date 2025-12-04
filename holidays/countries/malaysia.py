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

from holidays.calendars import (
    _CustomBuddhistCalendar,
    _CustomChineseCalendar,
    _CustomHinduCalendar,
    _CustomIslamicCalendar,
    _get_nth_weekday_of_month,
)
from holidays.constants import (
    JAN,
    FEB,
    MAR,
    APR,
    MAY,
    JUN,
    JUL,
    AUG,
    SEP,
    OCT,
    NOV,
    DEC,
    MON,
    FRI,
    SAT,
    SUN,
)
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import (
    BuddhistCalendarHolidays,
    ChineseCalendarHolidays,
    ChristianHolidays,
    HinduCalendarHolidays,
    InternationalHolidays,
    IslamicHolidays,
)


class Malaysia(HolidayBase, BuddhistCalendarHolidays,
    ChineseCalendarHolidays, ChristianHolidays, HinduCalendarHolidays,
    InternationalHolidays, IslamicHolidays):
    country = 'MY'
    special_holidays = {(1999): (NOV, 29,
        'Malaysia General Election Holiday'), (2018): (MAY, 9,
        'Malaysia General Election Holiday'), (2019): (JUL, 30,
        'Installation of New King')}
    subdivisions = ('JHR', 'KDH', 'KTN', 'KUL', 'LBN', 'MLK', 'NSN', 'PHG',
        'PJY', 'PLS', 'PNG', 'PRK', 'SBH', 'SGR', 'SWK', 'TRG')

    def __init__(self, *args, **kwargs) -> None:
        BuddhistCalendarHolidays.__init__(self)
        ChineseCalendarHolidays.__init__(self)
        ChristianHolidays.__init__(self)
        HinduCalendarHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day
        if year >= 1970:
            self[date(year, JAN, 1)] = "New Year's Day"

        # Chinese New Year (2 days)
        name = "Chinese New Year"
        self[date(year, *self._get_chinese_new_year(year))] = name
        self[date(year, *self._get_chinese_new_year(year)) + td(days=1)] = name

        # Federal Territory Day
        if year >= 1974 and self.subdiv in {"KUL", "LBN", "PJY"}:
            self[date(year, FEB, 1)] = "Federal Territory Day"

        # Labour Day
        if year >= 1972:
            self[date(year, MAY, 1)] = "Labour Day"

        # Wesak Day
        if year >= 1960:
            self[date(year, *self._get_vesak_may_date(year))] = "Wesak Day"

        # King's Birthday
        if year >= 1960:
            self[date(year, JUN, 1)] = "King's Birthday"

        # National Day
        if year >= 1957:
            self[date(year, AUG, 31)] = "National Day"

        # Malaysia Day
        if year >= 2010:
            self[date(year, SEP, 16)] = "Malaysia Day"

        # Christmas Day
        self[date(year, DEC, 25)] = "Christmas Day"

        # Islamic Holidays
        # Hari Raya Puasa (2 days)
        name = "Hari Raya Puasa"
        self[date(year, *self._get_eid_al_fitr_date(year))] = name
        self[date(year, *self._get_eid_al_fitr_date(year)) + td(days=1)] = name

        # Hari Raya Haji
        self[date(year, *self._get_eid_al_adha_date(year))] = "Hari Raya Haji"

        # Islamic New Year
        self[date(year, *self._get_hijri_new_year_date(year))] = "Islamic New Year"

        # Prophet Muhammad's Birthday
        self[date(year, *self._get_mawlid_date(year))] = "Prophet Muhammad's Birthday"

        # State Holidays
        if self.subdiv == "JHR":
            # Sultan of Johor's Birthday
            self[date(year, MAR, 23)] = "Sultan of Johor's Birthday"
            # Hari Hol Johor
            self[date(year, *self._get_hol_johor_date(year))] = "Hari Hol Johor"

        elif self.subdiv == "KDH":
            # Hari Raya Aidiladha (2nd day)
            self[date(year, *self._get_eid_al_adha_date(year)) + td(days=1)] = "Hari Raya Haji Holiday"
            # Sultan of Kedah's Birthday
            self[date(year, JUN, 17)] = "Sultan of Kedah's Birthday"

        elif self.subdiv == "KTN":
            # Sultan of Kelantan's Birthday
            self[date(year, NOV, 11)] = "Sultan of Kelantan's Birthday"

        elif self.subdiv == "MLK":
            # Governor's Birthday
            self[date(year, AUG, 24)] = "Governor's Birthday"

        elif self.subdiv == "NSN":
            # Birthday of the Sultan of Negeri Sembilan
            self[date(year, JAN, 14)] = "Birthday of the Sultan of Negeri Sembilan"

        elif self.subdiv == "PHG":
            # Sultan of Pahang's Birthday
            self[date(year, MAY, 22)] = "Sultan of Pahang's Birthday"

        elif self.subdiv == "PRK":
            # Birthday of the Sultan of Perak
            self[date(year, NOV, 27)] = "Birthday of the Sultan of Perak"

        elif self.subdiv == "PLS":
            # Raja of Perlis' Birthday
            self[date(year, MAY, 17)] = "Raja of Perlis' Birthday"

        elif self.subdiv == "PNG":
            # Penang Governor's Birthday
            self[date(year, JUL, 7)] = "Penang Governor's Birthday"

        elif self.subdiv == "SBH":
            # Harvest Festival (2 days)
            self[date(year, MAY, 30)] = "Harvest Festival"
            self[date(year, MAY, 31)] = "Harvest Festival"

        elif self.subdiv == "SGR":
            # Sultan of Selangor's Birthday
            self[date(year, DEC, 11)] = "Sultan of Selangor's Birthday"

        elif self.subdiv == "SWK":
            # Gawai Dayak (2 days)
            self[date(year, JUN, 1)] = "Gawai Dayak"
            self[date(year, JUN, 2)] = "Gawai Dayak"

        elif self.subdiv == "TRG":
            # Sultan of Terengganu's Birthday
            self[date(year, MAR, 26)] = "Sultan of Terengganu's Birthday"

        # Special holidays
        if year in self.special_holidays:
            for month, day, name in self.special_holidays[year]:
                self[date(year, month, day)] = name


class MY(Malaysia):
    pass


class MYS(Malaysia):
    pass


class MalaysiaBuddhistCalendar(_CustomBuddhistCalendar):
    VESAK_MAY_DATES = {
        2001: (MAY, 7),
        2002: (MAY, 27),
        2003: (MAY, 15),
        2004: (MAY, 3),
        2005: (MAY, 22),
        2006: (MAY, 12),
        2007: (MAY, 1),
        2008: (MAY, 19),
        2009: (MAY, 9),
        2010: (MAY, 28),
        2011: (MAY, 17),
        2012: (MAY, 5),
        2013: (MAY, 24),
        2014: (MAY, 13),
        2015: (MAY, 3),
        2016: (MAY, 21),
        2017: (MAY, 10),
        2018: (MAY, 29),
        2019: (MAY, 19),
        2020: (MAY, 7),
        2021: (MAY, 26),
        2022: (MAY, 15),
        2023: (MAY, 4),
    }


class MalaysiaChineseCalendar(_CustomChineseCalendar):
    LUNAR_NEW_YEAR_DATES = {
        2001: (JAN, 24),
        2002: (FEB, 12),
        2003: (FEB, 1),
        2004: (JAN, 22),
        2005: (FEB, 9),
        2006: (JAN, 29),
        2007: (FEB, 18),
        2008: (FEB, 7),
        2009: (JAN, 26),
        2010: (FEB, 14),
        2011: (FEB, 3),
        2012: (JAN, 23),
        2013: (FEB, 10),
        2014: (JAN, 31),
        2015: (FEB, 19),
        2016: (FEB, 8),
        2017: (JAN, 28),
        2018: (FEB, 16),
        2019: (FEB, 5),
        2020: (JAN, 25),
        2021: (FEB, 12),
        2022: (FEB, 1),
        2023: (JAN, 22),
    }


class MalaysiaHinduCalendar(_CustomHinduCalendar):
    DIWALI_DATES = {
        2001: (NOV, 14),
        2002: (NOV, 3),
        2003: (OCT, 23),
        2004: (NOV, 11),
        2005: (NOV, 1),
        2006: (OCT, 21),
        2007: (NOV, 8),
        2008: (OCT, 27),
        2009: (OCT, 17),
        2010: (NOV, 5),
        2011: (OCT, 26),
        2012: (NOV, 13),
        2013: (NOV, 2),
        2014: (OCT, 22),
        2015: (NOV, 10),
        2016: (OCT, 29),
        2017: (OCT, 18),
        2018: (NOV, 6),
        2019: (OCT, 27),
        2020: (NOV, 14),
        2021: (NOV, 4),
        2022: (OCT, 24),
        2023: (NOV, 12),
    }

    THAIPUSAM_DATES = {
        2018: (JAN, 31),
        2019: (JAN, 21),
        2020: (FEB, 8),
        2021: (JAN, 28),
        2022: (JAN, 18),
        2023: (FEB, 5),
        2024: (JAN, 25),
        2025: (FEB, 11),
        2026: (FEB, 1),
        2027: (JAN, 22),
    }


class MalaysiaIslamicCalendar(_CustomIslamicCalendar):
    EID_AL_ADHA_DATES = {
        2001: (MAR, 6),
        2002: (FEB, 23),
        2003: (FEB, 12),
        2004: (FEB, 2),
        2005: (JAN, 21),
        2006: ((JAN, 10), (DEC, 31)),
        2007: (DEC, 20),
        2008: (DEC, 9),
        2009: (NOV, 28),
        2010: (NOV, 17),
        2011: (NOV, 7),
        2012: (OCT, 26),
        2013: (OCT, 15),
        2014: (OCT, 5),
        2015: (SEP, 24),
        2016: (SEP, 12),
        2017: (SEP, 1),
        2018: (AUG, 22),
        2019: (AUG, 11),
        2020: (JUL, 31),
        2021: (JUL, 20),
        2022: (JUL, 10),
    }

    EID_AL_FITR_DATES = {
        2001: (DEC, 17),
        2002: (DEC, 6),
        2003: (NOV, 26),
        2004: (NOV, 14),
        2005: (NOV, 3),
        2006: (OCT, 24),
        2007: (OCT, 13),
        2008: (OCT, 1),
        2009: (SEP, 20),
        2010: (SEP, 10),
        2011: (AUG, 31),
        2012: (AUG, 19),
        2013: (AUG, 8),
        2014: (JUL, 28),
        2015: (JUL, 17),
        2016: (JUL, 6),
        2017: (JUN, 25),
        2018: (JUN, 15),
        2019: (JUN, 5),
        2020: (MAY, 24),
        2021: (MAY, 13),
        2022: (MAY, 2),
        2023: (APR, 22),
    }

    HARI_HOL_JOHOR_DATES = {
        2011: (JAN, 12),
        2012: ((JAN, 1), (DEC, 20)),
        2013: (DEC, 10),
        2014: (NOV, 29),
        2015: (NOV, 19),
        2016: (NOV, 7),
        2017: (OCT, 27),
        2018: (OCT, 15),
        2019: (OCT, 5),
        2020: (SEP, 24),
        2021: (SEP, 13),
        2022: (SEP, 3),
    }

    HIJRI_NEW_YEAR_DATES = {
        2001: (MAR, 26),
        2002: (MAR, 15),
        2003: (MAR, 5),
        2004: (FEB, 22),
        2005: (FEB, 10),
        2006: (JAN, 31),
        2007: (JAN, 20),
        2008: ((JAN, 10), (DEC, 29)),
        2009: (DEC, 18),
        2010: (DEC, 8),
        2011: (NOV, 27),
        2012: (NOV, 15),
        2013: (NOV, 5),
        2014: (OCT, 25),
        2015: (OCT, 14),
        2016: (OCT, 2),
        2017: (SEP, 22),
        2018: (SEP, 11),
        2019: (SEP, 1),
        2020: (AUG, 20),
        2021: (AUG, 10),
        2022: (JUL, 30),
    }

    ISRA_AND_MIRAJ_DATES = {
        2001: (OCT, 15),
        2002: (OCT, 4),
        2003: (SEP, 24),
        2004: (SEP, 12),
        2005: (SEP, 1),
        2006: (AUG, 22),
        2007: (AUG, 11),
        2008: (JUL, 31),
        2009: (JUL, 20),
        2010: (JUL, 9),
        2011: (JUN, 29),
        2012: (JUN, 17),
        2013: (JUN, 6),
        2014: (MAY, 27),
        2015: (MAY, 16),
        2016: (MAY, 5),
        2017: (APR, 24),
        2018: (APR, 14),
        2019: (APR, 3),
        2020: (MAR, 22),
        2021: (MAR, 11),
        2022: (MAR, 1),
        2023: (FEB, 18),
    }

    MAWLID_DATES = {
        2001: (JUN, 4),
        2002: (MAY, 24),
        2003: (MAY, 14),
        2004: (MAY, 2),
        2005: (APR, 21),
        2006: (APR, 11),
        2007: (MAR, 31),
        2008: (MAR, 20),
        2009: (MAR, 9),
        2010: (FEB, 26),
        2011: (FEB, 16),
        2012: (FEB, 5),
        2013: (JAN, 24),
        2014: (JAN, 14),
        2015: ((JAN, 3), (DEC, 24)),
        2016: (DEC, 12),
        2017: (DEC, 1),
        2018: (NOV, 20),
        2019: (NOV, 9),
        2020: (OCT, 29),
        2021: (OCT, 19),
        2022: (OCT, 10),
    }
    NUZUL_AL_QURAN_DATES = {
        2001: (DEC, 3),
        2002: (NOV, 22),
        2003: (NOV, 12),
        2004: (NOV, 1),
        2005: (OCT, 21),
        2006: (OCT, 10),
        2007: (SEP, 29),
        2008: (SEP, 18),
        2009: (SEP, 7),
        2010: (AUG, 27),
        2011: (AUG, 17),
        2012: (AUG, 5),
        2013: (JUL, 25),
        2014: (JUL, 15),
        2015: (JUL, 4),
        2016: (JUN, 22),
        2017: (JUN, 12),
        2018: (JUN, 2),
        2019: (MAY, 22),
        2020: (MAY, 10),
        2021: (APR, 29),
        2022: (APR, 19),
        2023: (APR, 8),
    }

    RAMADAN_BEGINNING_DATES = {
        2001: (NOV, 17),
        2002: (NOV, 6),
        2003: (OCT, 27),
        2004: (OCT, 16),
        2005: (OCT, 5),
        2006: (SEP, 24),
        2007: (SEP, 13),
        2008: (SEP, 2),
        2009: (AUG, 22),
        2010: (AUG, 11),
        2011: (AUG, 1),
        2012: (JUL, 20),
        2013: (JUL, 9),
        2014: (JUN, 29),
        2015: (JUN, 18),
        2016: (JUN, 7),
        2017: (MAY, 27),
        2018: (MAY, 17),
        2019: (MAY, 6),
        2020: (APR, 24),
        2021: (APR, 13),
        2022: (APR, 3),
        2023: (MAR, 23),
    }
