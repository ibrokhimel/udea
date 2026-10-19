# xiaomi_phones.csv: about the data

16 real Xiaomi / Redmi phones, from 2021 to 2026. Use it as the courier company's "fleet" or as the list of upgrade options.

| Column | Meaning | Notes |
|---|---|---|
| model | Phone name | |
| release_date | When it went on sale | GSMArena "Status" |
| chipset | Processor | |
| ram_gb, storage_gb | **Lowest** version sold | most models also come in bigger versions |
| battery_mah | Battery capacity | |
| ip_rating | Dust/water resistance | `none` = no rating listed. IP68 = can survive being underwater, IP53/54 = splashes only |
| nfc | Contactless payments | many say "market dependent" on GSMArena |
| os_at_launch | Android version it shipped with | |
| security_update_end | Last date Xiaomi promises security patches | from Xiaomi's official EOL list, as reported by Gizmochina (19 Feb 2026) and Gizchina.it (Mar 2026). Both lists agree. The 17T date is **approximate** (6 years from launch, per the GSMArena review) |
| price_eur | Approximate price in euros | GSMArena's **current street price** (Oct 2026), except the 17T, which is the **launch** price. Older phones are cheap because they're old |
| spec_source | Where the specs came from | |

## Before you use it
- **Check 3–4 rows yourself** against the source links. The brief says to verify anything AI helped find.
- Phones whose support has **already ended** (as of 14 Oct 2026): Xiaomi 12, Xiaomi 12 Lite.
- Ending **within a year**: Redmi Note 12, Redmi Note 12 Pro 5G, Xiaomi 13 Lite, Redmi 12.
- Official check: https://trust.mi.com/misrc/updates/phone?tab=security
- Left out: the Redmi 13, because I couldn't confirm its support end date from two sources.

## Ideas for using it
- Add your own column, e.g. `assigned_driver` or `purchase_year`, to simulate a real company fleet.
- You can delete rows or add more, as long as you cite where the data came from.
