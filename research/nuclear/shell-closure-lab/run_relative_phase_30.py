"""Run just the 30 relative-phase tests against the saved Shell Closure Lab inputs."""
import importlib.util
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent


def suite():
    tests = unittest.TestSuite()
    for n in range(78, 81):
        source, = ROOT.glob(f'test-{n}-*/test_*.py')
        spec = importlib.util.spec_from_file_location(source.stem, source)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        group = unittest.defaultTestLoader.loadTestsFromModule(module)
        if group.countTestCases() != 10:
            raise RuntimeError(f'Expected ten checks in {source}')
        tests.addTests(group)
    return tests


if __name__ == '__main__':
    os.environ['OPENBLAS_NUM_THREADS'] = '1'
    result = unittest.TextTestRunner(verbosity=2).run(suite())
    if result.testsRun != 30 or result.skipped or not result.wasSuccessful():
        raise SystemExit(1)
