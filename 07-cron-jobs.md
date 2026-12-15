# What happens when the next stock export starts early?

The shop exports stock every 15 minutes. On the new host the noon export takes 19 minutes. At 12:15 the scheduler has another job to start while the first one still has four minutes to run.

If both jobs write to the same file, a supplier could collect half a catalogue. The schedule alone won't tell you what actually happened.

## Rehearse with a test feed

Use an isolated copy with dummy products. Disconnect the real supplier integration and point the test reader at a private test location.

- [ ] Record the version of a complete feed containing ten products.
- [ ] Change one stock level in the test catalogue and start an export. Give the run a unique ID.
- [ ] Trigger a second run while the first is still working. Record what the application does with it.
- [ ] Read the feed during the overlap and again after both jobs have settled. Parse the whole file each time.

## Read the result

| Observation | Decision |
| --- | --- |
| The reader gets ten complete records from the previous version until the replacement is ready | Check that the changed stock level appears by the agreed deadline |
| The second run is skipped or queued | Confirm the next successful run includes any changes made during the wait |
| A read fails or the feed goes back to an older version | Keep the supplier disconnected and investigate |

A file can contain ten rows and still be wrong. Compare product IDs and stock levels against the expected version.

Before switching over, agree which host will own the schedule. Even a job that runs perfectly on its own can publish stale stock if the old server keeps exporting overnight.

[Where to review cron jobs in cPanel](https://webhostgb.com/knowledgebase/how-to-set-up-a-cron-job/)
