#include "rich.h"

bool RICH_digitization::apply_efficiency_impl([[maybe_unused]] GHit* hit, GDigitizedData* data) {
    // Reuse the source's per-step draw for both edges and retain the first draw in a merged hit.
    return data->getTransientVariable("rich_qe_throw") > data->getTransientVariable("rich_qe_probability");
}
