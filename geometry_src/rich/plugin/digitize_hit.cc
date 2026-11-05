#include "rich.h"
#include "rich_constants.h"
#include <CLHEP/Units/SystemOfUnits.h>

std::unique_ptr<GDigitizedData> RICH_digitization::digitizeHitImpl(GHit* hit, size_t hitn) {
    const auto gid = hit->getGID();
    if (gid.size() < 3 || hit->nsteps() == 0) return nullptr;
    const int sector = gid[0].getValue(), pmt = gid[1].getValue(), pixel = gid[2].getValue();
    const auto found = cells.find({sector, pmt, pixel});
    const auto index = hit->getGTouchable()->getStepTimeAtElectronicsIndex();
    if (found == cells.end() || !index || *index < 0 || static_cast<size_t>(*index) >= found->second.size()) {
        return nullptr;
    }
    const auto& response = found->second[*index];
    auto data = std::make_unique<GDigitizedData>(gopts, hit);
    data->includeVariable("hitn", static_cast<int>(hitn));
    data->includeVariable("sector", sector);
    data->includeVariable("layer", rich_constants::pmtToTile[pmt - 1]);
    data->includeVariable("component", rich_constants::anodeToMaroc[pixel - 1] +
                          (rich_constants::pmtToTilePosition[pmt - 1] - 1) * 64);
    data->includeVariable("TDC_order", response.order);
    // GEMC2 uses its first post-step time; GHit stores pre-step times for generic true information.
    data->includeVariable("TDC_TDC", static_cast<int>(response.delay + response.hit_time));
    data->includeTransientVariable("rich_qe_throw", response.qe_throw);
    data->includeTransientVariable("rich_qe_probability", response.probability);
    return data;
}
