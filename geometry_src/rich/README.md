# RICH

Upcoming in the next release: RICH native geometry, original CAD meshes, optical properties, and digitization
ported from `clas12Tags/geometry_source/rich` and `source/hitprocess/clas12/rich_hitprocess.*`.
The port requires the matching upcoming GEMC and pygemc Mie-scattering support.

If startup reports `Expected 18 but we got 22` for a material, the running GEMC binary predates that support.
SQLite material rows include four Mie fields, even for materials such as `BoromTriOxide` that leave them
unset. Rebuild and install the current GEMC core from the `src` repository; installing `clas12-systems` alone
updates detector plugins and geometry, but does not replace a separately installed GEMC executable. Check
`command -v gemc` to confirm which executable your shell uses. Keep the Mie fields: RICH aerogels need them.

| Configuration label | SQLite run | Modules / sectors | Native rows | CAD rows |
| --- | ---: | --- | ---: | ---: |
| default | 11 | 1 / 4, 2 / 1 | 6292 | 228 |
| rga_spring2018 | 3029 | 1 / 4 | 3146 | 114 |
| rgc_summer2022 | 16000 | 1 / 4, 2 / 1 | 6292 | 228 |

Both `rich` and `rich_cad` use `factory: sqlite`, passive placements, and `variation=default`, selected by run.
Configuration labels select the authoring inputs and name ASCII exports. The current GEMC2 Perl run mapping
and database use 16000 for RGC; the old RICH README and CI helper incorrectly listed 16043.

The fixed coatjava engineering volume table supplies the PMT coordinates. The spherical mirrors preserve
the source's common-frame Boolean operations. Aerogel passports and measured reflectivity files are copied
from GEMC2 and evaluated with the same formulas and numerical precision. Native and CAD systems each publish
the optical materials and surfaces they reference.

All 228 STL files are byte-identical to the GEMC2 sources, including both module copies: 34,964 facets total.
No curing, hole filling, mesh sharing, or simplification has been applied. Existing tessellated-solid
orientation warnings and zero-density aerogel passport entries remain for the later CAD study.

Generate and compare from the repository root:

```shell
build/subprojects/pygemc/python_env/bin/python3 geometry_src/rich/rich.py -f sqlite -sql /tmp/rich.sqlite
build/subprojects/pygemc/python_env/bin/python3 scripts/compare_ascii_databases.py rich
```

The geometry comparison CI discovers RICH automatically and checks every native geometry/material variation,
CAD placement, and native/CAD optical surface against GEMC2. The construction test loads all three runs.

## Digitization and HIPO

The plugin retains the H8500/H12700 gain cascade, MAROC charge/time model, measured nearest-sample quantum
efficiencies, and fixed anode-to-MAROC and PMT-to-tile wiring. Sector 4 has mixed PMT types; sector 1 uses
H12700 tubes. It produces `RICH::tdc` tile/channel records with leading order 1 and trailing order 0.
The source loads no RICH CCDB tables and leaves electronic noise disabled; the port does the same.

GEMC2's appended trailing identifiers retain their default time of zero. This affects hit grouping and is
preserved, together with the first response and QE draw for merged hits. Exact-axis pixel positions are
defined deterministically, and QE lookup avoids the source's final-bin out-of-bounds read. The digitized
time uses the first post-step time as GEMC2 does. Generic GEMC3 `MC::True` times retain its pre-step convention.
The steering card explicitly uses GEMC2's 10 mm production cut.

Both repositories' HIPO workflows generate 20,000-event field and no-field outputs with matching committed
10 GeV electron guns. `hipo-histos --compare-system rich` compares sector/edge TDC spectra, hardware occupancy,
edge multiplicity, true time, and true positions. Local reference generation uses existing field maps and
the offline CCDB snapshot. Histogram mismatches remain visible in CI and do not fail the informational
comparison job; generation or file-reading errors do fail it.

Validation on October 29, 2026 includes all three geometry/material/CAD/surface comparisons, construction
of every run, wiring/pixel/QE/electronics regressions, and field/no-field HIPO generation in both engines.
The initial 20,000-event comparison used different Geant4 builds: GEMC2 used `geant4-11-04-patch-02`, while
GEMC3 used `geant4-11-04-ref-09`. Rebuilding GEMC3 with Geant4 11.4.2 reproduces GEMC2's photon timing without
changing geometry, materials, mirrors, or digitization. For single-step direct hits below 24 ns, the median
time beyond the straight emission/detection path is 0.210 ns in both engines, versus 0.005 ns in GEMC3 with
the development Geant4 build. The photocathode pre/post-step convention does not explain that shift.

The gun also consumes random numbers differently in the two engines: equal seeds do not give equal primary
events. Replaying GEMC2's no-field primaries in GEMC3 reduces the original sector-4 yield difference from
6.5% to 0.7%, even with the development Geant4 build. Photon hits from a common primary are correlated; the
original yield difference is 1.26 standard deviations using event-to-event variation. With Geant4 11.4.2 and
10 mm cuts in both engines, event-aware timing covariance tests give chi-squared/ndf of 1.02 with field and
0.72 without; sector yields agree within 1.14 standard deviations. The replay with matching Geant4 and cuts
gives 0.66 and sector yields within 0.26 standard deviations.
`validation.json` preserves the original histogram failures and the controlled-study results. The histogram
thresholds are unchanged; the current generic diagnostics do not include correlations between photon hits.

Upcoming in the next release: both reference workflows record the actual runtime Geant4 banner in their
provenance sidecars. CI and the local comparison script warn when versions differ or are unrecorded. Such
samples can compare complete simulation stacks, but cannot isolate the detector port.
