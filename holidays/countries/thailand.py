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
from gettext import gettext as tr

from holidays.constants import JAN, FEB, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC
from holidays.holiday_base import HolidayBase
from holidays.holiday_groups import InternationalHolidays, ThaiCalendarHolidays


class Thailand(HolidayBase, InternationalHolidays, ThaiCalendarHolidays):
    """
    A subclass of :py:class:`HolidayBase` representing public holidays
    in Thailand. (Based on South Korean and Singaporean Implementation)

    References:

    - Based on: https://en.wikipedia.org/wiki/Public_holidays_in_Thailand
    - Checked with: (Bank of Thailand 's wbm) http://tiny.cc/wa_bot_2023
    - [In Lieus]
        (isranews.org 's wbm) http://tiny.cc/wa_isranews_inlieu_hist
        https://resolution.soc.go.th/?prep_id=99159317
        https://resolution.soc.go.th/?prep_id=196007
        https://github.com/dr-prodigy/python-holidays/pull/929
    - [New Year's Day]
        (wikisource.org 's wbm) http://tiny.cc/wa_wiki_thai_newyear_2483
    - [Chakri Memorial Day]
        (ocac.got.th 's wbm) http://tiny.cc/wa_ocac_chakri
    - [Songkran Festival]
        (museumsiam.org 's wbm) http://tiny.cc/wa_museumsiam_songkran
        https://resolution.soc.go.th/?prep_id=123659
    - [National Labour Day]
        https://www.thairath.co.th/lifestyle/culture/1832869
    - [National Day (24 June: Defunct)]
        (Ministry of Culture 's wbm) http://tiny.cc/wa_mincul_nat_day
    - [Coronation Day]
        https://www.matichon.co.th/politics/news_526200
        https://workpointtoday.com/news1-5/
    - [HM Queen Suthida's Birthday]
        https://www.thairath.co.th/news/politic/1567418
    - [HM Maha Vajiralongkorn's Birthday]
        https://www.matichon.co.th/politics/news_526200
    - [HM Queen Sirikit the Queen Mother's Birthday]
        https://hilight.kapook.com/view/14164
    - [National Mother's Day]
        https://www.brh.go.th/index.php/2019-02-27-04-11-52/542-12-2564
    - [HM King Bhumibol Adulyadej Memorial Day]
        https://www.matichon.co.th/politics/news_526200
    - [HM King Chulalongkorn Memorial Day]
        https://th.wikipedia.org/wiki/วันปิยมหาราช
    - [HM King Bhumibol Adulyadej's Birthday]
        (Ministry of Culture 's wbm) http://tiny.cc/wa_mincul_nat_day
        https://hilight.kapook.com/view/148862
    - [National Father's Day]
        https://www.brh.go.th/index.php/2019-02-27-04-12-21/594-5-5
    - [Constitution Day]
        https://hilight.kapook.com/view/18208
        (Bank of Thailand 's wbm) http://tiny.cc/wa_bot_1992
        https://www.myhora.com/ปฏิทิน/ปฏิทิน-พ.ศ.2475.aspx
    - [New Year's Eve]
        (Bank of Thailand 's wbm) http://tiny.cc/wa_bot_1992
        https://resolution.soc.go.th/?prep_id=205799
        https://resolution.soc.go.th/?prep_id=210744
    - [Makha Bucha]
        https://www.onab.go.th/th/content/category/detail/id/73/iid/3403
    - [Visakha Bucha]
        https://www.onab.go.th/th/content/category/detail/id/73/iid/3401
    - [Asarnha Bucha]
        https://www.onab.go.th/th/content/category/detail/id/73/iid/3397
    - [Buddhist Lent Day]
        https://www.onab.go.th/th/content/category/detail/id/73/iid/3395
    - [Royal Ploughing Ceremony]
        https://en.wikipedia.org/wiki/Royal_Ploughing_Ceremony
        https://www.lib.ru.ac.th/journal/may/may_phauchmongkol.html
        https://www.myhora.com/ปฏิทิน/ปฏิทิน-พ.ศ.2540.aspx


    Limitations:

    - This is only 100% accurate for 1997-2023; any future dates are up to the
      Royal Thai Government Gazette which updates on a year-by-year basis.

    - Approx. date only goes as far back as 1941 (B.E. 2484) as the Thai
      calendar for B.E. 2483 as we only have nine months from switching
      New Year Date (April 1st to January 1st).

    - Thai Lunar Calendar Holidays only work from 1941 (B.E. 2484) onwards
      until 2057 (B.E. 2600) as we only have Thai year-type data for
      cross-checking until then.

    - Royal Ploughing Ceremony Day is date is announced on an annual basis
      by the Court Astrologers, thus need an annual update to the library here

    - This doesn't cover Thai regional public holidays yet, only stubs added


    Country created by: `arkid15r <https://github.com/arkid15r>`__

    Country maintained by: `PPsyrius <https://github.com/PPsyrius>`__
    """

    country = "TH"
    default_language = "th"

    # วันหยุดพิเศษ (เพิ่มเติม) - see Bank of Thailand's DB for Cross-Check.

    thai_special_in_lieu_holidays = tr("วันหยุดชดเชย")
    thai_election = tr("วันเลือกตั้ง")
    thai_election_in_lieu = tr("ชดเชยวันเลือกตั้ง")
    thai_bridge_public_holiday = tr("วันหยุดพิเศษ (เพิ่มเติม)")

    # Special Cases.

    rama_ix_golden_jubilee = tr("พระราชพิธีกาญจนาภิเษก พ.ศ. 2539")
    rama_ix_sixty_accession = tr("พระราชพิธีฉลองสิริราชสมบัติครบ 60 ปี พ.ศ. 2549")
    thai_military_emergency_lockdown = tr("วันหยุดพิเศษ (คมช.)")
    thai_political_emergency_lockdown = tr("วันหยุดพิเศษ (การเมือง)")
    thai_flood_2011_emergency_lockdown = tr("วันหยุดพิเศษ (มหาอุทกภัย พ.ศ. 2554)")
    rama_ix_mourning = tr("วันหยุดพิเศษ (ร่วมถวายอาลัย ส่งดวงพระวิญญาณพระบรมศพ)")
    rama_ix_cremation = tr(
        "วันพระราชพิธีถวายพระเพลิงพระบรมศพพระบาทสมเด็จพระปรมินทรมหาภูมิพลอดุลยเดช"
    )
    rama_x_coronation_celebrations = tr(
        "พระราชพิธีบรมราชาภิเษก พระบาทสมเด็จพระวชิรเกล้าเจ้าอยู่หัว"
    )
    songkran_festival_in_lieu_covid = tr("ชดเชยวันสงกรานต์")

    special_holidays = {
        # 1992-1994 (include In Lieus, Checked with Bank of Thailand Data).
        1992: (
            (MAY, 18, thai_special_in_lieu_holidays),
            (DEC, 7, thai_special_in_lieu_holidays),
        ),
        1993: (
            (MAR, 8, thai_special_in_lieu_holidays),
            (MAY, 3, thai_special_in_lieu_holidays),
            (OCT, 25, thai_special_in_lieu_holidays),
            (DEC, 6, thai_special_in_lieu_holidays),
        ),
        1994: (
            (JAN, 3, thai_special_in_lieu_holidays),
            (MAY, 2, thai_special_in_lieu_holidays),
            (JUL, 25, thai_special_in_lieu_holidays),
            (OCT, 24, thai_special_in_lieu_holidays),
            (DEC, 12, thai_special_in_lieu_holidays),
        ),
        # 1995-1997 (Bank of Thailand Data).
        1996: (JUN, 10, rama_ix_golden_jubilee),
        # 1998-2000 (include In Lieus, Checked with Bank of Thailand Data).
        1998: (
            (MAY, 11, thai_special_in_lieu_holidays),
            (DEC, 7, thai_special_in_lieu_holidays),
        ),
        1999: (
            (MAY, 3, thai_special_in_lieu_holidays),
            (MAY, 31, thai_special_in_lieu_holidays),
            (OCT, 25, thai_special_in_lieu_holidays),
            (DEC, 6, thai_special_in_lieu_holidays),
        ),
        2000: (
            (JAN, 3, thai_special_in_lieu_holidays),
            (FEB, 21, thai_special_in_lieu_holidays),
            (AUG, 14, thai_special_in_lieu_holidays),
            (DEC, 11, thai_special_in_lieu_holidays),
            (DEC, 29, thai_election),
        ),
        # From 2001 Onwards (Checked with Bank of Thailand Data).
        2006: (
            (APR, 19, thai_election),
            (JUN, 9, rama_ix_sixty_accession),
            (JUN, 12, rama_ix_sixty_accession),
            (JUN, 13, rama_ix_sixty_accession),
            (SEP, 20, thai_military_emergency_lockdown),
        ),
        2007: (DEC, 24, thai_election_in_lieu),
        2009: (
            (JAN, 2, thai_bridge_public_holiday),
            (APR, 10, thai_political_emergency_lockdown),
            (APR, 16, thai_political_emergency_lockdown),
            (APR, 17, thai_political_emergency_lockdown),
            (JUL, 6, thai_bridge_public_holiday),
        ),
        2010: (
            (MAY, 20, thai_bridge_public_holiday),
            (MAY, 21, thai_bridge_public_holiday),
            (AUG, 13, thai_bridge_public_holiday),
        ),
        2011: (
            (MAY, 16, thai_bridge_public_holiday),
            (OCT, 27, thai_flood_2011_emergency_lockdown),
            (OCT, 28, thai_flood_2011_emergency_lockdown),
            (OCT, 29, thai_flood_2011_emergency_lockdown),
            (OCT, 30, thai_flood_2011_emergency_lockdown),
            (OCT, 31, thai_flood_2011_emergency_lockdown),
        ),
        2012: (APR, 9, thai_bridge_public_holiday),
        2013: (DEC, 30, thai_bridge_public_holiday),
        2014: (AUG, 11, thai_bridge_public_holiday),
        2015: (
            (JAN, 2, thai_bridge_public_holiday),
            (MAY, 4, thai_bridge_public_holiday),
        ),
        2016: (
            (MAY, 6, thai_bridge_public_holiday),
            (JUL, 18, thai_bridge_public_holiday),
            (OCT, 14, rama_ix_mourning),
        ),
        2017: (OCT, 26, rama_ix_cremation),
        2019: (MAY, 6, rama_x_coronation_celebrations),
        2020: (
            (JUL, 27, songkran_festival_in_lieu_covid),
            (SEP, 4, songkran_festival_in_lieu_covid),
            (SEP, 7, songkran_festival_in_lieu_covid),
            (NOV, 19, thai_bridge_public_holiday),
            (NOV, 20, thai_bridge_public_holiday),
            (DEC, 11, thai_bridge_public_holiday),
        ),
        2021: (
            (FEB, 12, thai_bridge_public_holiday),
            (APR, 12, thai_bridge_public_holiday),
            (SEP, 24, thai_bridge_public_holiday),
        ),
        2022: (
            (JUL, 15, thai_bridge_public_holiday),
            (JUL, 29, thai_bridge_public_holiday),
            (OCT, 14, thai_bridge_public_holiday),
            (DEC, 30, thai_bridge_public_holiday),
        ),
        2023: (MAY, 5, thai_bridge_public_holiday),
    }
    supported_languages = ("en_US", "th")

    def __init__(self, **kwargs) -> None:
        InternationalHolidays.__init__(self)
        ThaiCalendarHolidays.__init__(self)
        super().__init__(**kwargs)


class TH(Thailand):
    pass


class THA(Thailand):
    pass
