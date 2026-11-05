"""RICH native PMTs and spherical mirrors, translated from GEMC2 rich/geometry.pl."""

from pygemc import GVolume, build_cad as publish_cad

from rich_parameters import MODULE_SECTORS, RICH_DIR, SPHERICAL_MIRRORS, load_parameters


def quantities(value):
    return ", ".join(value.split())


def build_cad(configuration):
    """Publish the original, unoptimized engineering STLs and optical skin assignments."""
    placements = RICH_DIR / "cad" / f"cad_{configuration.variation}.gxml"
    publish_cad(configuration, placements, cad_dir="stls", passive=True,
                material_aliases={"Air_Opt": "G4_AIR_Optical"})


def build_rich(configuration):
    parameters = load_parameters()
    for module, sector in enumerate(MODULE_SECTORS[configuration.variation], 1):
        suffix = f"_m{module}"
        for spec in SPHERICAL_MIRRORS:
            name, description, position, rotation, color, solid, dimensions, material, style, sensitivity = spec
            volume = GVolume(name.format(suffix=suffix))
            volume.mother = f"AaRICH{suffix}"
            volume.description = description
            volume.position = quantities(position)
            volume.rotations = [quantities(rotation)]
            volume.color = color[:6]
            volume.material = material
            volume.style = int(style)
            if solid.startswith("Operation:"):
                volume.solidsOpr = solid.removeprefix("Operation:").format(suffix=suffix)
                volume.parameters = "0"
            else:
                volume.solid = f"G4{solid}"
                volume.parameters = quantities(dimensions)
            if sensitivity.startswith("mirror:"):
                volume.mirror = sensitivity.removeprefix("mirror: ").format(suffix=suffix)
            volume.publish_passive(configuration)

        pmt = 0
        for row in range(23):
            for column in reversed(range(6 + row)):
                pmt += 1
                name = f"MAPMT_{row}_{column}"
                sections = ((name, "G4_AIR_Optical", "444444", 1),
                            *((f"Al{side}_{name}", "G4_Al", "999999", 0)
                              for side in ("Top", "Bottom", "Left", "Right")),
                            (f"Socket_{name}", "G4_Cu", "ff9900", 1),
                            (f"Window_{name}", "Glass_H8500", "99bbff", 1),
                            (f"Photocathode_{name}", "G4_AIR_Optical", "999966", 1))
                for source, material, color, style in sections:
                    mother, position, rotation, solid, dimensions = parameters[source]
                    volume = GVolume(source + suffix)
                    volume.mother = f"AaRICH{suffix}" if source == name else mother + suffix
                    volume.description = "PMT mother volume"
                    volume.position = quantities(position)
                    volume.rotations = [quantities(rotation)]
                    volume.solid = f"G4{solid}"
                    volume.parameters = quantities(dimensions)
                    volume.material, volume.color, volume.style = material, color, style
                    if source.startswith("Photocathode_"):
                        volume.digitization = "rich"
                        volume.set_identifier("module", sector, "pad", pmt, "pixel", 1)
                    volume.publish_passive(configuration)
