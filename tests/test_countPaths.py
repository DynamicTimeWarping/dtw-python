import unittest
from math import comb

import numpy as np
from numpy.testing import *

from dtw import *
from dtw.countPaths import *


class Test_countPaths(unittest.TestCase):
    def test_large_path_counts(self):
        # Each symmetric2 path uses horizontal, vertical and diagonal steps.
        # Count these independently with the Delannoy formula.
        n = 30
        counts = [sum(comb(n, k) * comb(j, k) * 2**k for k in range(j + 1))
                  for j in range(n + 1)]
        for open_end in (False, True):
            with self.subTest(open_end=open_end):
                d = dtw(np.ones((n + 1, n + 1)), open_end=open_end)
                self.assertEqual(countPaths(d), sum(counts) if open_end else counts[-1])
                self.assertEqual(countPaths(d, debug=True)[-1].tolist(), counts)

    def test_rows_kept_for_step_pattern(self):
        # A predecessor may be more than one row back.
        d = dtw(np.ones((16, 16)), step_pattern="symmetricP2",
                window_type="sakoechiba", window_args={"window_size": 2})
        full = countPaths(d, debug=True)
        self.assertEqual(full.shape, (16, 16))
        self.assertEqual(countPaths(d), full[-1, -1])

    # From dtw()'s example
    def test_example_ds(self):
        ldist = np.full((6, 6), 1.0)
        ldist[1, :] = 0
        ldist[:, 4] = 0
        ldist[1, 4] = 0.01
        ds = dtw(ldist, keep_internals=True)
        pds = countPaths(ds)
        assert_equal(pds, 1683)

    def test_example_da(self):
        ldist = np.full((6, 6), 1.0)
        ldist[1, :] = 0
        ldist[:, 4] = 0
        ldist[1, 4] = 0.01

        da = dtw(ldist, step_pattern=asymmetric, keep_internals=True)
        pda = countPaths(da)
        assert_equal(pda, 51)
