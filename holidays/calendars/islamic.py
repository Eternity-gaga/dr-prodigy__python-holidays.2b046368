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
from typing import Iterable, Tuple

from holidays.calendars.custom import _CustomCalendar
from holidays.constants import JAN, FEB, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC
from holidays.helpers import _normalize_tuple

ASHURA = "ASHURA"
EID_AL_ADHA = "EID_AL_ADHA"
EID_AL_FITR = "EID_AL_FITR"
HARI_HOL_JOHOR = "HARI_HOL_JOHOR"
HIJRI_NEW_YEAR = "HIJRI_NEW_YEAR"
ISRA_AND_MIRAJ = "ISRA_AND_MIRAJ"
MAWLID = "MAWLID"
NUZUL_AL_QURAN = "NUZUL_AL_QURAN"
RAMADAN_BEGINNING = "RAMADAN_BEGINNING"


class _IslamicLunar:
    # ... (existing class variables remain the same)

    def _get_holiday(self, holiday: str, year: int) -> Iterable[Tuple[date, bool]]:
        """Get holiday dates for a given holiday name and year."""
        holiday_dates = getattr(self, f"{holiday}_DATES", None)
        if holiday_dates is None:
            return tuple()

        dates = holiday_dates.get(year, tuple())
        if not dates:
            return tuple()

        if isinstance(dates[0], tuple):
            # Multiple dates for this year
            return tuple((date(year, month, day), False) for month, day in dates)
        else:
            # Single date for this year
            month, day = dates
            return ((date(year, month, day), False),)

    def ashura_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Ashura dates for the given year."""
        return self._get_holiday("ASHURA", year)

    def eid_al_adha_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Eid al-Adha dates for the given year."""
        return self._get_holiday("EID_AL_ADHA", year)

    def eid_al_fitr_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Eid al-Fitr dates for the given year."""
        return self._get_holiday("EID_AL_FITR", year)

    def hari_hol_johor_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Hari Hol Johor dates for the given year."""
        return self._get_holiday("HARI_HOL_JOHOR", year)

    def hijri_new_year_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Hijri New Year dates for the given year."""
        return self._get_holiday("HIJRI_NEW_YEAR", year)

    def isra_and_miraj_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Isra and Miraj dates for the given year."""
        return self._get_holiday("ISRA_AND_MIRAJ", year)

    def mawlid_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Mawlid dates for the given year."""
        return self._get_holiday("MAWLID", year)

    def nuzul_al_quran_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Nuzul al-Quran dates for the given year."""
        return self._get_holiday("NUZUL_AL_QURAN", year)

    def ramadan_beginning_dates(self, year: int) -> Iterable[Tuple[date, bool]]:
        """Return Ramadan beginning dates for the given year."""
        return self._get_holiday("RAMADAN_BEGINNING", year)


class _CustomIslamicCalendar(_CustomCalendar, _IslamicLunar):
    pass
