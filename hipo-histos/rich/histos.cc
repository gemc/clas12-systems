#include "rich/histos.h"
#include "TDirectory.h"
#include <iostream>
#include <stdexcept>

RICHHistos::RICHHistos(const std::string& label) : label_(label), safe_label_(sanitize_root_name(label)) {
    auto name = [&](const std::string& value) { return (safe_label_ + "_" + value); };
    for (int s = 0; s < 2; ++s) {
        const int sector = s == 0 ? 1 : 4;
        const std::string prefix = "rich_s" + std::to_string(sector);
        for (int order = 0; order < 2; ++order) {
            const std::string edge = order == 0 ? "trailing" : "leading";
            times_[2 * s + order] = std::make_unique<TH1D>(name(prefix + "_" + edge).c_str(),
                ("RICH sector " + std::to_string(sector) + " " + edge + " edge;TDC [ns];hits").c_str(),
                140, -100, 250);
            times_[2 * s + order]->SetDirectory(nullptr);
        }
        multiplicity_[s] = std::make_unique<TH1D>(name(prefix + "_multiplicity").c_str(),
            "RICH digitized edge multiplicity;edges/event;events", 200, -0.5, 199.5);
        occupancy_[s] = std::make_unique<TH2D>(name(prefix + "_occupancy").c_str(),
            "RICH hardware occupancy;tile;MAROC channel", 140, 0.5, 140.5, 192, 0.5, 192.5);
        multiplicity_[s]->SetDirectory(nullptr);
        occupancy_[s]->SetDirectory(nullptr);
    }
    true_time_ = std::make_unique<TH1D>(name("rich_true_time").c_str(),
        "RICH true hit time;time [ns];hits", 100, 0, 100);
    xy_ = std::make_unique<TH2D>(name("rich_xy").c_str(),
        "RICH true hit position;x [mm];y [mm]", 100, -5000, 5000, 100, -5000, 5000);
    true_time_->SetDirectory(nullptr);
    xy_->SetDirectory(nullptr);
}

void RICHHistos::fill(const hipo::bank& tdc, const hipo::bank& truth) {
    ++events_;
    std::array<int, 2> counts = {};
    for (int row = 0; row < tdc.getRows(); ++row) {
        const int sector = tdc.getInt("sector", row), order = tdc.getInt("order", row);
        const int tile = tdc.getInt("layer", row), channel = tdc.getInt("component", row);
        if ((sector != 1 && sector != 4) || order < 0 || order > 1 ||
            tile < 1 || tile > 140 || channel < 1 || channel > 192) continue;
        const int s = sector == 1 ? 0 : 1;
        times_[2 * s + order]->Fill(tdc.getInt("TDC", row));
        occupancy_[s]->Fill(tile, channel);
        ++counts[s];
    }
    for (int s = 0; s < 2; ++s) multiplicity_[s]->Fill(counts[s]);
    for (int row = 0; row < truth.getRows(); ++row) {
        if (truth.getInt("detector", row) != 18) continue;
        true_time_->Fill(truth.getDouble("avgT", row));
        xy_->Fill(truth.getDouble("avgX", row), truth.getDouble("avgY", row));
    }
}

std::vector<TH1*> RICHHistos::comparison_histos() const {
    return {times_[0].get(), times_[1].get(), times_[2].get(), times_[3].get(),
            multiplicity_[0].get(), multiplicity_[1].get(), true_time_.get()};
}

std::vector<std::string> RICHHistos::comparison_names() const {
    return {"rich_s1_trailing", "rich_s1_leading", "rich_s4_trailing", "rich_s4_leading",
            "rich_s1_multiplicity", "rich_s4_multiplicity", "rich_true_time"};
}

std::vector<TH2*> RICHHistos::comparison_2d_histos() const {
    return {occupancy_[0].get(), occupancy_[1].get(), xy_.get()};
}

std::vector<std::string> RICHHistos::comparison_2d_names() const {
    return {"rich_s1_occupancy", "rich_s4_occupancy", "rich_xy"};
}

void RICHHistos::write(TDirectory* directory) const {
    TDirectory::TContext context(directory->mkdir(safe_label_.c_str()));
    for (auto* histo : comparison_histos()) histo->Write();
    for (auto* histo : comparison_2d_histos()) histo->Write();
}

void RICHHistos::save_plots(const std::string& directory) const {
    ensure_directory(directory);
    for (auto* histo : comparison_histos()) {
        draw_overlay({histo}, {label_}, histo->GetTitle(), plot_file(directory, histo->GetName()));
    }
    for (auto* histo : comparison_2d_histos()) {
        draw_2d(histo, histo->GetTitle(), plot_file(directory, histo->GetName()));
    }
}

std::unique_ptr<SubsystemHistos> RICHSubsystem::create_histos(const InputSpec& input, const RunOptions&) const {
    return std::make_unique<RICHHistos>(input.label);
}

void RICHSubsystem::process_file(const RunOptions& options, const InputSpec& input,
                                SubsystemHistos& histos) const {
    auto& storage = dynamic_cast<RICHHistos&>(histos);
    hipo::reader reader;
    reader.open(input.path.c_str());
    hipo::dictionary dictionary;
    reader.readDictionary(dictionary);
    for (const char* name : {"RICH::tdc", "MC::True"}) {
        if (!dictionary.hasSchema(name)) throw std::runtime_error(input.path + " has no " + name + " bank");
    }
    hipo::bank tdc(dictionary.getSchema("RICH::tdc")), truth(dictionary.getSchema("MC::True"));
    hipo::event event;
    long count = 0;
    while (reader.next() && (options.max_events < 0 || count < options.max_events)) {
        reader.read(event);
        event.getStructure(tdc);
        event.getStructure(truth);
        storage.fill(tdc, truth);
        ++count;
    }
    std::cout << "  " << input.label << ": processed " << count << " events\n";
}
