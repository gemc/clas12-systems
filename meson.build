# Prefer static dependencies, including when GEMC is built as a subproject.
# Force suffix lib instead of variants like lib64.
project(
    'clas12-gemc-systems',
    'cpp',
    default_options : [
        'cpp_std=c++20',
        'default_library=static',
        'default_both_libraries=static',
        'prefer_static=true',
        'libdir=lib',
    ],
    version : run_command('ci/clas12_plugins_version.sh', check : true).stdout().strip(),
    meson_version : '>= 1.10.1',
)

project_description = 'CLAS12 geometry systems and plugins for GEMC'

if get_option('buildtype') == 'debug'
    add_project_arguments('-fno-omit-frame-pointer', language : 'cpp')
    add_project_arguments('-fno-optimize-sibling-calls', language : 'cpp')
    add_project_arguments('-O2', language : 'cpp')
endif

test_env = environment()
test_env.set('PYTHONDONTWRITEBYTECODE', '1')
test_env.prepend('PYTHONPATH', meson.project_source_root() / 'geometry_src')

fs = import('fs')
javac = find_program(
    '/opt/homebrew/opt/java/bin/javac',
    '/usr/local/opt/java/bin/javac',
    'javac',
    required : true,
)

# ---------------------------------------------------------------------------
# C++ plugin build infrastructure
#
# System plugin meson.build files append dictionaries to clas12_plugins:
#
#   clas12_plugins += [{
#       'name' : 'dc',
#       'sources' : files('dc.cc'),
#       'dependencies' : [gemc_dep],
#   }]
#
# The top-level loop below is the only place that turns those registry entries
# into installed GEMC shared-library plugins.
# ---------------------------------------------------------------------------
clas12_static_libs = {}
clas12_plugins = []
clas12_plugin_targets = []

subdir('meson')   # sets up ccdb, hipo-cpp, clas12-cmag, geant4, gemc deps

clas12_sanitize = get_option('clas12_sanitize')
if clas12_sanitize != 'none'
    clas12_sanitize_arg = '-fsanitize=' + clas12_sanitize
    add_project_arguments(
        clas12_sanitize_arg,
        '-fno-omit-frame-pointer',
        language : 'cpp',
    )
    add_project_link_arguments(clas12_sanitize_arg, language : 'cpp')
endif

# Validate the installed JAR, not just a directory left by an interrupted build.
# CI installs Java, git-lfs, and jq before this point.
coatjava_dir = meson.project_source_root() / 'geometry_src' / 'coatjava'
run_command(
    meson.project_source_root() / 'geometry_src' / 'install_coatjava.sh',
    '-l', check : true,
)

coatjava_classpath = ':'.join([
    coatjava_dir / 'lib' / 'clas' / '*',
    coatjava_dir / 'lib' / 'services' / '*',
    coatjava_dir / 'lib' / 'utils' / '*',
])

coatjava_factory_classes = custom_target(
    'coatjava_factory_classes',
    input   : 'geometry_src/coatjava_factories/CoatjavaFactory.java',
    output  : ['CoatjavaFactory.class', 'CoatjavaFactory$Options.class'],
    build_by_default : true,
    command : [
        javac,
        '-cp', coatjava_classpath,
        '-d', '@OUTDIR@',
        '@INPUT@',
    ],
)
test_env.set('COATJAVA_FACTORY_CLASSES', meson.current_build_dir())

# Python / geometry infrastructure (pygemc)
pygemc_sub = subproject('pygemc')
venv_bin   = pygemc_sub.get_variable('venv_bin')
python_exe = pygemc_sub.get_variable('python_exe')

test(
    'coatjava_installer', python_exe,
    args : files('ci/test_install_coatjava.py'),
    suite : 'clas12',
    timeout : 30,
    env : test_env,
)

# pygemc registers its own install hook, including when GEMC is already installed.

# Register geometry_src/ in the venv via a .pth file so every detector script
# can import clas12_common without per-detector sys.path boilerplate.
# Python processes .pth files at interpreter startup for any use of this venv.
run_command(
    python_exe, '-c',
    'import sys, sysconfig, pathlib; '
    + 'pathlib.Path(sysconfig.get_path("purelib"), "clas12_systems.pth").write_text(sys.argv[1])',
    meson.project_source_root() / 'geometry_src',
    check : true,
)
meson.add_install_script(python_exe, files('meson/install_geometry_path.py'))

sql_db = meson.project_build_root() / 'clas12.db'

# ---------------------------------------------------------------------------
# Per-system: geometry test + C++ plugin registry
#
# For each system listed below meson will:
#   1. Register a test() that runs geometry_src/<sys>/<sys>.py to build
#      the geometry into the SQLite database (requires coatjava pre-installed).
#   2. subdir() into geometry_src/<sys>/plugin/ so the system can register
#      any C++ plugin shared libraries in clas12_plugins.
#
# Add a new detector name to the list when its directory is ready.
# ---------------------------------------------------------------------------
clas12_systems = [
    'beamline',
    'dc',
    'ec',
    'ft',
    'ftof',
    'htcc',
    'ltcc',
    'magnets',
    'pcal',
    'rich',
]
geometry_test_timeout = 600

foreach sys : clas12_systems
    geo_dir    = 'geometry_src' / sys
    py_script  = geo_dir / sys + '.py'
    py_script_name = sys + '.py'
    plugin_dir = geo_dir / 'plugin'

    if fs.is_file(py_script)
        test(
            'geometry_' + sys,
            python_exe,
            args        : [py_script_name, '-f', 'sqlite', '-sql', sql_db],
            workdir     : meson.project_source_root() / geo_dir,
            is_parallel : false,
            env         : test_env,
            depends     : coatjava_factory_classes,
            priority    : 10,
            suite       : 'clas12',
            timeout     : geometry_test_timeout,
        )
    endif

    if fs.is_file(plugin_dir / 'meson.build')
        subdir(plugin_dir)
    endif
