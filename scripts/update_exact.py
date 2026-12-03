with open(r"c:\PRJ-530\scripts\build_exact_humanized.py", "r", encoding="utf-8") as f:
    content = f.read()

old_lim = '''            "We explicitly disclose several methodological limitations. (i) Data: All images originate from one "
            "laboratory-style source without field photographs, and hash checking cannot rule out near-duplicate leaves, "
            "making 98.57% an upper-bound performance indication. (ii) Statistics: The test set contains 25 images per class "
            "from a single split and training run without pinned random seeds. (iii) Calibration: Temperature was fitted and "
            "measured on the same validation set without independent test-set calibration. (iv) Thresholds: Quality, entropy, "
            "and confidence cutoffs were fixed design settings; error trade-offs remain unmeasured. (v) Risk index: AVI weights "
            "are rule-based heuristics unvalidated against harvest loss; the term 'yield' in the title refers only to this risk "
            "triage index. (vi) Ledger: The ledger operates on a single server, where proof-of-work acts as a rate limiter rather "
            "than decentralized consensus. (vii) Users: No farmer, extension-officer, or field trial was conducted, and "
            "interface latency was unmeasured."'''

new_lim = '''            "We explicitly disclose key limitations. (i) Data: All benchmark images originate from one laboratory "
            "repository without field photographs; hash checks cannot rule out near-duplicate leaves, making 98.57% an "
            "upper-bound estimate. (ii) Statistics: The test split contains 25 images per class from a single unseeded "
            "training run. (iii) Calibration: Temperature was fitted and evaluated on the same validation partition "
            "without independent test calibration. (iv) Safeguards: Quality, entropy, and confidence thresholds were fixed "
            "design settings with unmeasured error trade-offs. (v) Risk Index: AVI weights are heuristic rules unvalidated "
            "against harvest loss; 'yield' in the title refers strictly to this risk indicator. (vi) Ledger: The ledger runs "
            "on a single server where proof-of-work acts as a rate limiter, not decentralized consensus. (vii) Evaluation: "
            "No farmer or extension trials were conducted, and field latency was unmeasured."'''

old_concl = '''            "KrishiAI demonstrates that a lightweight MobileNetV2 leaf classifier can be wrapped with post-hoc calibration, "
            "input quality gates, uncertainty flags, crop-conflict reporting, an agronomic risk index, and a hash-chained "
            "ledger in a unified web platform. On a leakage-checked laboratory split of 350 images, it achieved 98.57% accuracy. "
            "Addressing our research questions: RQ1 holds within this benchmark dataset; for RQ2, temperature scaling yielded "
            "an exploratory validation ECE reduction from 1.52% to 1.29%; and for RQ3, integrated decision safeguards were "
            "successfully implemented and verified across 52 automated tests. Future work will evaluate the model on open-field "
            "photographs, optimize uncertainty thresholds via ROC analysis, calibrate AVI weights against empirical harvest "
            "loss data, and conduct formal usability trials with practicing farmers and extension officers."'''

new_concl = '''            "KrishiAI demonstrates that an edge-efficient MobileNetV2 classifier can be combined with post-hoc calibration, "
            "input quality gates, uncertainty flags, crop-conflict alerts, an agronomic risk index, and a cryptographic "
            "ledger in one web platform. On a leakage-checked split of 350 images, it achieved 98.57% accuracy. Answering "
            "our research questions: RQ1 holds within this benchmark; for RQ2, temperature scaling reduced validation ECE "
            "from 1.52% to 1.29%; and for RQ3, practical safeguards were verified through 52 automated tests. Future work "
            "will benchmark open-field datasets, optimize uncertainty thresholds via ROC analysis, validate AVI weights "
            "against empirical harvest loss, and conduct structured user trials with farmers and extension officers."'''

# Normalize line endings
content = content.replace("\r\n", "\n")
old_lim = old_lim.replace("\r\n", "\n")
new_lim = new_lim.replace("\r\n", "\n")
old_concl = old_concl.replace("\r\n", "\n")
new_concl = new_concl.replace("\r\n", "\n")

assert old_lim in content, "old_lim not found!"
assert old_concl in content, "old_concl not found!"

content = content.replace(old_lim, new_lim)
content = content.replace(old_concl, new_concl)

with open(r"c:\PRJ-530\scripts\build_exact_humanized.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated build_exact_humanized.py successfully!")
