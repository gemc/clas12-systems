#pragma once

#include "rich_constants.h"
#include <algorithm>
#include <cmath>

namespace rich_readout {
inline int pixel_number(double x, double y) {
    // GEMC2 treats both PMT types as H12700: 6 mm pitch, clamped to the outermost pixel.
    // Define the exact-axis case deterministically instead of dividing by zero in the source.
    auto coordinate = [](double position) {
        const int distance = std::min(3, static_cast<int>(std::abs(position / 6.0)));
        return position >= 0 ? 4 - distance : 5 + distance;
    };
    return (coordinate(y) - 1) * 8 + coordinate(x);
}

inline double quantum_efficiency(int sector, int pmt, double energy_eV) {
    using namespace rich_constants;
    auto nearest = [energy_eV](const auto& energies, const auto& efficiencies) {
        // Keep the source's strict interval/nearest-sample rule; avoid its final i+1 overrun.
        for (size_t i = 0; i + 1 < energies.size(); ++i) {
            if (energy_eV < energies[i] && energy_eV > energies[i + 1]) {
                return efficiencies[std::abs(energy_eV - energies[i]) <
                                    std::abs(energy_eV - energies[i + 1]) ? i : i + 1];
            }
        }
        return 0.0;
    };
    if (pmt < 1 || pmt > 391) return 0;
    return sector == 4 && pmtType[pmt - 1] == 8500 ? nearest(Ene_H8500, QE_H8500) :
                                                                  nearest(Ene_H12700, QE_H12700);
}

}
