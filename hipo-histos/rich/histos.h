#pragma once

#include "common.h"
#include "subsystems.h"
#include "hipo4/reader.h"
#include "TH1D.h"
#include "TH2D.h"
#include <array>
#include <memory>

class RICHHistos final : public SubsystemHistos {
public:
    explicit RICHHistos(const std::string& label);
    const std::string& label() const override { return label_; }
    long events() const override { return events_; }
    void fill(const hipo::bank& tdc, const hipo::bank& truth);
    void finalize() override {}
    void write(TDirectory* directory) const override;
    void save_plots(const std::string& directory) const override;
    std::vector<TH1*> comparison_histos() const override;
    std::vector<std::string> comparison_names() const override;
    std::vector<TH2*> comparison_2d_histos() const override;
    std::vector<std::string> comparison_2d_names() const override;

private:
    std::string label_, safe_label_;
    long events_ = 0;
    std::array<std::unique_ptr<TH1D>, 4> times_;
    std::array<std::unique_ptr<TH1D>, 2> multiplicity_;
    std::array<std::unique_ptr<TH2D>, 2> occupancy_;
    std::unique_ptr<TH1D> true_time_;
    std::unique_ptr<TH2D> xy_;
};

class RICHSubsystem final : public Subsystem {
public:
    const std::string& name() const override { return name_; }
    std::unique_ptr<SubsystemHistos> create_histos(const InputSpec&, const RunOptions&) const override;
    void process_file(const RunOptions&, const InputSpec&, SubsystemHistos&) const override;
private:
    std::string name_ = "rich";
};
