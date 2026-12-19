# Can search engines see the new site?

A new site is built on a test address. To keep it out of Google while it's half finished, the developer ticks **Discourage search engines from indexing this site** in WordPress and adds `Disallow: /` to `robots.txt`. That's sensible on a test site.

Then the site is copied to the live domain, and both settings come with it. The site looks fine to every visitor. Over the next few weeks its pages start dropping out of search results, and it can take a while before anyone links the two.

This check takes ten minutes on launch day.

## Check robots.txt

```sh
curl -s https://yourdomain.co.uk/robots.txt
```

This is the one to worry about:

```
User-agent: *
Disallow: /
```

That asks every crawler to stay away from every page. A normal WordPress `robots.txt` blocks `/wp-admin/` and little else. A missing file is fine too, because crawlers treat that as permission to visit everything.

## Check for noindex in the page

A page can also carry its own instruction in the HTML. Look at the home page first:

```sh
curl -s https://yourdomain.co.uk/ | grep -io '<meta name=.robots[^>]*>'
```

No output, or `index, follow`, is what you want. If the result contains `noindex`, search engines are being told to drop that page.

On WordPress, the usual cause is the checkbox from the test site. Go to **Settings**, then **Reading**, and untick **Discourage search engines from indexing this site**. SEO plugins have their own per-page settings as well, so look at a page's SEO panel if one page shows `noindex` and the others don't.

## Check the response headers

The same instruction can be sent as a header, where you won't see it in the page source at all:

```sh
curl -sI https://yourdomain.co.uk/ | grep -i x-robots-tag
```

Any line containing `noindex` here needs tracking down. It usually comes from an `.htaccess` rule or a server setting added to protect the test site.

## Check more than the home page

Settings can differ by page type. Repeat the two `curl` checks on:

- [ ] a service or product page
- [ ] a blog post
- [ ] a category or archive page
- [ ] the contact page

A quick way to run them all:

```sh
for p in / /services/ /blog/first-post/ /contact/; do
  echo "$p: $(curl -s "https://yourdomain.co.uk$p" | grep -io 'noindex' | head -n 1)"
done
```

Every line should end with nothing after the colon.

## Check the canonical tags and the sitemap

Look for leftovers from the test address. A canonical tag tells search engines which address is the real one, so if it still names the test domain, you're asking them to index a site that's about to disappear:

```sh
curl -s https://yourdomain.co.uk/ | grep -io '<link rel=.canonical[^>]*>'
```

Open the sitemap too (often `/sitemap.xml` or `/wp-sitemap.xml`) and confirm every address in it starts with the live domain.

## One thing not to combine

Don't block a page in `robots.txt` and add `noindex` to it at the same time to get it removed. If crawlers aren't allowed to fetch the page, they never see the `noindex`, and the address can stay in results. Use one or the other.

For the test site itself, a password does more than either. Search engines can't index what they can't open.

## After launch

Add the live domain to Google Search Console and submit the sitemap. Then run **URL Inspection** on the home page. It should report that the page can be indexed. Check the **Pages** report a week later for anything marked "Excluded by 'noindex' tag" or "Blocked by robots.txt".

**Keep the evidence.** Save the output of the `robots.txt` check and the header check from launch day in your launch notes. If traffic drops later, you'll know these weren't the cause.

[Verifying your domain with Google Search Console](https://webhostgb.com/knowledgebase/how-to-verify-your-domain-with-google-search-console/)
