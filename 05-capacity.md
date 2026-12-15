# Can the shop handle the first five minutes of a sale?

A campaign brings 600 visits in an hour. The hourly report looks reassuring until you learn that 450 of those visits arrived in the first five minutes.

| Window | Visits | Visits per minute |
| --- | ---: | ---: |
| First five minutes | 450 | 90 |
| Remaining 55 minutes | 150 | 2.7 |
| Whole hour | 600 | 10 |

The opening rate was nine times the hourly average. Someone who heads straight to the basket may put more load on the server than a visitor who spends ten minutes reading a cached page about your sale.

## Check the last campaign

- [ ] Find the send time and the busiest five minutes in analytics. Match the time zone to the hosting report.
- [ ] Look for resource limits reached during those minutes. If your plan only shows hourly averages, ask the host for a closer look at that window.
- [ ] Compare the timing with failed checkouts or slow basket updates. A cached landing page can load quickly while the basket struggles.
- [ ] Check the job log. Did a backup or stock import run at the same time?

## Decide what to change

Suppose basket updates slowed at 09:02 and an import ran from 09:00 to 09:10. Coincidence? Look for a comparable sale where the same import finished well before the first email reached a shopper and check whether basket updates slowed down at the start of that sale too.

For the next comparable send, arrange for the import to finish beforehand if stock accuracy permits. Record the peak arrival rate again. A faster checkout on a much quieter day tells you little about the original problem.

**Pause a larger send** if the previous peak produced unresolved checkout failures. Ask the host to review the affected minutes with you before increasing the audience.

[Where to find resource usage in cPanel](https://webhostgb.com/knowledgebase/how-to-check-resource-usage-in-cpanel/)
