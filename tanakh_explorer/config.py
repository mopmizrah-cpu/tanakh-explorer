"""Filesystem locations and deployment switches.

Environment variables:

* ``TANAKH_DATA``     — data directory (default ``./data``);
* ``TANAKH_USER_DB``  — user database path (default ``<data>/user.sqlite``;
  on a read-only host such as a serverless platform, point it to ``/tmp``);
* ``TANAKH_PUBLIC=1`` — public multi-user mode: no shared server-side
  history, no server-wide custom methods, no on-demand re-validation, and
  bounded synchronous scans;
* ``TANAKH_SKIP_SQLITE=1`` — build only the fast-load cache, not the SQLite
  copy of the corpus (smaller deployments).
"""

from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("TANAKH_DATA", PROJECT_ROOT / "data"))
RAW_DIR = DATA_DIR / "raw"  # source files exactly as downloaded, never modified
BUILD_DIR = DATA_DIR / "build"  # derived corpus database and caches
# On Vercel (which sets VERCEL=1) the app runs as a public site on a read-only
# file system: public mode, user database in /tmp, no SQLite copy of the corpus.
ON_VERCEL = os.environ.get("VERCEL") == "1"
USER_DB = Path(os.environ.get("TANAKH_USER_DB", "/tmp/tanakh-user.sqlite" if ON_VERCEL else DATA_DIR / "user.sqlite"))
CORPUS_DB = BUILD_DIR / "corpus.sqlite"
MANIFEST = RAW_DIR / "manifest.json"
VALIDATION_REPORT = BUILD_DIR / "validation_report.json"
PUBLIC = os.environ.get("TANAKH_PUBLIC", "1" if ON_VERCEL else "0") == "1"
SKIP_SQLITE = os.environ.get("TANAKH_SKIP_SQLITE", "1" if ON_VERCEL else "0") == "1"
# limits of synchronous scans in public mode
PUBLIC_MAX_CONSTANT_SKIPS = 2000
PUBLIC_MAX_VARIABLE_RANGE = 40
PUBLIC_MAX_VARIABLE_LETTERS = 6

# Pinned upstream revisions, so every build is reproducible.
MAM_REPO = "bdenckla/MAM-basics"
MAM_COMMIT = "5c28eba09f95fd491afef38454149bde628ee2a7"
WLC_REPO = "openscriptures/morphhb"
WLC_COMMIT = "3d15126fb1ef74867fc1434be1942e837932691f"
