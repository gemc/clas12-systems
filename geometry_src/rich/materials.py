"""RICH MAPMT, carbon fiber, and tile-specific aerogel materials from materials.pl."""

import math

from pygemc import GMaterial

from optical_grid import PHOTON_ENERGY
from rich_parameters import MODULE_SECTORS, RICH_DIR


def values(items):
    return " ".join(f"{value:.15g}" for value in items)


def define_materials(configuration):
    components = (
        ("BoromTriOxide", "2.55", "B 2 O 3"),
        ("MagnesiumOxide", "3.58", "Mg 1 O 1"),
        ("IronTriOxide", "5.242", "Fe 1 O 3"),
        ("SilicOxide", "2.00", "Si 1 O 1"),
        ("SodMonOxide", "2.00", "N 1 O 1"),
        ("CalciumOxide", "3.3", "Ca 1 O 1"),
        ("AluminiumOxide", "3.97", "Al 2 O 3"),
        ("Glass_H8500", "2.76", "G4_SILICON_DIOXIDE 0.8071 G4_BORON_OXIDE 0.126 "
         "G4_SODIUM_MONOXIDE 0.042 G4_ALUMINUM_OXIDE 0.022 G4_CALCIUM_OXIDE 0.001 G4_Cl 0.001 "
         "G4_MAGNESIUM_OXIDE 0.0005 G4_FERRIC_OXIDE 0.0004"),
        ("Photocathode_H8500", "2", "K 1 Cs 1 Sb 1"),
        ("epoxy", "1.16", "H 32 N 2 O 4 C 15"),
        ("CarbonFiber", "1.75", "G4_C 0.745 epoxy 0.255"),
    )
    energies = [float(value.split("*")[0]) for value in PHOTON_ENERGY.split()]
    for name, density, composition in components:
        material = GMaterial(name)
        material.density = density
        parts = composition.split()
        for element, amount in zip(parts[::2], parts[1::2]):
            if name in ("Glass_H8500", "CarbonFiber"):
                material.addMaterialWithFractionalMass(element, float(amount))
            else:
                material.addNAtoms(element, int(amount))
        if name == "Glass_H8500":
            material.photonEnergy = PHOTON_ENERGY
            material.indexOfRefraction = " ".join(["1.473"] * len(energies))
            material.absorptionLength = " ".join(["42*m"] * len(energies))
        material.publish(configuration)

    for module in range(1, len(MODULE_SECTORS[configuration.variation]) + 1):
        for index, line in enumerate((RICH_DIR / f"Aerogel_module{module}.txt").read_text().splitlines(), 1):
            _, layer, tile, thickness, n400, p1, p2, a0, _, clarity = map(float, line.split()[:10])
            wavelengths = [1.2398 / energy for energy in energies]
            refractive = [n400 / 1.0494 * math.sqrt(1 + p1 * (wave * 1000) ** 2 /
                          ((wave * 1000) ** 2 - p2 ** 2)) for wave in wavelengths]
            material = GMaterial(f"aerogel_module{module}_layer{int(layer)}_component{int(tile)}")
            material.description = f"Aerogel tile {index}"
            material.density = f"{(n400 * n400 - 1) / 0.438:.15g}"
            material.addMaterialWithFractionalMass("G4_SILICON_DIOXIDE", 1.0)
            material.photonEnergy = PHOTON_ENERGY
            material.indexOfRefraction = values(refractive)
            if thickness and a0 and clarity:
                material.absorptionLength = " ".join([f"{thickness / -math.log(a0):.15g}*mm"] * len(energies))
                material.rayleigh = " ".join(f"{wave ** 4 / clarity:.15g}*cm" for wave in wavelengths)
            else:
                material.absorptionLength = " ".join(["10000*mm"] * len(energies))
                material.rayleigh = material.absorptionLength
            material.mie = " ".join(["15.12*cm"] * len(energies))
            material.mieforward, material.miebackward, material.mieratio = 0.999, 1, 1
            material.publish(configuration)
