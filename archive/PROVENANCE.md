# Provenance

Tables 7.2a (electricity net generation, all sectors) and 10.6 (solar electricity net generation) of the EIA's Monthly Energy Review, as CSV from https://www.eia.gov/totalenergy/data/browser/csv.php?tbl=T07.02A and ?tbl=T10.06, gzipped.

- `T07.02A.csv.gz` (sha256 555e52c2eaad54c3ab0ce930ac6146e658d628fff8db7b14539a73d9c1aea97c)
- `T10.06.csv.gz` (sha256 a7b55e871ba63a25e3e77c4a6fd03d8c510658ff1acfc4c454e4aa252dd997da)

Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. They are a snapshot; the scheduled job updates `data/` only.

Licence (https://www.eia.gov/about/copyrights_reuse.php): US government publications are in the public domain and not subject to copyright protection; the EIA asks to be credited with the date.

Changes made: million kilowatt-hours turned into billion, rounded to three decimals; one column per source; the small-scale solar total from table 10.6 put beside table 7.2a. "Not Available" is left blank.
