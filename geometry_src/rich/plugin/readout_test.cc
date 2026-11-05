#include "rich_pixel.h"
#include "rich_readout.h"
#include "Randomize.hh"
#include <set>
#include <stdexcept>

void require(bool condition) {
    if (!condition) throw std::runtime_error("RICH readout regression");
}

int main() {
    using namespace rich_readout;
    using namespace rich_constants;
    std::set<int> channels(anodeToMaroc.begin(), anodeToMaroc.end());
    require(channels.size() == 64 && *channels.begin() == 1 && *channels.rbegin() == 64);
    for (int pmt = 0; pmt < 391; ++pmt) {
        require(pmtToTile[pmt] >= 1 && pmtToTile[pmt] <= 140);
        require(pmtToTilePosition[pmt] >= 1 && pmtToTilePosition[pmt] <= 3);
    }
    for (int y = 1; y <= 8; ++y) {
        for (int x = 1; x <= 8; ++x) {
            require(pixel_number((4.5 - x) * 6, (4.5 - y) * 6) == (y - 1) * 8 + x);
        }
    }
    require(pixel_number(1000, 1000) == 1 && pixel_number(-1000, -1000) == 64);
    require(pixel_number(0, 0) == 28);
    require(quantum_efficiency(1, 1, 3.01) > 0.25);
    require(quantum_efficiency(1, 1, 4.59185185) == 0);
    require(quantum_efficiency(4, 1, 0.1) == 0 && quantum_efficiency(4, 1, 10) == 0);
    G4Random::setTheSeed(12345);
    for (int type : {8500, 12700}) {
        RichPixel electronics(type);
        for (int sample = 0; sample < 1000; ++sample) {
            electronics.Clear();
            require(electronics.GenerateTDC(1, 0));
            require(electronics.get_T2() > electronics.get_T1());
            require(electronics.get_T1() > -70 && electronics.get_T2() < 80);
        }
    }
}
