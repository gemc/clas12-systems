"""Passive native solenoid and unchanged GEMC2 magnets CAD placements."""

from pathlib import Path

from pygemc import GVolume, build_cad as publish_cad

from solenoid_parameters import INNER_RADII, OUTER_RADII, Z_PLANES, Z_SHIFTS, Z_START


def build_solenoid(configuration):
    volume = GVolume("solenoid")
    volume.description = "Solenoid"
    volume.material = "G4_Cu"
    volume.color = "0000ff"
    volume.style = 1
    volume.position = f"0*cm, 0.0*cm, {Z_START + Z_SHIFTS[configuration.variation]:.15g}*mm"
    volume.make_polycone(zplane=Z_PLANES, iradius=INNER_RADII, oradius=OUTER_RADII)
    volume.publish_passive(configuration)


def build_cad(configuration):
    placements = Path(__file__).resolve().parent / "cad" / f"cad_{configuration.variation}.gxml"
    publish_cad(configuration, placements, cad_dir="stls", passive=True)
