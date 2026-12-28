"""Check that the locked development tools are portable across CI runners."""

import tomllib
import unittest
from pathlib import Path
from typing import cast

LOCKFILE = Path(__file__).resolve().parents[1] / "mise.lock"


class MiseTests(unittest.TestCase):
	def test_linux_python_uses_baseline_x86_64(self) -> None:
		# A lock generated on an AVX-512 host can select x86_64_v4, which crashes on other runners.
		lock = tomllib.loads(LOCKFILE.read_text())
		url = cast(str, lock["tools"]["python"][0]["platforms.linux-x64"]["url"])
		self.assertIn("-x86_64-unknown-linux-gnu-", url)
