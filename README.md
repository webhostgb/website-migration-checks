# Hosting checks for a website move

A small set of tests for the person signing off a website move. Pick the check that matches your site. Each one gives you a worked example and a reason to pause the launch.

| When | Check | Evidence to keep |
| --- | --- | --- |
| Before ordering a hosting plan | [Peak disk use](06-storage.md) | A space budget for each step |
| Before switching on scheduled tasks | [Stock feed overlap](07-cron-jobs.md) | The outcome of a second run |
| Before changing page addresses | [Printed links](08-redirects.md) | The final page for each old link |
| Before changing page addresses | [Redirect map](09-redirect-map.md) | A tested result for every old address |
| On launch day | [Search engine access](10-robots-noindex.md) | robots.txt and response headers from the live site |
| Before the first campaign | [Traffic peaks](05-capacity.md) | A graph covering the busiest minutes |

## How to use these checks

Copy the relevant checklist into your private launch notes. Replace the sample numbers with your own measurements. Note the time zone. Who will follow up if the test fails?

Keep customer data and internal logs out of public issues. Use an isolated test site for anything that writes data or triggers an external service.

Maintained by [WebHostGB](https://webhostgb.com/).

## Check a cPanel archive before handing it over

Use Python 3.9 or later. The script reads a local file in 1 MiB blocks. It never connects to a hosting account or extracts the archive. Keep backups and their checksums private.

On the source machine, run this after the backup has finished. Replace the sample path with your own.

```sh
python3 cpanel_transfer_check.py "/private/backups/site.tar.gz" --free 10 --expanded 6 --reserve 1
```

Enter all three numbers in GiB (1 GiB equals 1,073,741,824 bytes). Use the destination's available quota **before** uploading. Estimate the unpacked size from the source account. Include extra working space in the reserve. The calculation assumes the uploaded archive shares the same quota as the extracted files. Ask the host about separate database or file count limits.

The script prints the archive's SHA-256 digest even if the estimate shows a shortfall. Resolve any shortfall before transferring. Use your usual private transfer method.

On the destination, replace the quoted placeholder with the 64 hexadecimal characters from the trusted source result.

```sh
python3 cpanel_transfer_check.py "/private/backups/site.tar.gz" --expect "PASTE_SOURCE_DIGEST_HERE"
```

Exit code 0 means the requested checks passed. Code 1 means insufficient space or a checksum mismatch. Code 2 means an input or file error. Without options the script only prints the digest.

Matching digests tell you the copy arrived intact. You still need a private restore test to find out whether the original backup included everything the site needs.

Run the tests with `python3 -m unittest -v test_transfer`. They use temporary sample files.
