# Will a 6 GB website fit in a 10 GB hosting account?

It fits once the move is over. Getting it there can be the problem.

Suppose the new account is empty. Your host uploads a 5 GB archive and extracts 6 GB of files beside it. The archive stays in place until extraction finishes.

| Step | Archive | Extracted files | Total | Space left |
| --- | ---: | ---: | ---: | ---: |
| Before upload | 0 GB | 0 GB | 0 GB | 10 GB |
| After upload | 5 GB | 0 GB | 5 GB | 5 GB |
| Space needed to finish extraction | 5 GB | 6 GB | 11 GB | 1 GB short |
| After removing the archive, if extraction succeeded | 0 GB | 6 GB | 6 GB | 4 GB |

The last row is hypothetical. With a hard 10 GB limit this method runs out of space before you get there.

## Build your own estimate

- [ ] Check the destination's current usage. Include mail and databases if they share the same quota.
- [ ] Ask where the host stores the temporary archive. Count it only if it uses your allowance.
- [ ] Add the files that will exist at the same time. Include temporary database exports if the move creates them.
- [ ] Set aside room for new uploads and mail. Check the file count limit separately.

## What to ask the host

“Can you transfer the files directly, or unpack the archive outside my account quota? How much free space will I need during the busiest step?”

If the answer is a direct copy, recalculate using that method. Keep a verified backup outside the destination account. Deleting your only recovery copy to make room would leave you stranded if the transfer stopped halfway through.

[How to check disk usage in cPanel](https://webhostgb.com/knowledgebase/how-to-check-disk-space-and-find-large-files/)
