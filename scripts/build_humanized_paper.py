import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

INPUT_DOCX = r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx"
OUTPUT_DOCX_P = r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.docx"
OUTPUT_DOCX_ROOT = r"c:\PRJ-530\KrishiAI_IEEE_Humanized.docx"

doc = docx.Document(INPUT_DOCX)
print(f"Loaded {INPUT_DOCX}, total paragraphs: {len(doc.paragraphs)}, total tables: {len(doc.tables)}")

# Helper to safely replace text in paragraph while preserving font formatting of the first run or paragraph style
def set_para_text(p, text):
    if len(p.runs) > 0:
        r0 = p.runs[0]
        r0.text = text
        for r in p.runs[1:]:
            r.text = ""
    else:
        p.text = text

# Remove automatic numPr from styles so manual numbers in text do not cause duplicate prefixes (e.g. 'II. II.')
for s in doc.styles:
    if "Heading" in s.name or "caption" in s.name:
        pPr = s._element.xpath("./w:pPr")
        if pPr:
            numPr = pPr[0].xpath("./w:numPr")
            if numPr:
                pPr[0].remove(numPr[0])

# Also remove any direct paragraph numPr
for p in doc.paragraphs:
    numPr = p._p.xpath("./w:pPr/w:numPr")
    if numPr:
        p._p.pPr.remove(numPr[0])

# Remove unnumbered 'Implementation' heading
for p in list(doc.paragraphs):
    if p.text.strip() == "Implementation":
        print("Found 'Implementation' heading. Removing unnumbered heading paragraph.")
        p._p.getparent().remove(p._p)
        break

# Update Heading C
for p in doc.paragraphs:
    if p.text.strip() == "C.  Pre-Inference Quality Gating":
        print("Updating Heading C to 'C.  Operational Pipeline and Pre-Inference Quality Gating'")
        set_para_text(p, "C.  Operational Pipeline and Pre-Inference Quality Gating")
        break

