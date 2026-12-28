"""Run unittest modules in parallel, or just the independent consumer scenarios."""

import argparse
import unittest
from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor
from io import StringIO
from time import monotonic


def cases(suite: unittest.TestSuite) -> Iterator[unittest.TestCase]:
	for test in suite:
		if isinstance(test, unittest.TestSuite):
			yield from cases(test)
		else:
			yield test


def run(test: unittest.TestSuite | unittest.TestCase) -> tuple[bool, str]:
	output = StringIO()
	result = unittest.TextTestRunner(stream=output, verbosity=2).run(unittest.TestSuite([test]))
	return result.wasSuccessful(), output.getvalue()


class Arguments(argparse.Namespace):
	consumer: bool = False


def main() -> None:
	start = monotonic()
	parser = argparse.ArgumentParser(description=__doc__)
	_ = parser.add_argument("--consumer", action="store_true", help="Run only the standalone distribution tests")
	args = parser.parse_args(namespace=Arguments())
	suite = unittest.defaultTestLoader.discover("tests", pattern="test_consumer.py" if args.consumer else "test*.py")
	if unittest.defaultTestLoader.errors:
		for error in unittest.defaultTestLoader.errors:
			print(error)
		raise SystemExit(1)
	if not suite.countTestCases():
		parser.error("No tests discovered")

	# Keep module fixtures together and isolate changes to os.environ between workers.
	jobs = cases(suite) if args.consumer else iter(suite)
	failed = False
	with ProcessPoolExecutor(max_workers=3) as pool:
		for passed, report in pool.map(run, jobs):
			print(report, end="")
			if not passed:
				failed = True
	print(f"Ran {suite.countTestCases()} tests in {monotonic() - start:.3f}s")
	if failed:
		raise SystemExit(1)


if __name__ == "__main__":
	main()
