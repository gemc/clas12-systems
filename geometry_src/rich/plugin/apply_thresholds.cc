#include "rich.h"

bool RICH_digitization::apply_thresholds_impl([[maybe_unused]] GHit* hit,
                                             [[maybe_unused]] GDigitizedData* data) {
    // The original electronics model applies its discriminator while generating the TDC edges.
    return false;
}
