# benslens

## Known limitations
- Only each area's **main row** is recorded: further treatment rows in the same area are logged in
  `ambiguities`, not evaluated.
- Documents with several plan tiers are labelled and evaluated on **one tier only**: the first listed
  that includes outpatient cover, else the first listed (see `data/gold/NOTES.md`). Other tiers are not evaluated.
- Labels and gold refer to the file whose sha256 is in `data/manifest.json`, not to the URL. Laya IPIDs are
  generated on request, so downloads can differ in bytes (CI once received a different file for two of
  them); the hash defines what was labelled.
- CI does not download insurer PDFs. Quotes are checked locally with `make download check-quotes`; CI only
  validates `data/gold/*.json` against the schema.
