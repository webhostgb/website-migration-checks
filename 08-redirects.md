# Will the QR codes on the tables still open the right menu?

A cafe moves its breakfast menu from `/breakfast` to `/menus/morning`. Both branches use the same website. The printed cards tell the site which prices to show.

A redirect that drops the branch can pass a quick homepage check and still show the wrong price for a coffee.

## Start with the cards

Borrow one card from each branch. Scan the actual print and note the full address before opening it. If a short link sits in the middle, record where it sends you.

Use a test site you control to check the equivalent paths before launch. These sample addresses assume the new menu still uses the branch parameter.

| Printed path | Expected destination | Check on screen |
| --- | --- | --- |
| `/breakfast?branch=quay` | `/menus/morning?branch=quay` | Quay name and price |
| `/breakfast?branch=park` | `/menus/morning?branch=park` | Park name and price |
| `/breakfast` | `/menus/morning` | Branch chooser |

## Catch a result hidden by cookies

- [ ] Open the Quay link in a fresh browser session. Check the price against the current Quay menu.
- [ ] Open the Park link in that same session. Does the old choice override the printed link?
- [ ] Start a new private session and repeat in reverse order.
- [ ] Open each destination directly. Check that the page loads without a redirect loop.

After launch, repeat the scans on a phone using mobile data. If either card shows the other branch's prices, keep the old menu available while you fix the route.

[Setting up page redirects in cPanel](https://webhostgb.com/knowledgebase/how-to-redirect-a-page-or-website-in-cpanel/)