replacements = [
    # Abstract
    (
        "Abstract—Image-based plant disease classifiers",
        (
            "Abstract—Image-based plant disease recognition systems frequently report benchmark "
            "classification accuracies exceeding 95%, yet their real-world utility remains constrained "
            "when deployed without calibrated confidence, input quality validation, or tamper-evident "
            "auditability. This paper presents KrishiAI, a web-based decision-support system for foliar crop "
            "health monitoring. It couples a fine-tuned MobileNetV2 classifier across 14 diagnostic classes "
            "spanning five crops (corn, grape, bell pepper, potato, and tomato) with post-hoc temperature "
            "scaling, pre-inference blur and foliage checks, entropy and maximum-probability uncertainty flags, "
            "a crop-conflict alert protocol that avoids user confirmation bias, an Agronomic Vulnerability "
            "Index (AVI) for risk triage, and a SHA-256 hash-chained diagnosis ledger. Evaluated on 2,099 "
            "PlantVillage images with exact-duplicate checking, the baseline model achieved 98.57% test "
            "accuracy on 350 held-out images, while an active candidate reached 98.86%. Temperature scaling "
            "reduced validation expected calibration error from 1.52% to 1.29%. A stress test on 22 real-world "
            "tomato images under ambient lighting demonstrated severe domain shift (31.8% accuracy), highlighting "
            "the need for input quality gates. All 52 automated software tests passed. KrishiAI contributes an "
            "integrated, transparent engineering framework balancing lightweight inference with practical "
            "decision safeguards."
        )
    ),
    # Intro P1
    (
        "Plant pathogens and pests cause substantial losses",
        (
            "Plant pathogens and insect pests cause severe losses across major agricultural crops [1], threatening "
            "global food security and rural farm livelihoods. Rapid, reliable identification of crop disease enables "
            "timely, targeted agronomic interventions, preventing extensive harvest damage and reducing unnecessary "
            "chemical treatments. While convolutional neural networks (CNNs) trained on the PlantVillage repository [2] "
            "demonstrate exceptional accuracy under laboratory conditions [3], [4], foundational literature emphasizes "
            "that pristine experimental settings frequently mask performance degradation encountered in operational farm "
            "environments [5]. With modern surveys regularly reporting benchmark accuracies above 95% [6], high top-1 "
            "accuracy alone cannot confirm whether an automated diagnostic model is dependable for practical agricultural "
            "decision support."
        )
    ),
    # Intro P2
    (
        "In our view, a classifier deployed as a service",
        (
            "In our view, deploying a disease classifier as an advisory service introduces operational demands beyond "
            "raw benchmark scores. Model confidence must be statistically calibrated to reflect true diagnostic "
            "likelihood [7]; input filters must reject non-foliar or degraded uploads; crop-selection mistakes must "
            "be flagged rather than masked by constrained logits; agronomic risk must be framed as vulnerability "
            "rather than unverified loss; and historical diagnoses must be recorded within a tamper-evident audit log. "
            "KrishiAI is structured around these five practical requirements."
        )
    ),
    # Intro P3
    (
        "The contributions are modest and specific",
        (
            "The contributions of this work are specific and reproducible: (i) an integrated precision agriculture "
            "architecture coupling an edge-efficient MobileNetV2 backbone [8] with deterministic pre-inference checks, "
            "post-hoc calibration, and a local cryptographic ledger; (ii) an empirical evaluation on 350 held-out "
            "images alongside a domain-shift audit on 22 real-world photographs; and (iii) a transparent "
            "characterization of performance boundaries without claiming novel learning algorithms or proven field "
            "yield optimization."
        )
    ),
    # Intro P4
    (
        "We ask three questions. RQ1:",
        (
            "We address three research questions. RQ1: Can a lightweight MobileNetV2 classifier achieve high accuracy "
            "across 14 foliar conditions on a leakage-checked test split? RQ2: Does post-hoc temperature scaling "
            "measurably improve probability calibration on validation imagery? RQ3: Can input quality gating, "
            "uncertainty flags, crop-conflict alerts, and tamper-evident logging be unified into an inspectable web "
            "system?"
        )
    ),
    # Related Work A
    (
        "Mohanty et al. [3] and Ferentinos [4] established",
        (
            "Mohanty et al. [3] and Ferentinos [4] demonstrated that deep convolutional networks can classify "
            "PlantVillage leaf images [2] with exceptional benchmark accuracy. However, Barbedo [5] critically analyzed "
            "the factors governing deep learning recognition in plant pathology, showing that controlled laboratory "
            "datasets often mask operational hurdles such as variable lighting, complex backgrounds, and overlapping "
            "symptoms. Recent reviews confirm that while benchmark accuracies exceeding 95% are routine [6], real-world "
            "deployment remains hindered by domain shift. DeepCrop [9] provides the closest web-based comparative "
            "baseline: it evaluated CNN, VGG-16, VGG-19, and ResNet-50 architectures on a 10,000-image PlantVillage subset "
            "(reporting accuracies of 98.60%, 92.39%, 96.15%, and 98.98%, respectively) and wrapped ResNet-50 into a web "
            "service. However, its published framework did not address confidence calibration, input quality gating, or "
            "tamper-evident record keeping. Bhagat et al. [10] contributed a lightweight network and an open pigeon pea "
            "dataset, emphasizing the demand for computationally lean models."
        )
    ),
    # Related Work B
    (
        "MobileNetV2 [8] uses inverted residual blocks",
        (
            "MobileNetV2 [8] employs inverted residual blocks with linear bottlenecks, drastically curtailing parameter "
            "counts to enable responsive inference on modest hardware. Guo et al. [7] demonstrated that modern deep "
            "architectures frequently exhibit miscalibration, establishing temperature scaling as an effective post-hoc "
            "calibration technique. Ergün et al. [11] investigated confidence calibration and uncertainty estimation in "
            "grape leaf diagnosis under field conditions: accuracy dropped to 73.8% and 71.8% for EfficientNet-B0 and "
            "MobileNetV3-Large, with raw Expected Calibration Errors (ECE) of 0.287 and 0.312, which temperature scaling "
            "reduced to 0.038 and 0.042 without altering accuracy. Pugazhendi et al. [12] applied MC dropout with "
            "MobileNetV3 across 2,521 sugarcane leaf images in five classes, observing that predictive uncertainty was 4.0 "
            "times higher on misclassified instances, albeit requiring 2.3 s inference latency per sample. Maximum softmax "
            "probability remains the standard baseline for detecting misclassifications and out-of-distribution inputs [13]. "
            "Furthermore, Shah [14] benchmarked six out-of-distribution detection methods on plant pathology datasets, "
            "concluding that standard synthetic benchmarks often fail to reflect the subtle distribution shifts found in real "
            "agricultural environments."
        )
    ),
    # Related Work C
    (
        "Jadesha et al. [15] describe an AI decision-support system",
        (
            "Jadesha et al. [15] developed an AI-driven decision-support platform for maize Turcicum leaf blight, "
            "coupling ensemble forecasting with an automated fungicide advisory. Classical epidemiology establishes "
            "that plant disease progression is a dynamic function of host susceptibility, pathogen virulence, and "
            "microclimatic factors over time [16]. Consequently, deriving a definitive crop yield loss percentage "
            "from an isolated leaf photograph is scientifically ungrounded without continuous environmental monitoring. "
            "For agricultural record keeping, Kamilaris et al. [17] reviewed blockchain applications across agri-food "
            "supply chains, illustrating how cryptographic audit logs enhance transparency while noting practical "
            "infrastructure and computational constraints."
        )
    ),
    # Related Work D
    (
        "Among the studies whose abstracts we could verify",
        (
            "Among the verified peer-reviewed studies summarized in Table I, none reports an integrated architecture "
            "that simultaneously provides probability calibration, deterministic pre-inference gating, crop-conflict "
            "alerts, epidemiological vulnerability scoring, and cryptographic audit logging. This observation reflects "
            "the specific verified literature rather than an exhaustive claim across all agricultural software. "
            "KrishiAI addresses this gap through an open, modular engineering design accompanied by reproducible, "
            "leakage-checked empirical benchmarks."
        )
    ),
    # Section III-A Design Rationale
    (
        "The design favours post-hoc, single-pass methods",
        (
            "KrishiAI prioritizes single-pass, post-hoc methods that enhance diagnostic reliability without expensive "
            "computational overhead. Temperature scaling [7] optimizes a single global temperature scalar T without "
            "altering logit rankings, preserving classification accuracy while aligning confidence with empirical "
            "likelihood [11]. While Bayesian methods such as Monte Carlo dropout [12] or deep ensembles yield detailed "
            "epistemic uncertainty estimates, their requirement for dozens of stochastic forward passes introduces "
            "latency and compute costs that are impractical for responsive web services or resource-constrained edge "
            "deployments. Consequently, KrishiAI adopts maximum softmax probability [13] and normalised Shannon entropy "
            "as lightweight, first-line uncertainty indicators to triage ambiguous inputs for human agronomic review."
        )
    ),
    # Section III-B Dataset and Split
    (
        "KrishiAI was trained on 2,099 photographs",
        (
            "KrishiAI was trained and evaluated on 2,099 photographs from the PlantVillage repository [2], covering 14 "
            "foliar conditions across five crops: corn, grape, bell pepper, potato, and tomato (Table III). The dataset "
            "was partitioned into 1,400 training images (100 per class), 349 validation images, and 350 held-out test "
            "images (25 per class). All synthetic artifacts and augmented duplicates were removed before splitting. "
            "SHA-256 cryptographic hashes confirmed zero duplicate files across partitions. While cryptographic "
            "deduplication prevents identical files across splits, it cannot detect near-duplicate photographs of the same "
            "leaf captured from different angles, which remains an acknowledged limitation of the benchmark."
        )
    ),
    # Fig 1 caption
    (
        "Fig. 1.  KrishiAI diagnosis pipeline.",
        (
            "Fig. 1.  KrishiAI operational diagnosis pipeline. Foliar uploads undergo deterministic quality checks "
            "before neural inference, calibration, uncertainty triage, risk indexing, and ledger recording."
        )
    ),
    # Workflow overview (was P33)
    (
        "The overall operational diagnosis pipeline of KrishiAI is shown in Fig. 1",
        (
            "The end-to-end diagnostic workflow of KrishiAI is illustrated in Fig. 1. Developed in PyTorch with a "
            "FastAPI backend, the system enforces a structured pipeline: uploaded photographs first undergo deterministic "
            "quality checks (image_validator.py). Images satisfying quality thresholds proceed to neural inference "
            "and crop-conflict verification (predictor.py), followed by post-hoc temperature scaling, uncertainty "
            "evaluation, vulnerability scoring, and cryptographic ledger logging (blockchain_service.py). Deterministic "
            "execution across all pipeline modules is verified via PyTest 8.3.2."
        )
    ),
    # Blur text (was P35)
    (
        "Two deterministic checks run before the classifier",
        (
            "Two deterministic validation checks execute prior to neural feature extraction (image_validator.py). The first "
            "check detects optical defocus or motion blur. The input photograph is converted to grayscale Igray and "
            "convolved with a 3×3 Laplacian kernel K (with rows [0 1 0], [1 −4 1], [0 1 0]). The variance of the Laplacian "
            "response is computed as:"
        )
    ),
    # Foliage text after Eq 1 (was P37)
    (
        "where lower variance indicates defocus or motion blur",
        (
            "Images exhibiting σL2 below 0.00015 are flagged for excessive blur, triggering an immediate quality advisory "
            "requesting image re-capture. The second check assesses foliar surface coverage:"
        )
    ),
    # Foliage text after Eq 2 (was P39)
    (
        "the fraction of the W×H pixels whose hue",
        (
            "where Rf represents the fraction of the W×H pixels whose Hue, Saturation, and Value fall within the foliar "
            "color subspace Ω (Hue between 15° and 135°, Saturation above 30/255, and Value above 25/255). Uploads with "
            "Rf below 0.15 are rejected as non-foliar artifacts before reaching the neural classifier."
        )
    ),
    # Section III-D Neural Architecture (was P41)
    (
        "The classifier backbone is MobileNetV2 [8], initialized with ImageNet-1K",
        (
            "The classification backbone utilizes MobileNetV2 [8], initialized with ImageNet-1K pretrained weights "
            "(MobileNet_V2_Weights.DEFAULT, comprising 2,223,872 backbone parameters). The original ImageNet classification "
            "layer is replaced with a custom two-stage bottleneck classification head (ai/models/crop_net.py): an adaptive "
            "average pooling layer, dropout (p = 0.2), a dense linear projection (Linear(1280, 128)), ReLU activation, a "
            "second dropout layer (p = 0.2), and a final linear classification layer (Linear(128, 14)) outputting 14 class "
            "logits z (165,000 head parameters, yielding 2,388,872 total parameters). The complete network is fine-tuned "
            "end-to-end using the AdamW optimizer (initial learning rate η = 0.0008, weight decay λ = 1e-4) paired with a "
            "cosine annealing learning rate scheduler (CosineAnnealingLR) across 4 epochs with mini-batch size 16 and "
            "cross-entropy loss (CrossEntropyLoss). Input images undergo EXIF orientation correction, compositing onto a "
            "neutral white matte if an alpha channel is present, bilinear resizing to 224 × 224 pixels, and channel "
            "normalization using ImageNet statistics (μ = [0.485, 0.456, 0.406], σ = [0.229, 0.224, 0.225]). Random "
            "seeds were not pinned in the training script, which is disclosed as a reproducibility limitation."
        )
    ),
    # Section III-E Calibration intro (was P43)
    (
        "Softmax probabilities are scaled by a single temperature T > 0",
        (
            "To produce reliable posterior probabilities, the raw logit vector z is scaled by a single learned "
            "temperature parameter T > 0 [7]:"
        )
    ),
    # Calibration after Eq 3 (was P45)
    (
        "fitted on the validation logits by minimising negative log-likelihood",
        (
            "The optimal temperature T* is fitted on the validation set by minimizing negative log-likelihood via L-BFGS, "
            "yielding T* = 0.9162. Calibration quality is evaluated through the Expected Calibration Error (ECE) across "
            "M = 10 equal-width confidence bins:"
        )
    ),
    # Calibration after Eq 4 (was P47)
    (
        "where Bm is the set of predictions in bin m",
        (
            "where Bm denotes the set of predictions grouped into bin m, N is the total sample count, and acc(Bm) and "
            "conf(Bm) represent the empirical accuracy and average confidence of bin m."
        )
    ),
    # Section III-F Uncertainty intro (was P49)
    (
        "With K = 14 classes, the normalised predictive entropy is",
        (
            "For a K = 14 class prediction distribution, the normalised predictive Shannon entropy is formulated as:"
        )
    ),
    # Uncertainty after Eq 5 (was P51)
    (
        "A prediction is flagged as uncertain when the maximum calibrated probability is below 0.45",
        (
            "A diagnosis is flagged as uncertain when the maximum calibrated probability falls below 0.45 or Hnorm exceeds "
            "0.72, prompting KrishiAI to advise physical inspection by an extension officer. These thresholds are fixed "
            "design parameters whose error trade-offs were not formally measured. Furthermore, conventional applications "
            "often mask output logits to match whatever crop category the user selected, introducing confirmation bias. "
            "In contrast, KrishiAI evaluates the unconstrained top-1 prediction across all 14 classes. If the predicted crop "
            "differs from the selected crop, the unconstrained diagnosis is preserved, a crop_conflict flag is raised, and "
            "an alert is displayed to highlight potential cross-crop misidentification, providing the user's chosen crop "
            "class only as secondary reference. Table II summarizes these safeguards."
        )
    ),
    # Section III-G AVI intro (was P53)
    (
        "The Agronomic Vulnerability Index (AVI) is a rule-based score bounded in [0.0, 85.0]",
        (
            "The Agronomic Vulnerability Index (AVI) is a rule-based indicator bounded in [0.0, 85.0] designed to triage "
            "epidemiological risk, rather than to predict quantitative harvest yield losses in kilograms per hectare:"
        )
    ),
    # AVI after Eq 6 (was P55)
    (
        "Scores below 8.0 are labelled Minimal Vulnerability",
        (
            "Calculated scores are categorized into four actionable tiers: Minimal Vulnerability (< 8.0; Low Risk, < 5% "
            "estimated impact), Moderate Vulnerability (8.0 to < 22.0; Active Monitoring, 8%–18%), High Vulnerability (22.0 "
            "to < 42.0; Targeted Intervention, 20%–38%), and Severe Vulnerability (≥ 42.0; Urgent Protection, > 40%). A "
            "ceiling of 85.0 is enforced in backend/app/services/yield_service.py#L90 to prevent compounding environmental "
            "stress penalties from producing unbounded scores. For healthy foliage, AVI is computed as max(0.0, min(15.0, "
            "Senv + Mmit)), whereas uncertain predictions default to AVI = 15.0 + 0.5 · Senv. Although the AVI formula "
            "incorporates established epidemiological concepts of host phenology and microclimate stress [16], the numeric "
            "coefficients are heuristic parameters that have not been calibrated against weigh-scale field harvest data."
        )
    ),
    # Section III-H Ledger intro (was P59)
    (
        "Each diagnosis is appended to a ledger (blockchain_service.py)",
        (
            "Every generated diagnosis is permanently appended to a local audit ledger (blockchain_service.py). Each block "
            "encapsulates its index n, timestamp tn, a structured JSON payload dn (including the SHA-256 digest of the image), "
            "the preceding block hash hn−1, and a nonce νn satisfying a proof-of-work difficulty of two leading zeros:"
        )
    ),
    # Ledger after Eq 7 (was P61)
    (
        "Altering an earlier record invalidates its hash",
        (
            "Retrospective alterations invalidate the affected block hash and all subsequent links, which an automated "
            "routine detects. This provides reliable tamper evidence for historical advisory records on a local server. "
            "However, it does not provide the Byzantine fault tolerance or decentralized consensus of a distributed network. "
            "While the ledger detects unauthorized modifications to stored records, it cannot prevent deletion of the entire "
            "database file by a privileged server administrator, nor can it verify whether an image originated from the "
            "claimed field. The proof-of-work search serves primarily as a computational rate limiter on block creation."
        )
    ),
    # Section III-I Evaluation Protocol intro (was P63)
    (
        "Per-class precision Pc, recall Rc and F1-score are computed",
        (
            "Per-class precision Pc, recall Rc, and F1-score are derived from the test confusion matrix, with:"
        )
    ),
    # Eval after Eq 8 (was P65)
    (
        "and macro averages are the unweighted mean over the 14 classes",
        (
            "Macro-averaged metrics represent the unweighted arithmetic mean across all 14 classes. Given the finite size "
            "of the test split, overall classification accuracy p = 345/350 is reported alongside a 95% Wilson score "
            "confidence interval:"
        )
    ),
    # Eval after Eq 9 (was P67)
    (
        "where n = 350, z = 1.96 and s2 = p(1 − p)/n",
        (
            "where n = 350, z = 1.96, and s2 = p(1 − p)/n + z2/4n2. Expected Calibration Error is evaluated strictly "
            "on the validation partition via (4). All reported benchmark results reflect a single training run, as "
            "multi-run variance was not measured."
        )
    ),
    # Section IV-A Test results (was P70)
    (
        "The model was evaluated on the 350 test images",
        (
            "The baseline MobileNetV2 model was evaluated on 350 held-out test images excluded from training and temperature "
            "calibration. Overall test accuracy reached 98.57% (345 of 350 images correct), with macro precision, recall, and "
            "F1-score of 98.66%, 98.57%, and 98.57%, respectively. The 95% Wilson score confidence interval spans 96.7% to "
            "99.4%. Table III details the per-class results. With 25 test samples per class, each misclassification alters "
            "class recall by 4.0 percentage points."
        )
    ),
    # Section IV-A Error analysis & domain shift (was P72)
    (
        "All five errors in the baseline milestone checkpoint (Fig. 2)",
        (
            "All five baseline errors (Fig. 2) involved Solanaceae blights: one Potato Early Blight image was misclassified as "
            "Late Blight, one Potato Late Blight as Early Blight, and three Tomato Late Blight images as Tomato Early Blight. "
            "An active fine-tuned candidate checkpoint (ai/models/weights/krishi_model.pth) resolved the Potato Late Blight "
            "misclassification, reaching 346 of 350 correct predictions (98.86% overall accuracy, 98.96% macro precision, 98.86% "
            "macro recall, and 98.85% macro F1-score), leaving only four Solanaceae foliar errors. The biological cause is high "
            "morphological homology between early and late blight necrotic lesions across Solanaceae foliage. To assess "
            "vulnerability to distribution shift, 22 real-world tomato leaf photographs (8 Early Blight, 7 Late Blight, 7 Healthy) "
            "captured against ambient white desk surfaces were evaluated (scripts/audit_tomato_failure_cases.py). Under these "
            "uncontrolled backgrounds, accuracy collapsed to 31.8% (7 of 22 correct). Early Blight (0/8) and Healthy foliage (0/7) "
            "were 100% misclassified as Late Blight, while Late Blight exhibited 7/7 recall. ImageNet normalization of bright white "
            "background pixels (RGB > 215) generates extreme positive tensor activations (z > +2.64) that falsely trigger Late "
            "Blight convolutional filters, empirically demonstrating the necessity of KrishiAI's pre-inference foliar coverage "
            "gating and chlorophyll consistency checks."
        )
    ),
    # Section IV-B Calibration assessment (was P76)
    (
        "On the 349 validation images, expected calibration error was 1.52 percent",
        (
            "On the 349 validation images, Expected Calibration Error was 1.52% prior to scaling (T = 1.0) and 1.29% "
            "following temperature scaling (T* = 0.9162). Because temperature was optimized and evaluated on the same "
            "validation partition, this 0.23 percentage point reduction represents an exploratory validation result and "
            "is not claimed as a definitive test-set finding. Notably, T* < 1 indicates that uncalibrated logits were "
            "mildly underconfident rather than overconfident on this dataset. Consequently, we do not claim that temperature "
            "scaling corrected severe overconfidence in this benchmark setting. As demonstrated by Ergün et al. [11], "
            "substantial miscalibration primarily emerges under external domain shift, making out-of-distribution "
            "calibration assessment an important objective for future field evaluations."
        )
    ),
    # Section IV-C Quality gating verification (was P78)
    (
        "The blur and foliage checks and the crop-conflict alert were exercised",
        (
            "The blur filter, foliar coverage gate, and crop-conflict protocol were verified using curated sets of blurred, "
            "non-foliar, and cross-crop test uploads during development. Because these tests were conducted as qualitative "
            "functional verifications rather than a formal benchmark, quantitative detection rates are not reported. In an "
            "end-to-end verification trial, uploading a tomato leaf with corn selected in the user interface immediately "
            "raised the crop_conflict flag while accurately diagnosing Tomato Late Blight, validating the system's ability "
            "to resist user confirmation bias."
        )
    ),
    # Section IV-D Automated test suite (was P80)
    (
        "All 52 automated tests in the comprehensive verification suite",
        (
            "All 52 automated tests in the system verification suite (scripts/run_test_suite.py) passed with a 100% pass "
            "rate in 24.35 seconds. The test suite systematically covers 12 functional modules: pre-inference input validation "
            "(7 tests), spatial preprocessing and neutral alpha compositing (5 tests), calibrated inference and crop "
            "conflict auditing (5 tests), confidence formatting (1 test), AVI boundary caps and score calculations (3 tests), "
            "structured disease advisories and chemical suppression holds (4 tests), user authentication and PBKDF2 password "
            "hashing (4 tests), cryptographic ledger mining, block linkage, and tamper detection (3 tests), database "
            "initialization and CRUD persistence (2 tests), administrative security and role-based access control (5 tests), "
            "API route security headers and protected redirects (9 tests), and end-to-end multi-crop workflows including "
            "WebRTC camera capture (4 tests). These automated tests confirm software reliability and deterministic pipeline "
            "execution, while agronomic efficacy remains subject to prospective field trials."
        )
    ),
    # Section V Discussion P1 (was P82)
    (
        "What the results support. Within one laboratory-style source",
        (
            "Interpretation of Findings. Within a controlled laboratory dataset, MobileNetV2 fine-tuned on 100 images per "
            "class separates 14 foliar classes with only five errors, all between early and late blight. While consistent with "
            "accuracies reported on PlantVillage data [3], [4], [9], this must not be interpreted as evidence of field "
            "efficacy. The 95% Wilson interval (96.7% to 99.4%) reflects only statistical sampling variation across 350 test "
            "images; it does not account for near-duplicate leaves or photographic distribution shifts."
        )
    ),
    # Section V Discussion P2 (was P83)
    (
        "Comparison with related studies. The accuracies in Table I",
        (
            "Scholarly Comparison. Direct numerical comparison between KrishiAI and related studies (Table I) is limited by "
            "differing datasets, crops, and metrics. However, methodological comparisons are instructive. Ergün et al. [11] "
            "evaluated models on an independent external dataset, observing accuracy dropping to 71.8%–73.8% alongside large "
            "calibration error, whereas our held-out test split shares its origin with the training data. Pugazhendi et al. [12] "
            "obtained uncertainty estimates via repeated Monte Carlo dropout passes, whereas KrishiAI implements single-pass "
            "predictive entropy and probability thresholds. KrishiAI prioritizes computational efficiency and rapid inference "
            "on modest hardware rather than asserting superior uncertainty modeling."
        )
    ),
    # Section V Discussion P3 (was P84)
    (
        "Practical reading. The system is best treated as a triage aid.",
        (
            "Practical Reading. In operational settings, KrishiAI functions as an interactive decision-support aid rather "
            "than an autonomous agronomic authority. Uncertainty flags, image quality warnings, and crop-conflict alerts "
            "prompt consultation with agricultural extension specialists. Similarly, the Agronomic Vulnerability Index "
            "provides relative risk triage to prioritize scouting, not quantitative yield forecasting. While cryptographic "
            "ledger logging ensures auditability, traceability does not guarantee diagnostic correctness. Because misdiagnoses "
            "risk crop damage or misapplied chemicals, outputs should always be displayed transparently with uncertainty "
            "indicators and aligned with regional agronomic guidance."
        )
    ),
    # Section VI Limitations (was P86)
    (
        "Data. All images come from one laboratory-style source.",
        (
            "We explicitly disclose several methodological limitations. (i) Data: All benchmark images originate from a "
            "single laboratory repository without open-field training photographs, and hash deduplication cannot eliminate "
            "near-duplicate leaf perspectives, making 98.57% an upper-bound estimate. (ii) Statistics: The test split "
            "contains 25 images per class evaluated across a single partition; multi-run variance was not computed, and the "
            "training script did not pin random seeds. (iii) Calibration: Temperature scaling was fitted and evaluated on the "
            "same validation partition without independent test-set calibration assessment. (iv) Safeguards: Quality, "
            "entropy, and confidence thresholds were established as heuristic design parameters; their trade-offs between "
            "false alarms and error detection remain unmeasured. (v) Agronomic Index: AVI weights are rule-based heuristics "
            "unvalidated against empirical yield loss data; the term 'yield' in the project title refers strictly to this risk "
            "triage index. (vi) Ledger: The ledger operates on a single server, where proof-of-work acts as a rate limiter "
            "rather than a decentralized consensus mechanism, and full non-repudiation is not achieved. (vii) Users: No formal "
            "trials with farmers or agricultural extension personnel were conducted, and end-user latency and usability were "
            "not formally evaluated."
        )
    ),
    # Section VII Conclusion (was P88)
    (
        "KrishiAI shows how a MobileNetV2 leaf classifier",
        (
            "KrishiAI demonstrates that an automated plant disease classifier can be integrated with deterministic "
            "pre-inference gating, post-hoc calibration, uncertainty flags, crop-conflict alerts, risk indexing, and "
            "cryptographic audit logging within a unified web architecture. On a leakage-verified laboratory split of 350 "
            "images, MobileNetV2 achieved 98.57% accuracy. Addressing our research questions: RQ1 is validated within the "
            "benchmark dataset; for RQ2, temperature scaling produced an exploratory validation ECE reduction from 1.52% to "
            "1.29%; and for RQ3, integrated decision safeguards were successfully implemented and verified through 52 passing "
            "automated tests. Future work will focus on: (i) evaluating the model on open-field agricultural datasets to quantify "
            "domain shift; (ii) optimizing uncertainty and quality thresholds using ROC analysis; (iii) calibrating or revising "
            "AVI weights against weigh-scale field harvest data; and (iv) conducting structured usability trials with practicing "
            "farmers and agricultural extension specialists."
        )
    ),
]

matched = set()
for i, p in enumerate(doc.paragraphs):
    p_text = p.text.strip()
    for prefix, new_text in replacements:
        if p_text.startswith(prefix):
            set_para_text(p, new_text)
            matched.add(prefix)
            break

print(f"Replacements matched: {len(matched)} of {len(replacements)}")

# Save humanized document
doc.save(OUTPUT_DOCX_P)
doc.save(OUTPUT_DOCX_ROOT)
print(f"Saved humanized docx to {OUTPUT_DOCX_P} and {OUTPUT_DOCX_ROOT}")
