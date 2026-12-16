# Prospective protocol — Anchor-aware displacement desk

Frozen before collection. Not a full PESTO replication. No upstream implementation is redistributed.

## Question
How much does preserving rotation/translation coupling at the source centroid tighten a task-point displacement upper bound relative to separately bounding translation at the origin, for the same conditional PESTO rotation guarantee?

## Derivation and control
For four known correspondences x_i and yhat_i=R x_i+t+epsilon_i with ||epsilon_i||<=d, Procrustes translation is mean(yhat)-Rhat mean(x). For any point q, action error is at most d + ||R-Rhat||_2 ||q-mean(x)||. For rotations in3D the spectral difference is Frobenius difference /sqrt2. Use paper Eq5 with gamma0 and omega=4d, only when s>2omega and full rank. Anchor bound=d+(b/sqrt2)||q-mu||. Ordinary separate-origin bound=d+(b/sqrt2)(||mu||+||q||). Their difference follows triangle inequality; no discovery or improved estimator claim. Never treat an undefined bound as a pass.

## Frozen design
6 tetrahedra: regular, stretched, flat, thin, skew, nearly planar. Coordinates defined in study.py before outcome collection. Four noise radii [.0001,.001,.01,.05]; 3 translated coordinate origins [[0,0,0],[10,0,0],[0,100,0]]; seeds0..7 =>576 fits. Same seed/shape/noise uses identical centered noise and true rotation across origins, enabling paired coordinate-origin comparison. True rotation sampled from normalized Gaussian quaternion and translation [.2,-.1,.3]. Noise independently sampled uniformly in a3D ball with radius d. Query q is centroid +[.4,.2,.1]. Record residual, singular values, true rotation/action error, conditional bounds, validity, and triangle inequality ordering; all invalid regimes retained. Primary: arithmetic mean anchor/separate ratio among theorem-admissible cases, descriptive only, no confidence intervals on authored fixtures. Also report maximum action error/bound and valid counts, per origin, shape and noise. No tuning/rerun selection based on results.

## Wrong-match controls
For every fixture cyclically permute target correspondences. Fit without using truth; record small-fit-residual possibilities and actual max true-model noise versus declared d. The same algebraic numbers can be shown but MUST be labeled unlicensed when true correspondence premise fails. This is an authored premise diagnostic, not a calibrated real-world detector. Do not include these in conditional coverage denominator.

## Validation
Independent checker recomputes fits using polar SVD, direct pointwise transforms, s and Eq5; compares saved arithmetic with <=1e-10 tolerance, premise and domain decisions exact. Directly test actual error<=bound+1e-10 only for admissible honest fixtures. Compare paired-origin invariance and ordinary-bound >= anchor. Fresh repeat all numeric leaves <=1e-10, nonnumeric exact. Save any first failures and corrections; never overwrite first outcomes. Pin dependencies before collection. Cloud repeats after public curation; report scope separately.

## Application
Interactive projected3D tetrahedron/map-point view, actual saved-case selectors, coordinate-origin comparison, bounds and premise gates, wrong-match toggle, saved review/export and full editor. No live safety guarantee, robot deployment or real LiDAR benchmark claim. Prospective extension beyond fixtures (real scanner noise and actual match verification) remains unrun.
