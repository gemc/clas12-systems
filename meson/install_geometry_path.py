#!/usr/bin/env python3
"""Register the CLAS12 geometry sources in the installed Python environment."""

import os
from pathlib import Path
import subprocess
import sys


def main():
    if os.environ.get('GEMC_SKIP_PYTHON_ENV_INSTALL') == '1':
        return 0

    prefix = Path(os.environ.get('MESON_INSTALL_DESTDIR_PREFIX') or os.environ['MESON_INSTALL_PREFIX'])
    python = prefix / 'python_env' / 'bin' / 'python3'
    geometry = Path(__file__).resolve().parents[1] / 'geometry_src'
    subprocess.run([
        str(python), '-c',
        'import sys, sysconfig, pathlib; '
        'site = pathlib.Path(sysconfig.get_path("purelib")); '
        '(site / "clas12_systems.pth").write_text(sys.argv[1] + chr(10))',
        str(geometry),
    ], check=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
