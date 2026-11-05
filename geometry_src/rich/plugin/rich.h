#pragma once

#include "gemc/gdynamicDigitization/gdynamicdigitization.h"
#include <map>
#include <tuple>


class RICH_digitization : public GDynamicDigitization {
public:
    explicit RICH_digitization(const std::shared_ptr<GOptions>& options) : GDynamicDigitization(options) {
        log = std::make_shared<GLogger>(options, "RICH_digitization", "rich");
    }
    bool defineReadoutSpecsImpl() override;
    bool loadConstantsImpl(int runno, const std::string& variation) override;
    bool loadTTImpl(int runno, const std::string& variation) override;
    std::vector<std::shared_ptr<GTouchable>> processTouchableImpl(
        std::shared_ptr<GTouchable> touchable, G4Step* step) override;
    std::unique_ptr<GDigitizedData> digitizeHitImpl(GHit* hit, size_t hitn) override;
    bool apply_thresholds_impl(GHit* hit, GDigitizedData* data) override;
    bool apply_efficiency_impl(GHit* hit, GDigitizedData* data) override;
    bool efficiencies_are_intrinsic_impl() const override { return true; }
    bool decisionToSkipHit(double energy, const G4Step* step) override;

private:
    using PixelKey = std::tuple<int, int, int>;
    struct Response {
        double anchor, hit_time, delay, qe_throw, probability;
        int order;
    };
    std::map<PixelKey, std::vector<Response>> cells;
    std::pair<int, int> current_event = {-1, -1};
};
