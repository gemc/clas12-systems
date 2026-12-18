#!/usr/bin/env python3
from contextlib import closing

from pygemc import GConfiguration, autogeometry
from pygemc.api.gconfiguration import get_arguments

from clas12_common import index_detector_banks_by_run, replace_sqlite_detector_banks
from geometry import build_ec
from materials import define_materials
from variations import custom_variation_to_run, variation_to_run


def build_banks(cfg):
    for variation, run in {**variation_to_run, **custom_variation_to_run}.items():
        cfg.init_variation(variation)
        cfg.runno = run
        define_materials(cfg)
        build_ec(cfg)

    index_detector_banks_by_run(cfg)


def main():
    args = get_arguments()
    if args.factory not in (None, "sqlite"):
        build_banks(autogeometry("clas12", "ec"))
        return

    # pygemc commits each row as it publishes. Stage all of those writes
    # before opening the destination, so a failed build leaves it untouched.
    destination = args.dbhost
    args.dbhost = ":memory:"
    cfg = GConfiguration("clas12", "ec", args=args)
    with closing(cfg.sqlitedb):
        build_banks(cfg)
        if destination != ":memory:":
            replace_sqlite_detector_banks(cfg, destination)
        cfg.args.dbhost = destination
        cfg.show()


if __name__ == "__main__":
    main()
