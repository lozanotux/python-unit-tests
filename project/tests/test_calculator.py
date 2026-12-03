import doctest
from project.src import calculator


def load_tests(loader, tests, ignore):
    tests.addTests(doctest.DocTestSuite(calculator))
    return tests
