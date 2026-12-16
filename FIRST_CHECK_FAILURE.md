# First independent-check failure

First collection commit70401b3, frozen collector e69bccd unchanged. Independent opposite-covariance SVD check failed on regular-0.0001-3-o0 wrong-match actual-error difference3.4734981557704714e-10 at fixed1e-10 tolerance. Fresh identical-implementation repeat45936float leaves exactly equal.

The checker conflated uniqueness/conditioning of a fitted rotation with independent correctness of a saved fit and its metrics. Wrong matches on symmetric tetrahedra may have ill-conditioned or nonunique best rotations. Correction: compare independently refitted residual objective at1e-10, directly recompute action errors using the saved transform, and verify saved rotation/translation optimality and orthogonality. Never change the first outcomes or expand the numeric tolerance. Honest coverage and all bound arithmetic retain their original thresholds. This is a validation amendment after outcomes, not a prospective checker freeze.