endforeach

# ---------------------------------------------------------------------------
# Output plugins (format-specific gstreamer plugins, not detector-geometry code)
# ---------------------------------------------------------------------------
subdir('plugins/hipo')
subdir('plugins/field')
subdir('hipo-histos')

# Keep plugin catalogs in their own domain alongside the framework catalogs at installation.
install_subdir('translations',
               install_dir: get_option('datadir') / 'gemc/translations/clas12',
               strip_directory: true,
               exclude_files: ['catalog.yaml', 'README.md'],
               install_tag: 'translations')

# ---------------------------------------------------------------------------
# Build and install all registered shared-library plugins
#
# clas12_common_inc puts geometry_src/ on every plugin's include path so all detectors can share
# headers such as clas12_ccdb.h (CCDB fetch helpers).
# ---------------------------------------------------------------------------
clas12_common_inc = include_directories('geometry_src')

foreach plugin : clas12_plugins
    plugin_target = shared_library(
        plugin['name'],
        plugin['sources'],
        install             : plugin.get('install', true),
        install_dir         : plugin.get('install_dir', get_option('libdir')),
        dependencies        : plugin.get('dependencies', []),
        include_directories : plugin.get('include_directories', []) + [clas12_common_inc],
        link_with           : plugin.get('link_with', []),
        name_prefix         : '',
        name_suffix         : 'gplugin',
        override_options    : ['b_staticpic=true', 'b_lundef=false'],
    )
    clas12_plugin_targets += plugin_target
endforeach

# GEMC needs its installed lib/ layout, even when compiled as a subproject. CI installs before testing;
# local subproject builds must also run `meson install -C build` before tests that launch GEMC.
gemc_test_depends = clas12_plugin_targets
if gemc_is_subproject
    gemc_test_path = get_option('prefix') / 'bin' / 'gemc'
    gemc_test_depends += gemc_exe
else
    gemc_test_path = gemc_exe.full_path()
endif

test(
    'clas12_binary_map_rotation', python_exe,
    args : [files('plugins/field/check_map_rotation.py'), gemc_test_path, meson.project_build_root()],
    depends : gemc_test_depends,
    env : test_env,
    suite : ['clas12', 'gemc'],
    timeout : 60,
)

foreach sys : clas12_systems
    test(
        'gemc_' + sys,
        python_exe,
        args : [
            files('scripts/check_geometry_gemc.py'),
            gemc_test_path,
            meson.project_build_root(),
            meson.project_source_root() / 'geometry_src' / sys,
            sql_db,
        ],
        depends : gemc_test_depends,
        env : test_env,
        suite : ['clas12', 'gemc'],
        # The serialized geometry tests have priority 10 and populate sql_db before these runs.
        priority : 0,
        timeout : geometry_test_timeout,
    )
endforeach

# Offline JLAB encoding and FT-Cal translation-table integration tests.
subdir('geometry_src/sro')

# ---------------------------------------------------------------------------
# CCDB connectivity smoke test
#
# A minimal standalone reproduction of the first calibration-table read done by the detector
# plugins' loadConstantsImpl (the LTCC single-photoelectron table). It validates that the CCDB
# client library selected for this build (see the connector selection in meson/meson.build and the
# MariaDB TLS patch in subprojects/ccdb.wrap) can connect to the database and return constants.
# It fails hard on any problem — a connection that cannot be opened, a query error, or an empty
# table — so a broken CCDB client/connector or an unreachable database is caught, not passed over.
# ---------------------------------------------------------------------------
ccdb_connect_example = executable(
    'ccdb_connect_example',
    files('geometry_src/ccdb_connect_example.cc'),
    dependencies : ccdb_dep,
    install      : false,
)
test(
    'ccdb_connect',
    ccdb_connect_example,
    suite   : 'clas12',
    env     : test_env,
    timeout : 60,
)

# ---------------------------------------------------------------------------
# CLAS12 magnetic field maps
#
# The clas12-cmag field plugin reads the maps from the "fields" directory installed next to it
# (<plugin_dir>/../fields), so no FIELD_DIR environment variable is needed at runtime.
#
# With -Duse-fields-location=<dir> the build uses an existing external maps directory as-is: nothing
# is cloned and nothing is installed. Otherwise the maps are taken from the magfield git-lfs
# subproject and copied into <prefix>/fields at `meson install`.
# ---------------------------------------------------------------------------
fields_location = get_option('use-fields-location')
if fields_location != ''
    fields_dir = fields_location
    message('Using external CLAS12 field maps at ' + fields_dir + ' (field-map install skipped).')
else
    fields_dir = get_option('prefix') / 'fields'
    magfield_proj = subproject('magfield')
    magfield_source_dir = magfield_proj.get_variable('magfield_source_dir')
    meson.add_install_script(
        python_exe,
        meson.project_source_root() / 'meson' / 'install_fields.py',
        magfield_source_dir,
        install_tag : 'fields',
    )
endif

# ---------------------------------------------------------------------------
# pkg-config file — exposes plugindir so CI can auto-discover installed plugins
#
#   export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
# ---------------------------------------------------------------------------
configure_file(
    input         : 'clas12-systems.pc.in',
    output        : 'clas12-systems.pc',
    configuration : {
        'PREFIX'    : get_option('prefix'),
        'PLUGINDIR' : get_option('prefix') / get_option('libdir'),
        'VERSION'   : meson.project_version(),
    },
    install       : true,
    install_dir   : get_option('libdir') / 'pkgconfig',
)
