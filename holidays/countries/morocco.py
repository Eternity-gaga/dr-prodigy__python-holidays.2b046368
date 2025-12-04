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
    country = 'MA'

    def __init__(self, *args, **kwargs):
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # Fixed date holidays
        self._add_new_years_day("Nouvel an - Premier janvier")

        if year >= 1944:
            self._add_holiday_jan_11("Manifeste de l'Indépendance")

        if year >= 1960:
            self._add_labor_day("Fête du Travail")

        if year >= 2000:
            self._add_holiday_jul_30("Fête du Trône")

        if year >= 1976:
            self._add_holiday_aug_14("Journée d'Oued Ed-Dahab")

        if year >= 1956:
            self._add_holiday_aug_20("Journée de la Révolution du Roi et du Peuple")

        if year >= 1956:
            self._add_holiday_aug_21("Fête de la Jeunesse")

        if year >= 1975:
            self._add_holiday_nov_6("Journée de la Marche Verte")

        if year >= 1956:
            self._add_holiday_nov_18("Fête de l'Indépendance")

        # Islamic holidays (estimated dates)
        self._add_eid_al_fitr_day("Eid al-Fitr")
        self._add_eid_al_fitr_day_two("Eid al-Fitr")
        self._add_eid_al_adha_day("Eid al-Adha")
        self._add_eid_al_adha_day_two("Eid al-Adha")
        self._add_eid_al_adha_day_three("Eid al-Adha")
        self._add_islamic_new_year_day("Nouvel an musulman")
        self._add_mawlid_day("Eid al-Mawlid")


class MA(Morocco):
    pass


class MOR(Morocco):
    pass
