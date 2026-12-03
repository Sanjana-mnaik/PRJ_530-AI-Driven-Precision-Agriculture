with open(r"c:\PRJ-530\scripts\build_exact_humanized.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lim_lines = [
    '        (\n',
    '            "We explicitly disclose key limitations. (i) Data: All benchmark images originate from one laboratory "\n',
    '            "repository without field photographs; hash checks cannot rule out near-duplicate leaves, making 98.57% an "\n',
    '            "upper-bound estimate. (ii) Statistics: The test split contains 25 images per class from a single unseeded "\n',
    '            "training run. (iii) Calibration: Temperature was fitted and evaluated on the same validation partition "\n',
    '            "without independent test calibration. (iv) Safeguards: Quality, entropy, and confidence thresholds were fixed "\n',
    '            "design settings with unmeasured error trade-offs. (v) Risk Index: AVI weights are heuristic rules unvalidated "\n',
    '            "against harvest loss; \'yield\' in the title refers strictly to this risk indicator. (vi) Ledger: The ledger runs "\n',
    '            "on a single server where proof-of-work acts as a rate limiter, not decentralized consensus. (vii) Evaluation: "\n',
    '            "No farmer or extension trials were conducted, and field latency was unmeasured."\n',
    '        )\n',
]

new_concl_lines = [
    '        (\n',
    '            "KrishiAI demonstrates that an edge-efficient MobileNetV2 classifier can be combined with post-hoc calibration, "\n',
    '            "input quality gates, uncertainty flags, crop-conflict alerts, an agronomic risk index, and a cryptographic "\n',
    '            "ledger in one web platform. On a leakage-checked split of 350 images, it achieved 98.57% accuracy. Answering "\n',
    '            "our research questions: RQ1 holds within this benchmark; for RQ2, temperature scaling reduced validation ECE "\n',
    '            "from 1.52% to 1.29%; and for RQ3, practical safeguards were verified through 52 automated tests. Future work "\n',
    '            "will benchmark open-field datasets, optimize uncertainty thresholds via ROC analysis, validate AVI weights "\n',
    '            "against empirical harvest loss, and conduct structured user trials with farmers and extension officers."\n',
    '        )\n',
]

# Lines 474 to 487 is old lim
# Lines 491 to 501 is old concl
out_lines = lines[:474] + new_lim_lines + lines[487:491] + new_concl_lines + lines[501:]

with open(r"c:\PRJ-530\scripts\build_exact_humanized.py", "w", encoding="utf-8") as f:
    f.writelines(out_lines)

print("Updated lines successfully!")
