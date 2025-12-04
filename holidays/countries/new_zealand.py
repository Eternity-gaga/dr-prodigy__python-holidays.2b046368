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

from holidays.calendars import _get_nth_weekday_from, _get_nth_weekday_of_month
from holidays.constants import JAN, FEB, MAR, APR, JUN, JUL, SEP, OCT, NOV, DEC, MON, TUE, WED
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays


class NewZealand(HolidayBase, ChristianHolidays, InternationalHolidays):
    country = 'NZ'
    special_holidays = {(2022): ((SEP, 26, 'Queen Elizabeth II Memorial Day'),)
        }
    subdivisions = ('AUK', 'BOP', 'CAN', 'CIT', 'GIS', 'HKB', 'MBH', 'MWT',
        'NSN', 'NTL', 'OTA', 'STL', 'TAS', 'TKI', 'WGN', 'WKO', 'WTC')
    _deprecated_subdivisions = ('Auckland', 'Canterbury', 'Chatham Islands',
        "Hawke's Bay", 'Marlborough', 'Nelson', 'New Plymouth', 'Northland',
        'Otago', 'South Canterbury', 'STC', 'Southland', 'Taranaki',
        'Waitangi', 'Wellington', 'West Coast', 'Westland', 'WTL')

    def _get_nearest_monday(self, dt: date) -> date:
        """Return the nearest Monday to a given date."""
        if dt.weekday() == MON:
            return dt
        delta = MON - dt.weekday()
        if delta > 3:  # if closer to previous Monday
            delta -= 7
        elif delta < -3:  # if closer to next Monday
            delta += 7
        return dt + td(days=delta)

    def _add_observed(self, dt: date, days: int = +1) -> None:
        """Add observed dates for holidays that fall on weekends."""
        if self.observed and self._is_weekend(dt):
            observed_date = dt + td(days=days)
            while observed_date in self or self._is_weekend(observed_date):
                observed_date += td(days=1)
            self[observed_date] = f"{self[dt]} (Observed)"
            if days == +2:
                self[dt + td(days=1)] = f"{self[dt]} (Observed)"

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _populate(self, year):
        super()._populate(year)

        # New Year's Day and Day after New Year's
        jan_1 = date(year, JAN, 1)
        self[jan_1] = "New Year's Day"
        self._add_observed(jan_1)

        jan_2 = date(year, JAN, 2)
        self[jan_2] = "Day after New Year's Day"
        self._add_observed(jan_2, days=+2)

        # Waitangi Day
        feb_6 = date(year, FEB, 6)
        self[feb_6] = "Waitangi Day"
        if year >= 2014:
            self._add_observed(feb_6)

        # ANZAC Day
        apr_25 = date(year, APR, 25)
        self[apr_25] = "ANZAC Day"
        if year >= 2014:
            self._add_observed(apr_25)

        # Queen's Birthday (first Monday in June)
        self[self._get_nth_weekday_of_month(1, MON, JUN, year)] = "Queen's Birthday"

        # Labour Day (fourth Monday in October)
        self[self._get_nth_weekday_of_month(4, MON, OCT, year)] = "Labour Day"

        # Christmas Day and Boxing Day
        dec_25 = date(year, DEC, 25)
        dec_26 = date(year, DEC, 26)
        self[dec_25] = "Christmas Day"
        self[dec_26] = "Boxing Day"
        self._add_observed(dec_25)
        self._add_observed(dec_26, days=+2)

        # Special holidays
        if year in self.special_holidays:
            for month, day, name in self.special_holidays[year]:
                self[date(year, month, day)] = name

        # Provincial Anniversary Days
        if self.subdiv == "AUK":
            self._add_subdiv_auk_holidays()
        elif self.subdiv == "CAN":
            self._add_subdiv_can_holidays()
        elif self.subdiv == "CIT":
            self._add_subdiv_cit_holidays()
        elif self.subdiv == "HKB":
            self._add_subdiv_hkb_holidays()
        elif self.subdiv == "MBH":
            self._add_subdiv_mbh_holidays()
        elif self.subdiv == "NSN":
            self._add_subdiv_nsn_holidays()
        elif self.subdiv == "NTL":
            self._add_subdiv_ntl_holidays()
        elif self.subdiv == "OTA":
            self._add_subdiv_ota_holidays()
        elif self.subdiv == "STC":
            self._add_subdiv_stc_holidays()
        elif self.subdiv == "STL":
            self._add_subdiv_stl_holidays()
        elif self.subdiv == "TKI":
            self._add_subdiv_tki_holidays()
        elif self.subdiv == "WGN":
            self._add_subdiv_wgn_holidays()
        elif self.subdiv == "WTC":
            self._add_subdiv_wtc_holidays()

    def _add_subdiv_auk_holidays(self):
        pass

    def _add_subdiv_can_holidays(self):
        pass

    def _add_subdiv_cit_holidays(self):
        pass

    def _add_subdiv_hkb_holidays(self):
        pass

    def _add_subdiv_mbh_holidays(self):
        pass

    def _add_subdiv_nsn_holidays(self):
        pass

    def _add_subdiv_ntl_holidays(self):
        pass

    def _add_subdiv_ota_holidays(self):
        pass

    def _add_subdiv_stc_holidays(self):
        pass

    def _add_subdiv_stl_holidays(self):
        pass

    def _add_subdiv_tki_holidays(self):
        pass

    def _add_subdiv_wgn_holidays(self):
        pass

    def _add_subdiv_wtc_holidays(self):
        pass


class NZ(NewZealand):
    pass


class NZL(NewZealand):
    pass
