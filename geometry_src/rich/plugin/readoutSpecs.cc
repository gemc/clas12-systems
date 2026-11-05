#include "rich.h"
#include <CLHEP/Units/SystemOfUnits.h>

bool RICH_digitization::defineReadoutSpecsImpl() {
    readoutSpecs = std::make_shared<GReadoutSpecs>(
        gopts->getRequiredScalarDouble("rich_timeWindow"), 0, CLHEP::cm, log);
    return true;
}

extern "C" GDynamicDigitization* GDynamicDigitizationFactory(const std::shared_ptr<GOptions>& options) {
    return new RICH_digitization(options);
}

extern "C" GOptions* definePluginOptions() {
    auto* options = new GOptions("rich");
    options->defineOption(GVariable("rich_timeWindow", 5.0, "RICH hit grouping window [ns]"),
                          "Sets the RICH electronics integration window. Default: 5 ns.");
    return options;
}
