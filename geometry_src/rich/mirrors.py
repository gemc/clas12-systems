"""Measured planar/spherical mirror surfaces and aerogel roughness from mirrors.pl."""

from pygemc import GMirror

from optical_grid import PHOTON_ENERGY
from rich_parameters import MODULE_SECTORS, RICH_DIR


def define_mirrors(configuration):
    roughness = GMirror("aerogel_surface_roughness")
    roughness.description = "rough surface"
    roughness.type = "dielectric_dielectric"
    roughness.finish, roughness.model, roughness.border = "ground", "unified", "SkinSurface"
    roughness.photonEnergy = PHOTON_ENERGY
    roughness.sigmaAlpha = 0.006
    roughness.publish(configuration)
    directory = RICH_DIR / "reflectivities"
    energy = " ".join(f"{float(item):.5f}*eV" for item in (directory / "phot_ene.txt").read_text().split())
    planar = ("A3", "B1", "B2", "A2R", "A2L", "A1R", "A1L")
    spherical = ("1", "2", "3", "4", "2C", "3C", "4C", "5", "5C", "6")
    for module in range(1, len(MODULE_SECTORS[configuration.variation]) + 1):
        for group, files in (("planar_comp", planar), ("spherical", spherical)):
            prefix = "plan" if group == "planar_comp" else "sph"
            for index, measurement in enumerate(files, 1):
                filename = f"refl_{prefix}_{measurement}.txt" if module == 2 else (
                    "refl_plan_avg.txt" if group == "planar_comp" else "refl_sphe_avg.txt")
                measurements = (directory / filename).read_text().split()
                reflectivity = " ".join(f"{float(value):.5f}" for value in measurements)
                surface = GMirror(f"rich_m{module}_mirror_{group}_{index}")
                surface.description = "rich mirror reflectivity"
                surface.type = "dielectric_metal"
                surface.finish, surface.model, surface.border = "ground", "unified", "SkinSurface"
                surface.photonEnergy, surface.reflectivity = energy, reflectivity
                surface.specularspike = " ".join(["0"] * len(energy.split()))
                surface.specularlobe = " ".join(["1"] * len(energy.split()))
                surface.backscatter = surface.specularspike
                surface.sigmaAlpha = 0.00025
                surface.publish(configuration)
