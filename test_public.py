import subprocess
import sys
import unittest

def probe(case, code):
    result = subprocess.run([sys.executable, "-c", code], input="", text=True,
                            capture_output=True, timeout=5)
    case.assertEqual(result.returncode, 0, result.stderr)

def check(case, args, expected, stdin=""):
    result = subprocess.run([sys.executable, "main.py"] + args.split(),
                            input=stdin, text=True, capture_output=True, timeout=5)
    if expected is None:
        case.assertNotEqual(result.returncode, 0, result.stderr)
        return
    case.assertEqual(result.returncode, 0, result.stderr)
    lines = result.stdout.splitlines()
    targets = expected.splitlines()
    case.assertEqual(len(lines), len(targets), result.stdout)
    for i, line in enumerate(lines):
        actual = line.split()
        target = targets[i].split()
        case.assertEqual(len(actual), len(target), line)
        for j, value in enumerate(target):
            if ((i == 0 and j < 2) or i == 2) and value not in ("NONE", "EMPTY"):
                case.assertAlmostEqual(float(actual[j]), float(value), delta=0.000001)
            else:
                case.assertEqual(actual[j], value)

class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 1 1 1 9 --trim 1', '3 1 1')

    def test_case_02(self):
        check(self, '--values 1 2 3 --trim 0', '2 2 1')

    def test_contract(self):
        probe(self, """
import main
a = [9, 2, 0, 3]
mean, count, low, high = main.trim(a, 1)
assert a == [9, 2, 0, 3]
assert abs(mean-2.5) <= 0.000001 and (count, low, high) == (2, 2, 3)
""")

class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 1 1 1 9 --trim 1 --replace', '3 1 1\n1 1 1 1\n1')

    def test_case_02(self):
        check(self, '--values 9 1 2 8 --trim 1 --replace', '5 5 2\n8 2 2 8\n5')

if __name__ == "__main__":
    unittest.main()