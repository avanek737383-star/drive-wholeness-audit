# ONEFIVE Is Master — The ONETB Wholeness Audit

Andrew's two big storage drives have one rule: **ONEFIVE is the master,
ONETB is the mirror.** This project is the audit that proves the mirror is
whole — every file that should be on ONETB is there, at full size, with a
real tail, not a truncated copy padded with zeros.

## Why this exists

On December 22, 2026, while filling in the Cemu Wii U library on Dan PC,
the Super Smash Bros. `.wua` copy on ONETB turned out to be incomplete:
about 4.3 GB with a zero-filled tail, where the real game is roughly
14 GB. A file that *looks* present but is hollow is worse than a missing
file, because nothing complains until you try to use it. Andrew's call
that evening: comb both drives, treat ONEFIVE as master, re-copy
anything truncated or missing — and yes, it is a project again.

Think of it like checking every book on a shelf is actually a book and
not a hollow cover: presence is not wholeness.

## The rules (Andrew, December 22, 2026)

- **ONEFIVE is master.** When the drives disagree, ONEFIVE wins.
- **ONETB movies are excluded from re-copying** — they get a wholeness
  check only (present, full size, real tail), because they are
  re-downloadable and not worth mirror bandwidth.
- **Truncated or missing files get re-copied** from ONEFIVE.
- **Re-download candidates are listed, not downloaded.** Anything that
  exists on neither drive whole goes on a list for Andrew's call.
- **`_TEMP` is excluded** — scratch space is not library.

## Method

See [METHOD.md](METHOD.md). In short: inventory both drives
(path + size), diff the inventories, then verify suspicious files by
tail inspection (a zero-filled tail is the truncation signature) and,
where size and tail agree but doubt remains, by hash.

## Status

In Progress — started December 22, 2026. The first full comb of both
drives is running; results land as follow-ups in the portfolio entry
and as version bumps here.

**v0.1.1 (December 22, 2026, evening):** ONETB-only extras back-synced
per Andrew's decision (back-sync unless older video game files replaced
by newer ones; none found). Of 219 candidates, 204 were already on
ONEFIVE as duplicates and were held; 5 files were copied ONETB →
ONEFIVE with SHA-256 verified. See
[BACKSYNC-2026-12-22.md](BACKSYNC-2026-12-22.md).

Portfolio entry:
https://andrewtvanekportfolio.online/projects.html#drive-wholeness-audit-title

## Credit

Andrew Van Ek set the rule (ONEFIVE is master), the exclusions, and the
re-copy / list-don't-download calls. Muse (Meta) runs the audit,
builds the tooling, and documents the work.
