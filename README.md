# Anchor Desk

[Study website](https://harsh23kashyap.github.io/anchor-desk/)

A task-point displacement certificate desk related to **PESTO: Formally Correct Registration of LiDAR Point Clouds with Limited Overlap**, Valen Yamamoto, Matteo Marchi and Paulo Tabuada, [arXiv:2609.18082v1](https://arxiv.org/abs/2609.18082v1).

This study preserves rotation/translation coupling at the source centroid when using a conditional rotation guarantee. It is an ordinary geometric bound presentation, not a new registration estimator, a full PESTO implementation, KITTI reproduction or an unconditional safety certificate. The unknown correspondence premise is explicit.

576 authored fixtures and576 cyclic wrong-match controls. 552 honest fixtures meet numerical conditions;24 do not. See FINDINGS.md, PROTOCOL.md, PAPER_NOTES.md and FIRST_CHECK_FAILURE.md. Conditional results and negative controls remain visible.

## Reproduce

Python3.12 and NumPy2.4.4:

```
python -m pip install -r requirements.txt
python check.py
python study.py --out repeat
python check_repeat.py
python analyse.py
python check_projection.py
node --check site/app.mjs
python scripts/build_site.py
python -m http.server 8000 --directory _site
```

Fresh repeat gate: all numeric leaves within1e-10; other values exact. Local and cloud executions distinguished in CLOUD_REPRODUCTION.json. Saved data include known ground truth for authored fixtures, never actual scanner measurements. Public content excludes upstream PDF/code and private contact records. Native checks and manual coverage limits are in UI_QA.md.
