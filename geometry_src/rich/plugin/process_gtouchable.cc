#include "rich.h"
#include "rich_constants.h"
#include "rich_pixel.h"
#include "rich_readout.h"
#include "G4Event.hh"
#include "G4OpticalPhoton.hh"
#include "G4Run.hh"
#include "G4RunManager.hh"
#include "Randomize.hh"
#include <CLHEP/Units/SystemOfUnits.h>
#include <algorithm>
#include <cmath>

bool RICH_digitization::decisionToSkipHit(double energy, const G4Step* step) {
    if (step && step->GetTrack()->GetDefinition() == G4OpticalPhoton::Definition()) return false;
    return GDynamicDigitization::decisionToSkipHit(energy);
}

std::vector<std::shared_ptr<GTouchable>> RICH_digitization::processTouchableImpl(
    std::shared_ptr<GTouchable> touchable, G4Step* step) {
    using namespace CLHEP;
    const auto* manager = G4RunManager::GetRunManager();
    const auto* event = manager ? manager->GetCurrentEvent() : nullptr;
    const auto* run = manager ? manager->GetCurrentRun() : nullptr;
    const std::pair<int, int> event_key = {run ? run->GetRunID() : -1, event ? event->GetEventID() : -1};
    if (event_key != current_event) {
        cells.clear();
        current_event = event_key;
    }
    const auto gid = touchable->getIdentity();
    if (gid.size() < 3 || gid[1].getValue() < 1 || gid[1].getValue() > 391) return {};
    const auto& transform = step->GetPreStepPoint()->GetTouchableHandle()->GetHistory()->GetTopTransform();
    const auto local = transform.TransformPoint(step->GetPostStepPoint()->GetPosition());
    const int sector = gid[0].getValue(), pmt = gid[1].getValue();
    const int pixel = rich_readout::pixel_number(local.x() / mm, local.y() / mm);
    RichPixel electronics(sector == 4 ? rich_constants::pmtType[pmt - 1] : 12700);
    electronics.Clear();
    const bool fired = electronics.GenerateTDC(1, 0);
    const double qe_throw = G4UniformRand();
    const double probability = rich_readout::quantum_efficiency(
        sector, pmt, step->GetPreStepPoint()->GetTotalEnergy() / eV);
    auto& responses = cells[{sector, pmt, pixel}];
    const double time = step->GetPostStepPoint()->GetGlobalTime() / ns;
    const double window = gopts->getRequiredScalarDouble("rich_timeWindow") / ns;
    std::vector<std::shared_ptr<GTouchable>> result;
    for (int order : {1, 0}) {
        // GEMC2's appended trailing identifiers keep constructor time=0. Preserve their grouping.
        const double anchor = order == 1 ? time : 0;
        auto found = std::find_if(responses.begin(), responses.end(), [anchor, window](const Response& item) {
            return std::abs(anchor - item.anchor) <= window;
        });
        if (found == responses.end()) {
            const double delay = fired ? (order == 1 ? electronics.get_T1() : electronics.get_T2()) : -1;
            responses.push_back({anchor, time, delay, qe_throw, probability, order});
            found = responses.end() - 1;
        }
        auto edge = std::make_shared<GTouchable>(touchable, static_cast<int>(found - responses.begin()));
        edge->setIdentityValue(2, pixel);
        result.push_back(std::move(edge));
    }
    return result;
}
