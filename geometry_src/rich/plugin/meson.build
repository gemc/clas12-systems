clas12_plugins += [{
    'name'                : 'rich',
    'sources'             : files('readoutSpecs.cc', 'process_gtouchable.cc',
                                   'calibration_constants.cc', 'load_tt.cc', 'rich_pixel.cc',
                                   'digitize_hit.cc', 'apply_thresholds.cc', 'apply_efficiency.cc'),
    'dependencies'        : [gemc_plugin_dep],
    'include_directories' : [include_directories('.')],
}]

rich_readout_test = executable('test_rich_readout', files('readout_test.cc', 'rich_pixel.cc'),
    dependencies : [gemc_plugin_dep, clhep_deps], install : false)
test('rich_readout', rich_readout_test, suite : ['clas12', 'rich'])
