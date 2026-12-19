# Will every old page address still land somewhere useful?

A kitchen fitter's site moves from an old system to WordPress. The old pages lived at addresses like `/index.php?page=kitchens`, and on the new site the same page is `/kitchens/`.

Nothing looks wrong on launch day. Everyone involved clicks through the new menu, and the new menu works. But the old addresses are still out there in search results and a supplier's directory listing, as well as on the side of a van that was wrapped three years ago. Each one now ends on a 404 page unless somebody wrote a redirect for it.

A redirect map stops this. It's a list with one row per old address, showing the page it should go to and proof that it does.

## Collect the old addresses before the old site goes

Do this while the old site is still live, because once it's switched off most of these sources go with it, and the access logs in particular tend to vanish along with the old hosting account.

- [ ] Save the old sitemap if there is one.
- [ ] Export the indexed pages from Google Search Console (**Indexing**, then **Pages**).
- [ ] Export the landing pages from your analytics for the last 12 months.
- [ ] Download the raw access logs from the old hosting, which show addresses that real visitors and bots asked for.
- [ ] Write down anything printed: brochures, vans, QR codes, business cards.

To pull the addresses out of a sitemap:

```sh
curl -s https://yourdomain.co.uk/sitemap.xml | grep -o '<loc>[^<]*' | sed 's/<loc>//' > old-urls.txt
```

Combine the lists and remove duplicates with `sort -u`. The logs nearly always turn up addresses nobody remembered, like an old PDF price list that a customer bookmarked.

## Build the map

Use a spreadsheet. Four columns are enough, and you should put in paths only, without the domain, so the same map works on the test site and the live one.

| Old path | New path | Code | Tested |
| --- | --- | --- | --- |
| `/index.php?page=kitchens` | `/kitchens/` | 301 | |
| `/index.php?page=worktops` | `/kitchens/worktops/` | 301 | |
| `/gallery.html` | `/our-work/` | 301 | |
| `/pricelist-2021.pdf` | none | 410 | |

Send each old page to its closest new equivalent. Pointing everything at the home page is tempting and nearly useless, since a visitor looking for worktops lands on a page that doesn't mention them. If nothing on the new site matches, a 410 (gone) is more honest than a redirect to something unrelated.

## Write the rules

Simple path changes go in `.htaccess` as one line each:

```apache
Redirect 301 /gallery.html /our-work/
```

Old addresses that depend on a query string, like `?page=kitchens`, need a rewrite rule. The trailing `?` drops the old query string from the new address:

```apache
RewriteEngine On
RewriteCond %{QUERY_STRING} ^page=kitchens$
RewriteRule ^index\.php$ /kitchens/? [R=301,L]
```

Order matters here. Put the specific rules above any general ones, and above the WordPress block, or WordPress will answer first with its own 404.

## Test every row

Save the map as two columns separated by a space (`old-path new-path`) and run it against the test site:

```sh
while read -r old new; do
  got=$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' "https://staging.yourdomain.co.uk$old")
  echo "$old -> $got (want $new)"
done < redirect-map.txt
```

Each line should show `301` followed by the new address. Then look for chains:

```sh
curl -sIL "https://yourdomain.co.uk/gallery.html" | grep -i '^location'
```

One `location` line is right. Two or more means a chain, where the visitor is bounced through an extra step. The usual causes are a new path missing its trailing slash, or a rule that sends people to http:// first. Fix the rule to point straight at the final address.

Run the same loop against the live domain on launch day and fill in the **Tested** column.

## After launch

Check the **Pages** report in Search Console for new "Not found (404)" entries for a few weeks. Each one is a row you missed. Add it to the map and to the `.htaccess` file.

**Pause the launch** if more than a handful of rows fail on the test site, since every one of those failures is a page that someone could still find in search results tomorrow morning.

[.htaccess redirect examples](https://webhostgb.com/knowledgebase/htaccess-redirect-examples/)
