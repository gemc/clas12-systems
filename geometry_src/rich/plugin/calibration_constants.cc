#include "rich.h"

bool RICH_digitization::loadConstantsImpl([[maybe_unused]] int runno,
                                         [[maybe_unused]] const std::string& variation) {
    // GEMC2 initializes only its fixed wiring, QE, and electronics model; it loads no CCDB tables.
    cells.clear();
    current_event = {-1, -1};
    return true;
}
