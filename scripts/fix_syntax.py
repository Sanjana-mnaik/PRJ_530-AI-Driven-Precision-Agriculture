with open(r"c:\PRJ-530\scripts\build_exact_humanized.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace malformed ending
bad_part = """            "No farmer or extension trials were conducted, and field latency was unmeasured."
        )
    # Section VII Conclusion (was P88) (target ~768)
    (
        "KrishiAI shows how a MobileNetV2 leaf classifier",
        (
        (
            "KrishiAI demonstrates that an edge-efficient MobileNetV2 classifier can be combined with post-hoc calibration, "
            "input quality gates, uncertainty flags, crop-conflict alerts, an agronomic risk index, and a cryptographic "
            "ledger in one web platform. On a leakage-checked split of 350 images, it achieved 98.57% accuracy. Answering "
            "our research questions: RQ1 holds within this benchmark; for RQ2, temperature scaling reduced validation ECE "
            "from 1.52% to 1.29%; and for RQ3, practical safeguards were verified through 52 automated tests. Future work "
            "will benchmark open-field datasets, optimize uncertainty thresholds via ROC analysis, validate AVI weights "
            "against empirical harvest loss, and conduct structured user trials with farmers and extension officers."
        )
]"""

good_part = """            "No farmer or extension trials were conducted, and field latency was unmeasured."
        )
    ),
    # Section VII Conclusion (was P88) (target ~768)
    (
        "KrishiAI shows how a MobileNetV2 leaf classifier",
        (
            "KrishiAI demonstrates that an edge-efficient MobileNetV2 classifier can be combined with post-hoc calibration, "
            "input quality gates, uncertainty flags, crop-conflict alerts, an agronomic risk index, and a cryptographic "
            "ledger in one web platform. On a leakage-checked split of 350 images, it achieved 98.57% accuracy. Answering "
            "our research questions: RQ1 holds within this benchmark; for RQ2, temperature scaling reduced validation ECE "
            "from 1.52% to 1.29%; and for RQ3, practical safeguards were verified through 52 automated tests. Future work "
            "will benchmark open-field datasets, optimize uncertainty thresholds via ROC analysis, validate AVI weights "
            "against empirical harvest loss, and conduct structured user trials with farmers and extension officers."
        )
    ),
]"""

text = text.replace("\r\n", "\n")
bad_part = bad_part.replace("\r\n", "\n")
good_part = good_part.replace("\r\n", "\n")

assert bad_part in text, "bad_part not found"
text = text.replace(bad_part, good_part)

with open(r"c:\PRJ-530\scripts\build_exact_humanized.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Fixed build_exact_humanized.py syntax successfully!")
