# Audit method

## 1. Inventory

Walk each drive and record one line per file: relative path and size in
bytes (tab-separated). Inventories are snapshots; the drives themselves
are never modified by the inventory step.

Excluded from both inventories: `_TEMP/` scratch, OS metadata
(`.DS_Store`, `._*`, Spotlight, fseventsd, System Volume Information,
`$RECYCLE.BIN`), and any standing sync exclusions recorded for the
ONEFIVE/ONETB mirror.

## 2. Diff

Compare the ONETB inventory against the ONEFIVE (master) inventory:

- **Missing** — on ONEFIVE, absent on ONETB.
- **Size mismatch** — present on both, sizes differ. A smaller ONETB
  copy is the truncation suspect; a larger one gets flagged, never
  silently overwritten.
- **Extra** — on ONETB only. Reported, never deleted by the audit;
  Andrew decides.

`compare_inventories.py` does exactly this step and nothing else: it
reads two TSV inventories and prints the three lists. It touches no
drive.

## 3. Tail check

Size alone can lie — a truncated copy can be padded to look plausible.
For every size mismatch (and for the movies shelf, which is
wholeness-only), inspect the tail of the ONETB file: a long run of zero
bytes at the end is the signature of an interrupted copy (the December
22, 2026 Smash `.wua` discovery: ~4.3 GB, zero-filled tail, ~14 GB
expected).

## 4. Hash check

Where size and tail both look right but the file matters, hash both
copies and compare. Hashing is the expensive step, so it is the last
resort, not the default — size and tail catch the known failure mode.

## 5. Repair, by Andrew's rules

- Truncated or missing (non-movie): re-copy from ONEFIVE, then
  re-verify size and tail on the fresh copy.
- Movies: wholeness check only. A hollow movie is listed, not
  re-copied.
- Whole on neither drive: listed as a re-download candidate.
  Listed, not downloaded — that call is Andrew's.

## 6. Report

Counts first (inventoried, missing, truncated, re-copied, listed),
then the named exceptions. A clean re-run of the diff after repairs is
the proof, not the repair log.
