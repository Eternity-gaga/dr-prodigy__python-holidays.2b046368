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

import warnings

from holidays.constants import JAN, MAR, APR, MAY, JUN, AUG, OCT, NOV
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import ChristianHolidays, InternationalHolidays, IslamicHolidays


class India(HolidayBase, ChristianHolidays, InternationalHolidays, IslamicHolidays):
    """
    https://www.india.gov.in/calendar
    https://www.india.gov.in/state-and-ut-holiday-calendar
    https://en.wikipedia.org/wiki/Public_holidays_in_India
    https://www.calendarlabs.com/holidays/india/2021
    https://slusi.dacnet.nic.in/watershedatlas/list_of_state_abbreviation.htm
    https://vahan.parivahan.gov.in/vahan4dashboard/
    """

    country = "IN"
    subdivisions = (
        "AN",  # Andaman and Nicobar Islands.
        "AP",  # Andhra Pradesh.
        "AR",  # Arunachal Pradesh.
        "AS",  # Assam.
        "BR",  # Bihar.
        "CG",  # Chhattisgarh.
        "CH",  # Chandigarh.
        "DD",  # Daman and Diu.
        "DH",  # Dadra and Nagar Haveli.
        "DL",  # Delhi.
        "GA",  # Goa.
        "GJ",  # Gujarat.
        "HP",  # Himachal Pradesh.
        "HR",  # Haryana.
        "JH",  # Jharkhand.
        "JK",  # Jammu and Kashmir.
        "KA",  # Karnataka.
        "KL",  # Kerala.
        "LA",  # Ladakh.
        "LD",  # Lakshadweep.
        "MH",  # Maharashtra.
        "ML",  # Meghalaya.
        "MN",  # Manipur.
        "MP",  # Madhya Pradesh.
        "MZ",  # Mizoram.
        "NL",  # Nagaland.
        "OR",  # Orissa / Odisha (Govt sites (dacnet/vahan) use code "OR").
        "PB",  # Punjab.
        "PY",  # Pondicherry.
        "RJ",  # Rajasthan.
        "SK",  # Sikkim.
        "TN",  # Tamil Nadu.
        "TR",  # Tripura.
        "TS",  # Telangana.
        "UK",  # Uttarakhand.
        "UP",  # Uttar Pradesh.
        "WB",  # West Bengal.
    )

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        IslamicHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    # Andhra Pradesh.
    def _add_subdiv_ap_holidays(self):
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)
        self._add_holiday("Andhra Pradesh Foundation Day", NOV, 1)

    # Assam.
    def _add_subdiv_as_holidays(self):
        self._add_holiday("Bihu (Assamese New Year)", APR, 15)

    # Chhattisgarh.
    def _add_subdiv_cg_holidays(self):
        self._add_holiday("Chhattisgarh Foundation Day", NOV, 1)

    # Gujarat.
    def _add_subdiv_gj_holidays(self):
        self._add_holiday("Uttarayan", JAN, 14)
        self._add_holiday("Gujarat Day", MAY, 1)
        self._add_holiday("Sardar Patel Jayanti", OCT, 31)

    # Haryana.
    def _add_subdiv_hr_holidays(self):
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)
        self._add_holiday("Haryana Foundation Day", NOV, 1)

    # Karnataka.
    def _add_subdiv_ka_holidays(self):
        self._add_holiday("Karnataka Rajyotsava", NOV, 1)

    # Kerala.
    def _add_subdiv_kl_holidays(self):
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)
        self._add_holiday("Kerala Foundation Day", NOV, 1)

    # Maharashtra.
    def _add_subdiv_mh_holidays(self):
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)
        self._add_holiday("Maharashtra Day", MAY, 1)
        self._add_holiday("Dussehra", OCT, 15)

    # Madhya Pradesh.
    def _add_subdiv_mp_holidays(self):
        self._add_holiday("Madhya Pradesh Foundation Day", NOV, 1)

    # Orissa / Odisha.
    def _add_subdiv_or_holidays(self):
        self._add_holiday("Odisha Day (Utkala Dibasa)", APR, 1)
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)
        self._add_holiday("Maha Vishuva Sankranti / Pana Sankranti", APR, 15)

    # Rajasthan.
    def _add_subdiv_rj_holidays(self):
        self._add_holiday("Rajasthan Day", MAR, 30)
        self._add_holiday("Maharana Pratap Jayanti", JUN, 15)

    # Sikkim.
    def _add_subdiv_sk_holidays(self):
        self._add_holiday("Annexation Day", MAY, 16)

    # Uttarakhand.
    def _add_subdiv_uk_holidays(self):
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)

    # Uttar Pradesh.
    def _add_subdiv_up_holidays(self):
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)

    # West Bengal.
    def _add_subdiv_wb_holidays(self):
        self._add_holiday("Dr. B. R. Ambedkar's Jayanti", APR, 14)
        self._add_holiday("Pohela Boishakh", APR, 14)
        self._add_holiday("Pohela Boishakh", APR, 15)
        self._add_holiday("Rabindra Jayanti", MAY, 9)


class IN(India):
    pass


class IND(India):
    pass
