# PESTO reading record

Source: Yamamoto, Marchi and Tabuada, PESTO, arXiv:2609.18082v1, 16 September 2026, https://arxiv.org/pdf/2609.18082v1.

All 8 pages / 573 extracted layout lines read to EOF, including appendices and 16 references. Figures 1–4 visually inspected on pages 1, 5 and 6. Theorems and proof checked against rasterized pages 4 and 7 because text extraction loses absolute-value bars. In particular, translation coefficients in Eq.6 ARE absolute values; an apparent signed-coefficient error in extracted text is not a paper error.

## Algorithm and conditions
Delaunay tetrahedra; order vertices by local incident-edge gap; six edge lengths plus orientation-signed largest edge form a rigid-invariant descriptor. Gap filter, nearest descriptor pairs, Horn rigid fit, local mean/covariance heuristic, then common-area surface minus residual cost. Settings: zeta .005, nu 50, eta 10, beta .0001, xi .02, gamma .018, m30,k5 after scaling into [-1,1]^3. Appendix A describes ray-consistent neighbor triangulation for surface area; replacing it with a convex hull would be a different method.

Assumption1 requires the returned four correspondences to relate to the TRUE transform within nondecreasing distance-dependent delta. Matching a tetrahedron does not independently certify this premise. With centered source A, s=sqrt(sigma2^2+sigma3^2), omega=sqrt(sum delta_i^2 + .75*(sum delta_i)^2), theorem1 needs gamma<s-2omega and a bound gamma on the ideal Procrustes residual. Under the exact rigid generative model ideal residual is zero, so gamma=0 is justified for our authored fixtures. It is not an observable correspondence-validity check for unknown real scans.

Rotation Frobenius bound b=2 sqrt(1-sqrt(1-(omega/(s-gamma))^2)). Translation bound uses absolute coefficients expressing each uncentered vertex through edge differences. Proof has intermediate index/sign typography that vanishes under triangle inequality; do not claim a disproved theorem from this text.

## Experiments and limits
KITTI11sequences, each scan next15; every10th point ~10k; FPFH controls <1k correspondences. Source recalls by0–2,...10–12m: PESTO .976,.936,.878,.825,.755,.692; TEASER .973,.928,.850,.708,.528,.352. Different input sizes and random-initialized ICP complicate speed/fairness interpretations. KITTI10m comparison: GeoTransformer99% vs PESTO85%; narrative isolated neural failures are not general superiority. Bounds checked on100scans, delta(r)=.1r+.02. Theoretical condition and actual-match assumption must remain visible. Source code not located by exact-title/author GitHub searches; absence not proven. No license permitting source redistribution established. No KITTI acquired or full PESTO replication claimed.

## Proposed useful extension
A task-space certificate desk: express the estimate about the source centroid, then bound displacement at a chosen map point. Ordinary centroid algebra cancels arbitrary coordinate-origin contributions. This is a certificate presentation/decision extension, not a new registration algorithm or theorem of unconditional correctness. A synthetic paired study will compare it to bounding rotation and translation separately, retain vacuous/undefined cases, and show deliberately wrong correspondences as assumption failures.
