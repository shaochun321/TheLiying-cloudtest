"""Run the repository's offline unittest suite and check its required inventory."""
from collections import Counter
import os
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent


def test_ids(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from test_ids(item)
        else:
            yield item.id()


def main():
    os.chdir(HERE.parent)
    sys.path.insert(0, str(HERE.parent))
    required = (HERE / 'reference_tests.txt').read_text(encoding='utf-8').splitlines()
    suite = unittest.defaultTestLoader.discover('tests')
    found = list(test_ids(suite))
    missing = sorted(set(required) - set(found))
    added = sorted(set(found) - set(required))
    print(f'Required {len(required)}, discovered {len(found)}')
    print('Missing', missing)
    print('Additional', added)
    invalid = not required or bool(missing)
    for label, names in [('required', required), ('discovered', found)]:
        duplicates = [name for name, count in Counter(names).items() if count > 1]
        if duplicates:
            print(label, 'duplicates', duplicates)
            invalid = True
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
    print(f'Ran {result.testsRun}, failures {len(result.failures)}, errors {len(result.errors)}, '
          f'skipped {len(result.skipped)}, expected failures {len(result.expectedFailures)}, '
          f'unexpected successes {len(result.unexpectedSuccesses)}')
    if (invalid or result.testsRun != len(found) or result.skipped
            or result.expectedFailures or not result.wasSuccessful()):
        print('REVIEW_REQUIRED')
        return 1
    print('PASS_OFFLINE_ONLY')
    return 0


if __name__ == '__main__':
    sys.exit(main())
