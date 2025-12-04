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

from holidays.constants import MAR, APR, MAY, JUN, JUL, SEP, OCT, NOV, DEC
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class France(HolidayBase, ChristianHolidays, InternationalHolidays):
    """Official French holidays.

    Some provinces have specific holidays, only those are included in the
    PROVINCES, because these provinces have different administrative status,
    which makes it difficult to enumerate.

    For religious holidays usually happening on Sundays (Easter, Pentecost),
    only the following Monday is considered a holiday.

    Primary sources:
        https://fr.wikipedia.org/wiki/Fêtes_et_jours_fériés_en_France
        https://www.service-public.fr/particuliers/vosdroits/F2405
    """
    country = 'FR'
    default_language = 'fr'
    supported_languages = 'en_US', 'fr', 'uk'
    subdivisions = ('BL', 'GES', 'GP', 'GY', 'MF', 'MQ', 'NC', 'PF', 'RE',
        'WF', 'YT')
    _deprecated_subdivisions = ('Alsace-Moselle', 'Guadeloupe', 'Guyane',
        'La Réunion', 'Martinique', 'Mayotte', 'Métropole',
        'Nouvelle-Calédonie', 'Polynésie Française', 'Saint-Barthélémy',
        'Saint-Martin', 'Wallis-et-Futuna')

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day
        self._add_new_years_day(tr("Jour de l'an"))

        # Easter Monday
        self._add_easter_monday(tr("Lundi de Pâques"))

        # Labor Day
        self._add_labor_day(tr("Fête du Travail"))

        # Victory in Europe Day
        if year >= 1945:
            self._add_holiday_may_8(tr("Fête de la Victoire"))

        # Ascension Day
        self._add_ascension_thursday(tr("Ascension"))

        # Whit Monday
        self._add_whit_monday(tr("Lundi de Pentecôte"))

        # Bastille Day
        self._add_holiday_jul_14(tr("Fête nationale"))

        # Assumption Day
        self._add_assumption_of_mary_day(tr("Assomption"))

        # All Saints' Day
        self._add_all_saints_day(tr("Toussaint"))

        # Armistice Day
        self._add_armistice_day(tr("Armistice"))

        # Christmas Day
        self._add_christmas_day(tr("Noël"))

        # Add subdivision holidays
        if self.subdiv == "BL":
            self._add_subdiv_bl_holidays()
        elif self.subdiv == "GES":
            self._add_subdiv_ges_holidays()
        elif self.subdiv == "GP":
            self._add_subdiv_gp_holidays()
        elif self.subdiv == "GY":
            self._add_subdiv_gy_holidays()
        elif self.subdiv == "MF":
            self._add_subdiv_mf_holidays()
        elif self.subdiv == "MQ":
            self._add_subdiv_mq_holidays()
        elif self.subdiv == "NC":
            self._add_subdiv_nc_holidays()
        elif self.subdiv == "PF":
            self._add_subdiv_pf_holidays()
        elif self.subdiv == "RE":
            self._add_subdiv_re_holidays()
        elif self.subdiv == "WF":
            self._add_subdiv_wf_holidays()
        elif self.subdiv == "YT":
            self._add_subdiv_yt_holidays()

    def _add_subdiv_bl_holidays(self):
        pass

    def _add_subdiv_ges_holidays(self):
        pass

    def _add_subdiv_gp_holidays(self):
        pass

    def _add_subdiv_gy_holidays(self):
        pass

    def _add_subdiv_mf_holidays(self):
        pass

    def _add_subdiv_mq_holidays(self):
        pass

    def _add_subdiv_nc_holidays(self):
        pass

    def _add_subdiv_pf_holidays(self):
        pass

    def _add_subdiv_re_holidays(self):
        pass

    def _add_subdiv_wf_holidays(self):
        pass

    def _add_subdiv_yt_holidays(self):
        pass


class FR(France):
    """FR is also used by dateutil (Friday), so be careful with this one."""

    pass


class FRA(France):
    pass
