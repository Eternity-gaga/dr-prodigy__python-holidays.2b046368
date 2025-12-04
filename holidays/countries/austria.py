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

from holidays.constants import OCT, NOV
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class Austria(HolidayBase, ChristianHolidays, InternationalHolidays):
    country = 'AT'
    default_language = 'de'
    supported_languages = 'de', 'en_US', 'uk'
    subdivisions = '1', '2', '3', '4', '5', '6', '7', '8', '9'

    def __init__(self, *args, **kwargs) -> None:
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day
        self._add_new_years_day(tr("Neujahr"))

        # Epiphany
        self._add_epiphany_day(tr("Heilige Drei Könige"))

        # Easter Monday
        self._add_easter_monday(tr("Ostermontag"))

        # Labor Day
        self._add_labor_day(tr("Staatsfeiertag"))

        # Ascension Day
        self._add_ascension_thursday(tr("Christi Himmelfahrt"))

        # Whit Monday
        self._add_whit_monday(tr("Pfingstmontag"))

        # Corpus Christi
        self._add_corpus_christi_day(tr("Fronleichnam"))

        # Assumption Day
        self._add_assumption_of_mary_day(tr("Mariä Himmelfahrt"))

        # National Day
        self._add_holiday(tr("Nationalfeiertag"), OCT, 26)

        # All Saints' Day
        self._add_all_saints_day(tr("Allerheiligen"))

        # Immaculate Conception
        self._add_immaculate_conception_day(tr("Mariä Empfängnis"))

        # Christmas Day
        self._add_christmas_day(tr("Christtag"))

        # St. Stephen's Day
        self._add_christmas_day_two(tr("Stefanitag"))

        # Regional holidays
        if self.subdiv == "1":  # Burgenland
            self._add_whit_sunday(tr("Pfingstsonntag"))
            self._add_holiday(tr("St. Martin"), NOV, 11)
        elif self.subdiv == "2":  # Carinthia
            self._add_holiday(tr("Josef der Arbeiter"), MAR, 19)
            self._add_holiday(tr("Tag der Volksabstimmung"), OCT, 10)
        elif self.subdiv == "3":  # Lower Austria
            self._add_holiday(tr("Leopold"), NOV, 15)
        elif self.subdiv == "4":  # Upper Austria
            self._add_holiday(tr("Florian"), MAY, 4)
        elif self.subdiv == "5":  # Salzburg
            self._add_holiday(tr("Rupert"), SEP, 24)
        elif self.subdiv == "6":  # Styria
            self._add_holiday(tr("Tag der Volkserhebung"), JUL, 20)
        elif self.subdiv == "7":  # Tyrol
            self._add_holiday(tr("Josef der Arbeiter"), MAR, 19)
        elif self.subdiv == "8":  # Vorarlberg
            self._add_holiday(tr("Josef der Arbeiter"), MAR, 19)
            self._add_holiday(tr("Maria Geburt"), SEP, 8)
        elif self.subdiv == "9":  # Vienna
            self._add_holiday(tr("Leopold"), NOV, 15)


class AT(Austria):
    pass


class AUT(Austria):
    pass
