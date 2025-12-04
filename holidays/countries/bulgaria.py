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

from dateutil.easter import EASTER_ORTHODOX, easter

from holidays.constants import JAN, MAR, MAY, SEP, NOV, DEC
from holidays.holiday_base import HolidayBase


class Bulgaria(HolidayBase):
    """
    Official holidays in Bulgaria in their current form. This class does not
    any return holidays before 1990, as holidays in the People's Republic of
    Bulgaria and earlier were different.

    Most holidays are fixed and if the date falls on a Saturday or a Sunday,
    the following Monday is a non-working day. The exceptions are (1) the
    Easter holidays, which are always a consecutive Friday, Saturday, and
    Sunday; and (2) the National Awakening Day which, while an official holiday
    and a non-attendance day for schools, is still a working day.

    Sources (Bulgarian):
    - http://lex.bg/laws/ldoc/1594373121
    - https://www.parliament.bg/bg/24
    - https://kik-info.com/spravochnik/calendar/2021/

    Sources (English):
    - https://en.wikipedia.org/wiki/Public_holidays_in_Bulgaria
    """
    country = 'BG'
    default_language = 'bg'
    supported_languages = 'bg', 'en_US'

    def _populate(self, year):
        super()._populate(year)
        
        if year < 1990:
            return
            
        # New Year's Day (Jan 1)
        name = tr("Нова година")
        self._add_holiday(name, JAN, 1)
        
        # Liberation Day (Mar 3)
        name = tr("Ден на Освобождението на България от османско иго")
        self._add_holiday(name, MAR, 3)
        
        # International Workers' Day (May 1)
        name = tr("Ден на труда и на международната работническа солидарност")
        self._add_holiday(name, MAY, 1)
        
        # Saint George's Day (May 6)
        name = tr("Гергьовден, Ден на храбростта и Българската армия")
        self._add_holiday(name, MAY, 6)
        
        # Bulgarian Education and Culture and Slavonic Literature Day (May 24)
        name = tr("Ден на българската просвета и култура и на славянската писменост")
        self._add_holiday(name, MAY, 24)
        
        # Unification Day (Sep 6)
        name = tr("Ден на Съединението")
        self._add_holiday(name, SEP, 6)
        
        # Independence Day (Sep 22)
        name = tr("Ден на Независимостта на България")
        self._add_holiday(name, SEP, 22)
        
        # National Awakening Day (Nov 1) - working day
        name = tr("Ден на народните будители")
        self._add_holiday(name, NOV, 1)
        # Remove it from non-working days
        if (year, NOV, 1) in self:
            self.pop((year, NOV, 1))
        
        # Christmas (Dec 24-26)
        name = tr("Коледа")
        self._add_holiday(name, DEC, 24)
        self._add_holiday(name, DEC, 25)
        self._add_holiday(name, DEC, 26)
        
        # Easter holidays (Orthodox)
        easter_date = easter(year, method=EASTER_ORTHODOX)
        
        # Good Friday
        name = tr("Разпети петък")
        self._add_holiday(name, easter_date + td(days=-2))
        
        # Holy Saturday
        name = tr("Велика събота")
        self._add_holiday(name, easter_date + td(days=-1))
        
        # Easter Sunday
        name = tr("Великден")
        self._add_holiday(name, easter_date)
        
        # Easter Monday
        name = tr("Велики понеделник")
        self._add_holiday(name, easter_date + td(days=+1))
        
        # For fixed date holidays that fall on weekend, add next Monday
        for dt in sorted(self.keys()):
            if dt.year == year and dt.month in (JAN, MAR, MAY, SEP, DEC) and dt.weekday() >= 5:
                name = tr("Неработен ден")
                self._add_holiday(name, dt + td(days=7 - dt.weekday()))


class BG(Bulgaria):
    pass


class BLG(Bulgaria):
    pass
