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

from holidays.constants import JAN, MAR, JUL, AUG, NOV
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import IslamicHolidays, InternationalHolidays


class Morocco(HolidayBase, InternationalHolidays, IslamicHolidays):
    """
    Moroccan holidays
    Note that holidays falling on a sunday is "lost",
    it will not be moved to another day to make up for the collision.

    Holidays after 2020: the following four moving date holidays whose exact
    date is announced yearly are estimated (and so denoted):
    - Eid El Fetr
    - Eid El Adha
    - 1er Moharram
    - Aid al Mawlid Annabawi
    Primary sources:
    https://fr.wikipedia.org/wiki/F%C3%AAtes_et_jours_f%C3%A9ri%C3%A9s_au_Maroc
    https://www.mmsp.gov.ma/fr/pratiques.aspx?id=38
    """

    country = "MA"

    def __init__(self, *args, **kwargs):
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        """TODO: Implement this function"""
        super()._populate(year)

        # Fixed date holidays
        self._add_new_years_day("Nouvel an - Premier janvier")

        if year >= 1944:
            self._add_holiday(
                "Manifeste de l'Indépendance",
                JAN, 11,
            )

        self._add_labor_day("Fête du Travail")

        if year >= 1961:
            # Current king's ascension to the throne is July 30
            # But observed on July 31 if July 30 is a Sunday
            dt = (JUL, 30)
            if self._is_sunday(*dt):
                dt = (JUL, 31)
            self._add_holiday("Fête du Trône", *dt)

        if year >= 1979:
            self._add_holiday(
                "Journée nationale de Oued Ed-Dahab",
                AUG, 14,
            )

        if year >= 1953:
            self._add_holiday(
                "Fête de la Révolution du Roi et du Peuple",
                AUG, 20,
            )

        if year >= 1956:
            self._add_holiday(
                "Fête de la Jeunesse",
                AUG, 21,
            )

        if year >= 1975:
            self._add_holiday(
                "Anniversaire de la Marche verte",
                NOV, 6,
            )

        if year >= 1956:
            self._add_holiday(
                "Fête de l'Indépendance",
                NOV, 18,
            )

        # Islamic holidays (estimated)
        # Eid al-Fitr (1 day)
        self._add_eid_al_fitr_day("Eid al-Fitr* (*estimated)")
        # Eid al-Adha (1 day)
        self._add_eid_al_adha_day("Eid al-Adha* (*estimated)")
        # Islamic New Year (1 day)
        self._add_islamic_new_year_day("1er Moharram* (*estimated)")
        # Prophet's Birthday (1 day)
        self._add_mawlid_day("Aid al Mawlid Annabawi* (*estimated)")


class MA(Morocco):
    pass


class MOR(Morocco):
    pass
