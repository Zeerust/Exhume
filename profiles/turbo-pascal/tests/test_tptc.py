"""Unit tests for tptc.py: TP4 .TPM -> .MAP staging and batch lines, without DOS binaries."""
from __future__ import annotations

import os
import shutil
import sys
import tempfile
import unittest

TESTS = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(TESTS, "..", "tools"))
for p in (TESTS, TOOLS):
    if p not in sys.path:
        sys.path.insert(0, p)

import tptc


class TPTCTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="exhume-tp-tc-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _touch(self, *parts):
        path = os.path.join(self.tmp, *parts)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "wb").close()
        return path

    def test_tpmap_exe_in_tools_directory(self):
        exe = self._touch("TOOLS", "TPMAP.EXE")
        self.assertEqual(tptc._tp_tpmap_exe(self.tmp), exe)

    def test_tpmap_exe_case_insensitive(self):
        exe = self._touch("tools", "tpmap.exe")
        self.assertEqual(tptc._tp_tpmap_exe(self.tmp), exe)

    def test_tpmap_exe_root_fallback(self):
        exe = self._touch("TPMAP.EXE")
        self.assertEqual(tptc._tp_tpmap_exe(self.tmp), exe)

    def test_tpmap_exe_absent(self):
        self.assertIsNone(tptc._tp_tpmap_exe(self.tmp))

    def test_batch_runs_tpmap_after_compile(self):
        self.assertEqual(
            tptc.compile_batch("TPC.EXE", "/B", "MAIN.PAS", "MAIN", tpmap=True),
            ["TPC.EXE /B MAIN.PAS", "TPMAP.EXE MAIN > NUL"],
        )

    def test_batch_without_tpmap(self):
        self.assertEqual(
            tptc.compile_batch("TPC.EXE", "/B", "MAIN.PAS", "MAIN", tpmap=False),
            ["TPC.EXE /B MAIN.PAS"],
        )


if __name__ == "__main__":
    unittest.main()
