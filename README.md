<!-- TRANSLATIONS:START (managed by bin/translate) -->
**Languages:** **EN** · [IT](README.it.md) · [日本語](README.ja.md) · [FR](README.fr.md) · [中文](README.zh.md)
<!-- TRANSLATIONS:END -->

# CLAS12 GEMC Systems

[![Test][badge-test]][workflow-test]
[![ASCII Geometry Comparison][badge-ascii-geometry]][workflow-ascii-geometry]
[![Deploy][badge-deploy]][workflow-deploy]
[![Sanitize][badge-sanitize]][workflow-sanitize]
[![CodeQL Advanced][badge-codeql]][workflow-codeql]
[![Doxygen][badge-doxygen]][workflow-doxygen]
[![Binary Tarballs][badge-binary-tarballs]][workflow-binary-tarballs]
[![Nightly Dev Release][badge-dev-release]][workflow-dev-release]
[![HIPO Histos Comparison][badge-hipo-histos]][workflow-hipo-histos]
[![macOS Tarball][badge-macos-tarball]][workflow-macos-tarball]
[![Valgrind Profile][badge-valgrind-profile]][workflow-valgrind-profile]

[badge-test]: https://github.com/gemc/clas12-systems/actions/workflows/test.yml/badge.svg
[badge-ascii-geometry]: https://github.com/gemc/clas12-systems/workflows/ASCII%20Geometry%20Comparison/badge.svg
[badge-deploy]: https://github.com/gemc/clas12-systems/actions/workflows/deploy.yml/badge.svg
[badge-sanitize]: https://github.com/gemc/clas12-systems/actions/workflows/sanitize.yml/badge.svg
[badge-codeql]: https://github.com/gemc/clas12-systems/actions/workflows/codeql.yml/badge.svg
[badge-doxygen]: https://github.com/gemc/clas12-systems/actions/workflows/doxygen.yml/badge.svg
[badge-binary-tarballs]: https://github.com/gemc/clas12-systems/actions/workflows/binary_tarballs.yml/badge.svg
[badge-dev-release]: https://github.com/gemc/clas12-systems/actions/workflows/dev_release.yml/badge.svg
[badge-hipo-histos]: https://github.com/gemc/clas12-systems/actions/workflows/hipo_histos_compare.yml/badge.svg
[badge-macos-tarball]: https://github.com/gemc/clas12-systems/actions/workflows/macos_tarball.yml/badge.svg
[badge-valgrind-profile]: https://github.com/gemc/clas12-systems/actions/workflows/valgrind_profile.yml/badge.svg
[workflow-test]: https://github.com/gemc/clas12-systems/actions/workflows/test.yml
[workflow-ascii-geometry]: https://github.com/gemc/clas12-systems/actions/workflows/clas12_geo_compare.yml
[workflow-deploy]: https://github.com/gemc/clas12-systems/actions/workflows/deploy.yml
[workflow-sanitize]: https://github.com/gemc/clas12-systems/actions/workflows/sanitize.yml
[workflow-codeql]: https://github.com/gemc/clas12-systems/actions/workflows/codeql.yml
[workflow-doxygen]: https://github.com/gemc/clas12-systems/actions/workflows/doxygen.yml
[workflow-binary-tarballs]: https://github.com/gemc/clas12-systems/actions/workflows/binary_tarballs.yml
[workflow-dev-release]: https://github.com/gemc/clas12-systems/actions/workflows/dev_release.yml
[workflow-hipo-histos]: https://github.com/gemc/clas12-systems/actions/workflows/hipo_histos_compare.yml
[workflow-macos-tarball]: https://github.com/gemc/clas12-systems/actions/workflows/macos_tarball.yml
[workflow-valgrind-profile]: https://github.com/gemc/clas12-systems/actions/workflows/valgrind_profile.yml

CLAS12 GEMC Systems contains the GEMC3 implementation of CLAS12 detector geometry systems and their
system-specific plugins. It is the CLAS12 companion repository to the core GEMC application and Python geometry
API:

