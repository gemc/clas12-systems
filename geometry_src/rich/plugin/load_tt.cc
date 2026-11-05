#include "rich.h"

bool RICH_digitization::loadTTImpl([[maybe_unused]] int runno,
                                  [[maybe_unused]] const std::string& variation) {
    // RICH::tdc uses the fixed PMT-to-tile and anode-to-MAROC maps, as in GEMC2.
    translationTable = std::make_shared<GTranslationTable>(gopts);
    return true;
}