- [`gemc/src`](https://github.com/gemc/src) provides the GEMC C++ application, Geant4 integration,
  SQLite/ASCII/CAD/GDML geometry loaders, dynamic plugin infrastructure, streamers, and bundled `pygemc`
  environment.
- [`gemc/pygemc`](https://github.com/gemc/pygemc) provides the Python API used to define geometry and materials,
  write GEMC databases, preview geometry with PyVista, and export VTK.js scenes.
- [`gemc/home`](https://github.com/gemc/home) contains the public GEMC website, installation pages, tutorials,
  examples, and generated documentation assets.

<br/>

## Current Scope

This repository is under active migration from [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags).

| System  | Status                    | Notes                                               |
|---------|---------------------------|-----------------------------------------------------|
| `beamline` | passive geometry       | Upcoming in the next release: native and CAD meshes |
| `dc`    | geometry and plugin       | Uses coatjava as geometry source                    |
| `ec`    | geometry and plugin       | Uses coatjava and the shared `ecal` plugin          |
| `field` | plugin                    | CLAS12 mapped magnetic field via the cMag library   |
| `ft`    | geometry and plugins      | Upcoming next release: FTCAL, FTHODO, and FTTRK     |
| `ftof`  | geometry and plugin       | Uses coatjava as geometry source                    |
| `ltcc`  | geometry and plugin       | Native and CAD geometry with optical surfaces       |
| `magnets` | passive geometry      | Upcoming in the next release: solenoid and all CAD |
| `rich` | geometry and plugin | Upcoming in the next release: original CAD and optical digitization |
| `pcal`  | geometry and shared plugin | Uses coatjava and the shared `ecal` plugin         |


<br/>

## GEMC

The core GEMC repository, [`gemc/src`](https://github.com/gemc/src), owns the runtime behavior. This includes:

- Geant4 solid, logical-volume, and physical-placement construction
- dynamic C++ plugins 
- event generation, sensitive detectors, and output streamers

This repository owns CLAS12-specific inputs to that runtime:

- detector geometry, material definitions,
- run and variation mappings needed to reproduce CLAS12 geometry
- validation against GEMC2 CLAS12 reference geometry and output

The [`gemc/pygemc`](https://github.com/gemc/pygemc) repository defines the Python API.

> **Build from scratch — no pre-installed GEMC required.** As of the upcoming release, CLAS12 systems can be
> built and installed on a plain Geant4 environment (for example a `ghcr.io/gemc/g4install` image) with **no
> GEMC present**: when no installed GEMC is found, the build compiles it automatically from the `gemc`
> subproject and installs it into the same prefix. GEMC is resolved in this order — an explicit
> `-Duse-gemc-location=<dir>`, then an already-installed GEMC (pkg-config or the `gemc` binary on `PATH`), and
> finally the from-source subproject. **Geant4 is never built**: it must already be available, or configuration
> fails. All container CI workflows use this path on g4install images across the supported distros.

<br/>

## Geometry Workflow

Each detector system is self-contained under `geometry_src/<system>`.

Upcoming in the next release: [RICH](geometry_src/rich/README.md) imports all three configurations, native
PMTs and spherical mirrors, and 228 unchanged CAD meshes. It includes optical aerogel properties, the
H8500/H12700 electronics plugin, geometry comparison CI, and field/no-field HIPO reference comparisons.

Upcoming in the next release: every detector stores SQLite geometry, materials, and optical mirrors under
`variation=default`, selected by run number. Labels in each detector's `variations.py` choose the generation
inputs and name ASCII exports; they are not SQLite variation keys. This convention also applies to CAD
companion systems. Regenerate existing databases, leave each steering-card system at its default variation,
and change `runno` to select another configuration.

All detector runners use the shared bank cleanup and run-indexing helpers in `geometry_src/clas12_common.py`.
CAD builders publish through `build_cad(configuration)` and use the supplied configuration for both SQLite
and ASCII output. LTCC's CAD companion now uses `factory: sqlite`, like the other SQLite CAD imports.

Upcoming in the next release: [magnets](geometry_src/magnets/README.md) provides the native solenoid and
39 CAD placements from 20 STL files, with passive placements and the three GEMC2 run configurations.
The six region-1 DC
back membranes and six supports now belong to [DC](geometry_src/dc/README.md), each group using one STL
and five passive copies. Duplicate
`DSShield*` and `apex` shielding is supplied by the beamline system. The upstream and downstream plates
and vacuum jackets retain their original names as separate optimized meshes with fastener holes filled.

Upcoming in the next release: the beamline import preserves the native GEMC2 geometry and provides 49
STL files, including the three transverse-magnet alternatives. Twenty-one beamline assets have reduced
triangulations; the hub and adapter are renamed
`Apex_Shield_Hub` and `Beamline_Adapter_1`. The other 28 meshes retain their original bytes, including the
already-coarse exit-shield lead fill, whose tight casing clearances are preserved. The three FT adjuster
meshes are replaced by one simplified `ft_adjuster` with matched reference union volume.
The nine inner-shield bolts use `FTInnerShieldAndFlange_Bolt1` through `Bolt9`, with smooth shafts
and simplified heads that match their copper volumes and leave clearance from the shield.
The inner shield and flange assembly is renamed `FTInnerShieldAndFlange`, with its enclosed pocket preserved.
The outer flange is renamed `FTOuterFlange` and simplified with its twelve bolt holes filled.
The outer mount is renamed `FTOuterMount`, repaired, and relieved to clear the outer flange.
The downstream FT inner shield is renamed `FTInnerShield`, with bolt holes closed and
both flange faces smooth and the longitudinal grooves retained.
The Moller cone is renamed `moller_cone`, with surface holes filled and its opening enlarged to clear
the downstream FT inner shield. There is no sensitive digitization plugin.
See the [beamline notes](geometry_src/beamline/README.md) for
variations, steering cards,
mesh-quality checks, the matched-primary benchmark, and remaining raw-mesh warnings.

A typical system directory contains:

| File                                         | Role                                                                                 |
|----------------------------------------------|--------------------------------------------------------------------------------------|
| `<system>.py`                                | Executable main script; creates `autogeometry()` and publishes materials and volumes |
| `geometry.py`                                | Geometry construction code                                                           |
| `materials.py`                               | System material definitions                                                          |
| `variations.py`                              | Optional run and variation mapping                                                   |
| `<system>.yaml`                              | GEMC steering card for quick local runs                                              |
| `../coatjava_factories/CoatjavaFactory.java` | Optional coatjava bridge, in case of Java geometry services                          |
| `plugin/meson.build`                         | Optional C++ plugin registration for digitization or other runtime extensions        |

The main script should be executable and runnable directly from its directory:

```shell
cd geometry_src/dc
./dc.py 
```

Use PyVista options from `pygemc` when a system is ready for visual inspection:

```shell
./dc.py -pvb
```

Run GEMC with the local steering card:

```shell
gemc dc.yaml
gemc dc.yaml -gui
```

Sensitive geometry rows select their runtime plugin through the volume's `digitization` field. The optional
`digitization` key on a YAML `gsystem` entry has a narrower purpose: it tells GEMC which differently named plugin
to probe before parsing options, as when the `ec` and `pcal` systems share `ecal.gplugin`. FT has three sensitive
names (`ft_cal`, `ft_hodo`, and `ft_trk`), so its YAML keeps a plain `name: ft` entry. The options-only
`ft.gplugin` registers all three domains during the bootstrap probe; geometry loading then discovers and loads
the three digitizers from the sensitive rows.

<br/>

## Reference Checks

Use `scripts/compare_ascii_databases.py` to compare generated GEMC3 ASCII databases (geometry and
materials) with the matching [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags) reference files:

```shell
scripts/compare_ascii_databases.py dc
```

With no system arguments, the script checks every local `geometry_src/<system>/<system>.py` implementation. The
script maps GEMC2 and GEMC3 ASCII columns onto common geometry fields — name, mother, position, rotation, solid,
dimensions, material, digitization (GEMC2 `sensitivity`), and identifier (GEMC2 `identifiers`, expanded to a
canonical `name=value` form) — and compares only those field values by volume name, so formatting and
column-order differences do not hide real geometry matches. Materials are compared the same way by material
name (density, components, optical and scintillation properties), for systems that define custom materials.
Numeric spellings and the GEMC2/GEMC3 polycone array orders are normalized before comparison.

When any field differs the script prints the field-level mismatches and exits with status `1`; an all-match run
exits with status `0`.

<br/>

## Placement And Rotations

GEMC3 supports both Geant4 placement conventions through `GVolume.g4placement_type`:

| Value     | Meaning                                                                                |
|-----------|----------------------------------------------------------------------------------------|
| `active`  | Default GEMC3 behavior; uses `G4Transform3D(rotation, translation)`                    |
| `passive` | GEMC2/clas12Tags-compatible behavior; uses `G4PVPlacement(rotation, translation, ...)` |

CLAS12 detector volumes ported from GEMC2 should use the passive placement convention:

```python
gvolume.g4placement_type = "passive"
```

Keep ordered rotations ordered in the database. For example, do not flatten:

```text
ordered: yxz, 0*deg, 0*deg, 6*deg
```

GEMC applies ordered rotations in the specified order. This is required for DC and is expected to matter for
other CLAS12 systems ported from `clas12Tags`.

<br/>

## Coatjava

Some CLAS12 systems use coatjava so simulation geometry follows the same Java geometry service used by
reconstruction. This repository keeps coatjava local to `geometry_src`:

```shell
./geometry_src/install_coatjava.sh -l
```

Meson configure installs coatjava automatically if `geometry_src/coatjava` is missing. CI and Docker images must
provide the prerequisites first:

- Java
- Maven
- git-lfs
- jq

The helper scripts are:

| Path                               | Purpose                                                           |
|------------------------------------|-------------------------------------------------------------------|
| `geometry_src/install_coatjava.sh` | Installs the local coatjava copy                                  |
| `ci/install_coatjava_deps.sh`      | Installs Java, Maven, git-lfs, and jq in supported CI images      |
| `ci/setup_coatjava.sh`             | CI helper that installs prerequisites and then coatjava if needed |

Do not remove an existing coatjava installation unless the reset flag is explicitly requested.

Upcoming in the next release: configure verifies that the installed `lib/clas/coat-libs*.jar` exists.
A source checkout left by a failed build is reported as incomplete rather than already installed. Inspect
`build_coatjava.log` for the build failure before retrying with `-r`. Reset also works with macOS Bash 3.2
when no top-level JAR copies exist. Maven TLS certificate failures require a working Java trust store;
resetting the checkout does not resolve them.

Upcoming in the next release: on macOS with Maven using JDK 23 or newer, the installer uses the system
root-certificate keychain for Maven HTTPS connections. This resolves JLab certificate-chain failures when
the required CA is trusted by macOS but missing from the JDK's bundled CA store. TLS verification remains
enabled. Explicit trust-store settings in `MAVEN_OPTS`, `JAVA_TOOL_OPTIONS`, `JDK_JAVA_OPTIONS`, or the
checkout's `.mvn/jvm.config` take precedence; older JDKs and other operating systems retain their defaults.
See Oracle's
[Apple security provider][coatjava-apple-ca] and [JSSE trust-store settings][coatjava-jsse-ca].

[coatjava-apple-ca]:
  https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html
[coatjava-jsse-ca]:
  https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html

<br/>

## Build And Test

This repository is built with Meson and uses the GEMC and Geant4 dependencies configured under `meson/`.

Only **Geant4** must be present beforehand (load its module / `geant4-config` on `PATH`). GEMC does **not**
need to be pre-installed: if it is not found, it is compiled from the `gemc` subproject and installed into the
same `--prefix`. This is what lets CLAS12 systems be installed from scratch on a bare Geant4 environment (see
the callout in the [GEMC](#gemc) section).

Upcoming in the next release: the pygemc subproject manages both Python environments and installs
its dependencies during `meson install`, whether GEMC is already installed or built as a subproject.
Python 3.10-3.14 is supported, and `pymeshlab` remains required.

Configure, build, and test:

```shell
meson setup build --prefix="$PWD/install"
meson compile -C build
meson install -C build
meson test -C build --suite clas12 --print-errorlogs
```

**CLAS12 tests vs. GEMC core tests.** This repository's own tests all belong to the `clas12` suite (geometry
generation, detector construction in GEMC, CCDB connectivity, and the SRO checks), which is why the command
above and CI (`ci/build.sh`) run `--suite clas12`. The GEMC **core** tests belong to `gemc/src` and are not part of
this repository: when GEMC is compiled here as the `gemc` subproject it registers **none** of its own tests —
they exercise the uninstalled build-tree GEMC and are the responsibility of `gemc/src`'s own CI. A bare
`meson test -C build` here therefore runs only the `clas12` suite; the authoritative place to run the GEMC core
suite is the [`gemc/src`](https://github.com/gemc/src) repository itself. (The `-Dinclude-subproject-tests=true`
option governs the other bundled subprojects — CCDB, HIPO, clas12-cmag — not GEMC.)

Upcoming in the next release: each detector has a `gemc_<system>` smoke test in the `clas12` and `gemc`
suites. After geometry generation, it starts the installed GEMC, constructs the native and CAD geometry,
and loads the detector plugins with zero events and no magnetic field in an isolated temporary directory.
Once the geometry tests have populated `build/clas12.db`, rerun only construction with
`meson test -C build --suite gemc --print-errorlogs`. When GEMC is built as a subproject, install it before
testing so the executable has its required runtime directory layout.

To reuse an existing GEMC install instead of building it, pass `-Duse-gemc-location=<dir>` (or put its `gemc`
binary on `PATH`).

An installed GEMC takes precedence even when `subprojects/gemc` is a symlink to a local source checkout.
In that configuration, rebuilding CLAS12 does not rebuild the core. To include core changes, build and
install the owning GEMC repository first, then rebuild CLAS12. For the sibling `../src` checkout:

```shell
meson compile -C ../src/build
meson install -C ../src/build
```

Use these independent options to reuse existing library installations and magnetic field maps. The three
library options and configured field-plugin default are upcoming in the next release.

| Meson option | Path to supply |
| --- | --- |
| `-Duse-gemc-location=<dir>` | GEMC installation prefix |
| `-Duse-ccdb-location=<dir>` | CCDB installation prefix |
| `-Duse-hipo-location=<dir>` | HIPO installation prefix |
| `-Duse-clas12-cmag-location=<dir>` | clas12-cmag installation prefix |
| `-Duse-fields-location=<dir>` | Directory containing the CLAS12 magnetic field maps |

For example, to reuse all four:

```shell
meson setup build --prefix="$PWD/install" \
  -Duse-ccdb-location=/absolute/path/to/ccdb \
  -Duse-hipo-location=/absolute/path/to/hipo \
  -Duse-clas12-cmag-location=/absolute/path/to/clas12-cmag \
  -Duse-fields-location=/absolute/path/to/magfield
```

Each option defaults to empty and can be set independently. An empty library option preserves the existing
dependency setup. A supplied library path must be absolute and skips that subproject; invalid installations
fail configuration. Headers are expected under `include/` (also `includes/` for older clas12-cmag installations),
and libraries under `lib/` or `lib64/`. Meson's `-Dprefer_static=true` prefers static libraries when both kinds
are installed; static libraries used by plugins must be built with position-independent code. Installed CCDB
needs MySQL/MariaDB client development tools and SQLite; installed HIPO needs LZ4 and fmt development packages.
External installations are not copied by `meson install`.

With `-Duse-fields-location=<dir>`, no maps are fetched or installed, and the field plugin uses that directory
by default. An explicit field `dir` parameter still takes precedence. When the option is empty, maps come from
the `magfield` git-lfs subproject and are installed under `<prefix>/fields`; the plugin locates that directory
relative to its own installed location. Fetching the maps requires git-lfs.

GEMC itself is resolved in the same style. `-Duse-gemc-location=<dir>` uses the GEMC installed at that absolute
prefix (expecting `lib/pkgconfig/gemc.pc`). When the option is empty, an already-installed GEMC is used if found
through pkg-config or the `gemc` binary on `PATH`; otherwise the `gemc` subproject is built from source. Geant4
is never built: it must already be available (load the Geant4 module before configuring), and configuration
fails if it is missing.

Upcoming in the next release: bundled CCDB uses system SQLite through `ccdb_system_sqlite.patch`, avoiding its
private SQLite amalgamation. Existing unpatched CCDB subproject checkouts must be refreshed before rebuilding:

```shell
meson subprojects purge --confirm ccdb
```

Then configure a clean build directory so Meson fetches CCDB and applies the wrap patches.

The geometry tests run each registered Python system and write the combined SQLite database:

```shell
meson test -C build geometry_dc --print-errorlogs
sqlite3 build/clas12.db "select system, variation, run, count(*) from geometry group by 1,2,3;"
```

The CLAS12 system registry is currently in `meson.build`:

```meson
clas12_systems = [
    'beamline',
    'dc',
    'ec',
    'ft',
    'ftof',
    'ltcc',
    'magnets',
    'pcal',
]
```

Add a detector name to this list only when `geometry_src/<system>/<system>.py` is ready to generate valid GEMC
geometry.

<br/>

## CCDB Calibration Constants

The detector digitization plugins (`dc`, `ecal`, `ft_cal`, `ft_hodo`, `ftof`, `ltcc`) load their calibration
constants from CCDB. By default they connect to the JLab database at
`mysql://clas12reader@clasdb.jlab.org/clas12`; set the
`CCDB_CONNECTION` environment variable to point at a different server or a local SQLite snapshot
(`sqlite:///path/to/ccdb.sqlite`). Note this is the CCDB database, not the GEMC2 `clas12.sqlite` detector
database — pointing at the latter yields empty constants. On any CCDB failure (unreachable host, wrong database,
empty table) the plugins now abort the run with a clear error instead of silently producing empty digitized
output.

### MariaDB vs MySQL connector (macOS)

The CCDB client library needs care on macOS. The `clas12reader` account authenticates with
`mysql_native_password`, a scheme that Oracle **removed** from the MySQL client library in version 9.0 (it is
SHA1-based and was deprecated for security). A CCDB linked against MySQL 9.x therefore cannot authenticate to
clasdb and fails at connection time — this is a limitation of the client library, not a CCDB bug, and no CCDB
source change can restore a capability compiled out of the library. Install a connector that still provides it:

```shell
brew install mariadb-connector-c   # preferred: maintained; supports native_password and caching_sha2_password
# or
brew install mysql-client@8.4      # Oracle LTS that still ships native_password
```

The Meson build selects the CCDB connector automatically (`meson/meson.build`), preferring, in order,
`mariadb-connector-c`, `mysql-client@8.4`, `mysql-client`, then `mysql`, so a clean build links a working client
with no manual relink. If only MySQL 9.x is installed, CCDB still builds but connecting to clasdb fails with a
clear error until a compatible connector is installed (or the server account migrates to
`caching_sha2_password`).

There is a second, unrelated catch specific to MariaDB: `mariadb-connector-c` **enforces TLS by default**, while
clasdb runs without SSL, so an out-of-the-box MariaDB build fails with `Error 2026 (SSL is required, but the
server does not support it)`. The `ccdb` subproject is patched (via `subprojects/ccdb.wrap` `diff_files` →
`subprojects/packagefiles/ccdb_ssl_no_enforce.patch`) to disable TLS enforcement when built against MariaDB,
matching Oracle libmysqlclient's plaintext-fallback default. The patch is guarded with `#ifdef LIBMARIADB`, so it
is a no-op for the MySQL/Oracle clients (which removed that option and do not enforce TLS anyway). With that in
place, `mariadb-connector-c` connects to clasdb and is the recommended connector.

<br/>

## Plugin Path

CLAS12 system plugins are installed as `.gplugin` shared libraries under `<prefix>/lib/`. GEMC locates plugins
by searching, in order: `GEMC_PLUGIN_PATH`, its own `lib/` and `build/` directories, then the OS
dynamic-library search path (`LD_LIBRARY_PATH` on Linux, `DYLD_LIBRARY_PATH` on macOS).

The simplest setup is to install the CLAS12 systems into GEMC's own prefix, so the `.gplugin` libraries land in
the `lib/` directory GEMC already searches and no runtime variable is needed. GEMC's prefix is one level above
its `bin/` directory, so `command -v gemc` derives it:

```shell
meson setup build --prefix="$(dirname "$(dirname "$(command -v gemc)")")"
meson install -C build
gemc dc.yaml
```

If GEMC is on `PATH` but a different prefix is configured, Meson prints a warning at configure time. In that
case set `GEMC_PLUGIN_PATH` to the CLAS12 systems library directory before running `gemc`:

```shell
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
gemc dc.yaml
```

Or pass it on the command line:

```shell
gemc dc.yaml -plugin_path=/path/to/clas12-systems/lib
```

If a plugin is not found, GEMC prints the current value of `GEMC_PLUGIN_PATH` alongside the error to help
diagnose path problems.

The installed prefix from a Meson build exposes the plugin directory through a pkg-config file:

```shell
# After: meson install -C build --prefix=/my/clas12/prefix
export PKG_CONFIG_PATH=/my/clas12/prefix/lib/pkgconfig:$PKG_CONFIG_PATH
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
```

<br/>


## Plugin Build Model

System plugins use a registry pattern:

1. A detector-specific `geometry_src/<system>/plugin/meson.build` appends dictionaries to `clas12_plugins`.
2. The top-level `meson.build` is the only place that turns those entries into installed shared libraries.
3. Installed GEMC plugins must use the `.gplugin` suffix.

This keeps plugin installation consistent across CLAS12 systems and avoids each detector inventing its own build
logic.

### Logging Templates

Upcoming in the next release: plugin logging uses the complete-message `GLogger` API. Keep the English
sentence together and pass values through numbered placeholders:

```cpp
log->info(1, "Loaded %1 constants for run %2.", count, runno);
```

`debug`, `warning`, `error`, and `critical` use the same placeholder rules. Rebuild plugins against the
matching GEMC headers; the former concatenating calls must be migrated. Dynamic diagnostic text can be
passed as a value with `log->warning("%1", text)` so its percent signs remain literal.

The generated English catalog lives in `translations/en.yaml`; `translations/catalog.yaml` selects the
owning plugin sources. Regenerate or check it using the shared extractor from the sibling GEMC source tree:

```shell
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root .
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root . --check
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py validate-tree --root .
```

Edit English messages in C++, rather than the generated catalog. See the
[catalog guide](https://github.com/gemc/src/blob/main/translations/README.md) for translation validation.
Runtime logging selects the language automatically; `-language=it` selects Italian and `-language=en`
forces English. Missing messages retain their English text. Meson installs plugin catalogs under
`<prefix>/share/gemc/translations/clas12`; existing plugin search paths expose catalogs in other installation
prefixes. Rebuild plugins against matching GEMC headers and the new `glogging` library. The shared
Claude/Codex workflow generates language catalogs through the existing weekday cron job; its
`gemc/clas12-messages` entry uses validated, resumable batches and tracks the source git commit.
The Test workflow also validates every generated catalog without agents, checking required language files,
keys, placeholders, percent escapes, and whitespace. Missing messages report coverage with English fallback;
translation accuracy remains part of agent review.

<br/>

## Magnetic Field

CLAS12 uses a **mapped** magnetic field — the measured solenoid and torus field maps — rather than an analytic
model. The field is provided by the `gfieldclas12-cmag` plugin under `plugins/field/`, which reads the CLAS12
solenoid and torus binary maps through David Heddle's [cMag](https://github.com/JeffersonLab/clas12-cmag)
library (the `clas12-cmag` subproject) and returns the composite field at each step point.

The field is configured with the core GEMC generic `gfields` node, selecting this plugin with
`type: clas12-cmag`:

```yaml
gfields:
  - name: clas12
    type: clas12-cmag
    solenoid: Symm_solenoid_r601_phi1_z1201_13June2018
    torus: Symm_torus_r2501_phi16_z251_24Apr2018
    solenoid_scale: 1
    torus_scale: 1

global_field: clas12
```

The `global_field` value is the configured field name (`clas12` above), not the solenoid/torus map names. The
map names and the per-map scale factors belong to the `gfields` entry. This replaces the GEMC2
`global_field: Symm_solenoid_...:Symm_torus_...` style and the old hardcoded `binary_torus` /
`binary_solenoid` scale targets with explicit `torus`, `solenoid`, `torus_scale`, and `solenoid_scale`
parameters.

Any additional scalar keys (per-map displacements, overall origin/rotation, `interpolation`) are forwarded
verbatim to the plugin.

Field maps come from the `magfield` git-lfs subproject and are copied to `<prefix>/fields` during `meson
install` (see `meson/install_fields.py`); the plugin reads them from the `fields` directory installed next to
it (`<plugin_dir>/../fields`). Configuring with `-Duse-fields-location=<dir>` skips the subproject and points
at an existing maps directory instead (nothing is cloned or installed). No `FIELD` or `FIELD_DIR` environment
variable is needed at runtime; an explicit `dir` parameter can override the location.

<br/>

## Streaming Readout (SRO)

**Upcoming in the next release.** CLAS12 systems can emit streaming-readout (SRO) frames in the JLAB DAQ binary
format instead of, or alongside, ordinary event output. GEMC owns the generic `sro` streamer; a system plugin
supplies the payloads by exporting a `GSROImplementationFactory` next to its digitizer. Currently only **FT-Cal**
supplies SRO payloads (through `ft_cal.gplugin`); the other FT digitizers keep their normal output with no SRO
model.

Activate SRO from the command line by selecting the `sro` streamer format and the plugin that provides the
payloads, and by giving the acquisition a non-zero event time width:

```shell
gemc geometry_src/ft/ft.yaml -n=10000 \
  -gstreamer='[{format: sro, filename: ftcal_sro, implementation: ft_cal}]' \
  -eventTimeWidth='10*ns'
```

- `format: sro` selects GEMC's SRO streamer; `implementation: ft_cal` names the plugin that produces the
  payloads; `filename` is the output basename.
- `-eventTimeWidth` sets the spacing between consecutive events on the acquisition timeline. Its default of zero
  rejects an SRO run, so it must be set explicitly (the `10*ns` above is an example, not a measured CLAS12 beam
  parameter). Ordinary output runs do not need it.
- Output files are written per crate as `<basename>_r<resolved_run>_crate<crate>.ev`; reusing a basename and run
  overwrites them.

The FT bootstrap registrar `ft.gplugin` supplies the options for `ft_cal.gplugin`, so no extra options node is
needed. See [`geometry_src/sro/README.md`](geometry_src/sro/README.md) for the translation-table convention,
worker timing model (including `ft_cal_sro_min_signal_time`), the binary layout, and the `sro` test suite; the
ported DAQ definitions and their provenance live in [`geometry_src/sro/daq/README.md`](geometry_src/sro/daq/README.md).

<br/>

## Validation

For each ported detector, validate both the produced database rows and the runtime geometry behavior.

Recommended checks:

- Compare generated geometry rows against the GEMC2 reference under `geometry_source/<system>` in
  [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags).
- Confirm names, mothers, descriptions, positions, rotations, solids, parameters, and materials match where the
  fields are shared.
- Verify run and variation mappings are local to the system directory.
- Use PyVista exports for quick placement checks before running full Geant4.
- Run GEMC in batch and GUI modes when a detector has enough geometry to inspect.

For DC, the generated default geometry should token-match:

```text
https://github.com/gemc/clas12Tags/blob/main/geometry_source/dc/dc__geometry_default.txt
```

Known DC expectations:

- default run is `11`
- all DC volumes use `g4placement_type = "passive"`
- ordered rotations are preserved as `ordered: ...`
- obsolete `original` variation is not supported

<br/>

## CI And Releases

Upcoming in the next release, all container workflows build GEMC and CLAS12 systems from source on Geant4
base images published by [`gemc/g4install`](https://github.com/gemc/g4install).
The [workflow guide](.github/workflows/README.md) documents triggers, deployment authorization,
cross-repository contracts, permissions, retries, and expected skipped runs.

Relevant automation:

| Workflow              | Purpose                                                                             |
|-----------------------|-------------------------------------------------------------------------------------|
| `deploy.yml`          | Build GEMC and CLAS12 systems in Geant4 base images, then publish the images         |
| `pr-docker-image.yml` | Build a per-PR preview image so reviewers can test the branch without a local build |
| `sanitize.yml`        | Run CLAS12-system sanitizer builds without sanitizing third-party subprojects       |
| `codeql.yml`          | Static analysis                                                                     |
| `doxygen.yml`         | Documentation generation                                                            |
| `binary_tarballs.yml` | Rebuild and smoke-test GEMC after deployment                                        |
| `dev_release.yml`     | Development release automation                                                      |

Deploy images use the pattern:

```text
ghcr.io/gemc/clas12-systems:<gemc-tag>-<os>-<version>[-<arch>]
```

The base images come from:

```text
ghcr.io/gemc/g4install
```

Each pull request additionally publishes a ready-to-run, multi-arch preview image built from the branch
(`ghcr.io/gemc/clas12-systems:<gemc-tag>-almalinux-<version>-pr-<number>`), so authors and reviewers can test it
without a local build — see [Preview Container Image](CONTRIBUTING.md#preview-container-image) in the
contributing guide. The image is deleted automatically when the pull request is closed.

<br/>


## Documentation

- [CI workflow guide](.github/workflows/README.md)
- [GEMC homepage](https://gemc.github.io/home/)
- [Python API repository](https://github.com/gemc/pygemc)
- [GEMC2 / CLAS12 repository](https://github.com/gemc/clas12Tags)
