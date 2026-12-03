# -*- coding: utf-8 -*-
"""
correct_chapter_4_strict.py
Executes the structural correction of Chapter 4 (Proposed Methodology)
for the KrishiAI Final Project Report (PRJ-530) to strictly comply with
the Part B Table of Contents heading hierarchy.

Source: FINALREPORT/PART-C_KRISHIAI_CH3_CORRECTED.docx
Output: FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx
"""

import os
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SOURCE_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH3_CORRECTED.docx"
TARGET_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx"

def create_paragraph(doc, text="", style='Normal', align=WD_ALIGN_PARAGRAPH.JUSTIFY,
                     bold=False, size_pt=12.0, font_name="Times New Roman",
                     space_before_pt=None, space_after_pt=10.0, line_spacing=1.5,
                     keep_with_next=False, page_break_before=False):
    """Creates and returns an oxml paragraph element with precise formatting."""
    p = doc.add_paragraph(style=style)
    p.alignment = align
    p.paragraph_format.keep_with_next = keep_with_next
    p.paragraph_format.page_break_before = page_break_before
    if space_before_pt is not None:
        p.paragraph_format.space_before = Pt(space_before_pt)
    else:
        p.paragraph_format.space_before = None
    if space_after_pt is not None:
        p.paragraph_format.space_after = Pt(space_after_pt)
    else:
        p.paragraph_format.space_after = None
    p.paragraph_format.line_spacing = line_spacing

    if text:
        run = p.add_run(text)
        run.bold = bold
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        # Ensure Times New Roman font hint in XML
        rPr = run._r.get_or_add_rPr()
        rFonts = OxmlElement('w:rFonts')
        rFonts.set(qn('w:ascii'), font_name)
        rFonts.set(qn('w:hAnsi'), font_name)
        rFonts.set(qn('w:cs'), font_name)
        rPr.append(rFonts)

    # Detach paragraph from document body so we can place it manually
    p_element = p._p
    p_element.getparent().remove(p_element)
    return p_element

def main():
    print(f"Loading source document: {SOURCE_DOC}")
    doc = docx.Document(SOURCE_DOC)
    body = doc._body._body

    # Locate Chapter 4 start and Chapter 5 start in body children
    ch4_start_idx = None
    ch5_start_idx = None

    for idx, child in enumerate(body):
        tag = child.tag.split('}')[-1]
        if tag == 'p':
            p = docx.text.paragraph.Paragraph(child, doc)
            if p.text.strip() == 'CHAPTER 4' and ch4_start_idx is None:
                ch4_start_idx = idx
            elif p.text.strip() == 'CHAPTER 5' and ch5_start_idx is None:
                ch5_start_idx = idx

    print(f"ch4_start_idx: {ch4_start_idx}, ch5_start_idx: {ch5_start_idx}")
    assert ch4_start_idx is not None, "CHAPTER 4 not found"
    assert ch5_start_idx is not None, "CHAPTER 5 not found"

    # Identify existing tables and figure drawings in Chapter 4
    ch4_elements = list(body)[ch4_start_idx:ch5_start_idx]
    tbl_4_1 = None
    tbl_4_2 = None
    fig_4_1_p = None
    fig_4_2_p = None

    for elem in ch4_elements:
        tag = elem.tag.split('}')[-1]
        if tag == 'tbl':
            tbl = docx.table.Table(elem, doc)
            cell_00 = tbl.cell(0, 0).text.strip()
            if 'Component Layer' in cell_00:
                tbl_4_1 = elem
                print("Found Table 4.1 element (Component Layer)")
            elif 'Function Name' in cell_00:
                tbl_4_2 = elem
                print("Found Table 4.2 element (Function Name)")
        elif tag == 'p':
            p = docx.text.paragraph.Paragraph(elem, doc)
            if any('w:drawing' in r._r.xml for r in p.runs):
                if fig_4_1_p is None:
                    fig_4_1_p = elem
                    print("Found Figure 4.1 drawing paragraph")
                else:
                    fig_4_2_p = elem
                    print("Found Figure 4.2 drawing paragraph")

    assert tbl_4_1 is not None, "Table 4.1 element not found"
    assert tbl_4_2 is not None, "Table 4.2 element not found"
    assert fig_4_1_p is not None, "Figure 4.1 drawing paragraph not found"
    assert fig_4_2_p is not None, "Figure 4.2 drawing paragraph not found"

    ch5_p_elem = body[ch5_start_idx]

    # Build new Chapter 4 elements list with EXACT Part B headings
    new_elements = []

    # CHAPTER 4 Heading
    p_ch4 = create_paragraph(doc, text="CHAPTER 4", align=WD_ALIGN_PARAGRAPH.CENTER,
                             bold=True, size_pt=18.0, space_before_pt=13.5, space_after_pt=6.3,
                             keep_with_next=True, page_break_before=True)
    new_elements.append(p_ch4)

    # PROPOSED METHODOLOGY Heading
    p_title = create_paragraph(doc, text="PROPOSED METHODOLOGY", align=WD_ALIGN_PARAGRAPH.CENTER,
                               bold=True, size_pt=18.0, space_before_pt=13.5, space_after_pt=6.3,
                               keep_with_next=True)
    new_elements.append(p_title)

    # 4.1 METHODOLOGY OUTLINE
    p_4_1 = create_paragraph(doc, text="4.1 METHODOLOGY OUTLINE", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=16.0, space_before_pt=12.0, space_after_pt=5.6,
                             keep_with_next=True)
    new_elements.append(p_4_1)

    p_4_1_b1 = create_paragraph(
        doc,
        text="The proposed methodology for KrishiAI establishes an end-to-end, trustworthy, and edge-deployable precision agriculture framework for real-time foliar disease detection and verified agronomic risk mitigation. In contrast to conventional agricultural computer vision pipelines that operate as brittle black boxes under laboratory assumptions, KrishiAI bridges the critical operational divide between controlled benchmark datasets and unstructured smallholder farming environments. The methodology is structured across five interconnected engineering and algorithmic pillars: (1) low-latency client acquisition utilizing in-browser WebRTC MediaStream capture and lightweight REST communication; (2) a multi-stage pre-inference quality validation gateway that screens candidate foliar images for minimum spatial resolution, discrete Laplacian focus sharpness, and botanical foliar pigmentation prior to neural processing; (3) an edge-optimized MobileNetV2 deep convolutional neural network backbone evaluating 14 foliar pathology classes simultaneously without logit slicing, calibrated via post-hoc temperature scaling; (4) a dual-metric uncertainty and agronomic conflict gating engine that cross-references user declarations against vision outputs to prevent erroneous chemical interventions; and (5) a cryptographic verification and epidemiological risk assessment pipeline that quantifies crop vulnerability and notarizes all diagnostic events in a tamper-evident local blockchain ledger.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_1_b1)

    p_4_1_b2 = create_paragraph(
        doc,
        text="By harmonizing edge-efficient computer vision with statistical calibration and agronomic domain constraints, the proposed approach directly resolves the twin operational challenges of confidence inversion and domain collapse identified in Chapter 3. Field scouts and smallholder farmers obtain immediate, actionable diagnostics on commodity mobile hardware while agronomists retain immutable auditability through cryptographically linked transaction blocks and authenticated override workflows.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_1_b2)

    # 4.2 TOOLS, TECHNOLOGIES, PLATFORMS USED
    p_4_2 = create_paragraph(doc, text="4.2 TOOLS, TECHNOLOGIES, PLATFORMS USED", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=16.0, space_before_pt=12.0, space_after_pt=5.6,
                             keep_with_next=True)
    new_elements.append(p_4_2)

    p_4_2_b1 = create_paragraph(
        doc,
        text="To ensure broad accessibility across resource-constrained rural agricultural contexts without requiring specialized handheld spectrometers or expensive proprietary hardware, KrishiAI is implemented entirely using standard commodity technologies and open-source software libraries. The system architecture is divided into clear functional tiers: the client presentation tier, the application routing service, the computer vision inference engine, the calibration and uncertainty module, and the cryptographic provenance ledger. The client interface is constructed using standard HTML5, CSS3, and modern ECMAScript, leveraging the WebRTC MediaStream API for hardware-accelerated direct camera access in mobile browsers and Chart.js for interactive probability distributions. The server backend is implemented in Python using Flask REST architecture, providing high-throughput request handling and payload validation. The computer vision core utilizes PyTorch, Torchvision, and OpenCV (cv2) for deterministic spatial and color filtering. Post-hoc calibration and uncertainty metrics are evaluated via Scikit-learn and NumPy, while cryptographic security is implemented using Python hashlib. Table 4.1 enumerates the complete software, hardware, and runtime stack deployed across KrishiAI.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_2_b1)

    # Caption Table 4.1 and Table 4.1
    p_cap_t41 = create_paragraph(
        doc, text="Table 4.1. Software and Hardware Stack Used in KrishiAI",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=11.0,
        space_before_pt=9.0, space_after_pt=4.0, keep_with_next=True
    )
    new_elements.append(p_cap_t41)
    new_elements.append(tbl_4_1)

    # 4.3 PROPOSED ARCHITECTURE
    p_4_3 = create_paragraph(doc, text="4.3 PROPOSED ARCHITECTURE", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=16.0, space_before_pt=12.0, space_after_pt=5.6,
                             keep_with_next=True)
    new_elements.append(p_4_3)

    p_4_3_b1 = create_paragraph(
        doc,
        text="Figure 4.1 illustrates the comprehensive full-stack system architecture of KrishiAI. The workflow initiates at the Client Presentation Layer, where a smallholder farmer, extension worker, or field scout accesses the web platform using a smartphone, tablet, or desktop browser. The user may either stream real-time foliar frames via the integrated WebRTC camera viewfinder or upload pre-captured JPEG or PNG photographs from local storage. Along with the image payload, the client captures five essential agronomic context parameters via an intuitive interface: the selected crop category (Corn, Grape, Pepper, Potato, Tomato), current phenological growth stage (Seedling, Vegetative, Flowering, Fruiting, Mature), ambient temperature (\u00b0C), relative humidity (%), 24\u201348 hour precipitation forecast, and currently implemented farm mitigation actions (such as drip irrigation, organic biofungicides, or copper sprays).",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_3_b1)

    p_4_3_b2 = create_paragraph(
        doc,
        text="Upon form submission, the client issues a multipart HTTP POST request to the `/predict` API route. The incoming payload is immediately received by the Application Gateway and directed to the Pre-Inference Quality Validation Gateway. This defensive subsystem executes three sequential verification filters before any neural network forward pass is scheduled: resolution verification (enforcing minimum 64\u00d764 pixel dimensions), discrete Laplacian focus sharpness verification, and HSV botanical foliar pigmentation verification. Non-plant imagery, severely degraded inputs, or completely blurred frames are rejected at this boundary, returning structured JSON alerts and prescriptive recapture guidance directly to the user interface.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_3_b2)

    p_4_3_b3 = create_paragraph(
        doc,
        text="Payloads successfully passing the gateway are standardized and routed to the Deep Inference Core. Here, an edge-optimized MobileNetV2 architecture computes raw logit vectors across all 14 target foliar disease and healthy classes. Rather than slicing logits conditionally based on user inputs, the model computes unconstrained probabilities across the complete multi-crop manifold. These raw logits are subsequently transformed by the Temperature Scaling Calibration Engine (T* = 0.9075) to align predicted softmax probabilities with empirical ground-truth likelihoods. Calibrated outputs pass simultaneously to the Dual-Metric Uncertainty Gating Engine and the Crop Conflict Auditing Engine. If high uncertainty or a crop category discrepancy is identified, safety protocols are engaged. Otherwise, the Agronomic Vulnerability Index (AVI) is computed, and the final diagnostic record is cryptographically sealed into the local blockchain ledger and made accessible for authenticated extension specialist review.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_3_b3)

    # Figure 4.1 Drawing and Caption
    new_elements.append(fig_4_1_p)
    p_cap_f41 = create_paragraph(
        doc, text="Figure 4.1. Proposed Full-Stack System Architecture of KrishiAI",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=11.0,
        space_before_pt=3.0, space_after_pt=10.0, keep_with_next=True
    )
    new_elements.append(p_cap_f41)

    # 4.4 DATA COLLECTION & PREPROCESSING
    p_4_4 = create_paragraph(doc, text="4.4 DATA COLLECTION & PREPROCESSING", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=16.0, space_before_pt=12.0, space_after_pt=5.6,
                             keep_with_next=True)
    new_elements.append(p_4_4)

    p_4_4_b1 = create_paragraph(
        doc,
        text="The efficacy, generalization capability, and operational trustworthiness of agricultural computer vision models depend fundamentally on systematic data curation, rigorous pre-inference validation, and consistent image transformation. In field deployment, foliar images exhibit substantial variance in natural illumination, sensor quality, subject distance, and ambient foliage density. The KrishiAI data processing pipeline enforces an end-to-end conditioning sequence spanning multi-channel image acquisition, spatial and chromatic quality filtering, tensor normalization, and statistical calibration.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_4_b1)

    # 4.4.1 Data source and composition (EXACT PART B HEADING)
    p_4_4_1 = create_paragraph(doc, text="4.4.1 Data source and composition", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_4_1)

    p_4_4_1_b1 = create_paragraph(
        doc,
        text="KrishiAI supports two primary data ingestion modalities: live hardware-accelerated video streaming and static image uploading. Live capture is implemented directly within modern client web browsers using the WebRTC MediaStream API (navigator.mediaDevices.getUserMedia), which interfaces natively with device camera sensors across Android, iOS, and desktop operating systems. The client video stream allows field scouts to position leaves dynamically within an on-screen target reticle before triggering frame acquisition. For areas with intermittent connectivity or pre-existing photo archives, the system provides standard multipart file upload handling for compressed JPEG and PNG formats. In addition to client-collected field frames, the primary baseline training corpus is composed from the globally recognized PlantVillage repository (Hughes & Salath\u00e9, 2015), comprising 14 target pathology and healthy classes across five key agricultural crops (Corn, Grape, Pepper Bell, Potato, and Tomato). For out-of-domain evaluation, the system incorporates the independent PlantDoc benchmark (Singh et al., 2020) and a curated collection of 22 ambient rural smartphone tomato photographs, providing natural background complexity and variable lighting distributions.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_4_1_b1)

    # 4.4.2 Feature selection and structuring (EXACT PART B HEADING)
    p_4_4_2 = create_paragraph(doc, text="4.4.2 Feature selection and structuring", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_4_2)

    p_4_4_2_b1 = create_paragraph(
        doc,
        text="To protect deep neural network tensors from corrupted, blurred, or non-agricultural imagery, KrishiAI structures input data through deterministic pre-inference feature gates implemented in OpenCV prior to feature tensor construction: (1) Spatial Resolution Verification, which evaluates candidate image dimensions (W, H) and immediately rejects inputs with W < 64 or H < 64 pixels to prevent severe pixel interpolation artifacts and false-positive feature activations; (2) Focus Sharpness Verification, which convolves the grayscale image with the discrete 2D Laplacian operator kernel and evaluates the normalized variance of the response, rejecting inputs with \u03c3\u00b2_Laplacian < 0.00015 to filter out unrecoverable motion or lens blur; and (3) Botanical Foliar Pigmentation Verification, which converts the image to the Hue-Saturation-Value (HSV) color space and calculates the percentage of pixels falling within botanical foliar hue ranges (H \u2208 [25\u00b0, 85\u00b0] with S \u2265 0.15). Inputs failing to achieve a minimum foliar coverage ratio of 15.0% are rejected before reaching neural network tensors, preventing spurious out-of-domain predictions on soil, footwear, or farm machinery. In parallel, agronomic context features (crop species, phenological growth stage, ambient temperature, relative humidity, rainfall forecast, and implemented mitigation credits) are structured into a validated metadata schema for downstream vulnerability modeling.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_4_2_b1)

    # 4.4.3 Preprocessing workflow (EXACT PART B HEADING)
    p_4_4_3 = create_paragraph(doc, text="4.4.3 Preprocessing workflow", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_4_3)

    p_4_4_3_b1 = create_paragraph(
        doc,
        text="Images successfully passing the pre-inference gateway enter the standardized tensor preprocessing workflow. The image is resized to a uniform spatial dimension of 224 \u00d7 224 \u00d7 3 pixels using bilinear interpolation, preserving aspect ratio through central cropping where appropriate. Pixel values are converted from 8-bit unsigned integers [0, 255] to 32-bit floating-point tensors normalized to the continuous range [0.0, 1.0]. Channel-wise standardization is subsequently applied matching standard ImageNet distribution statistics: mean \u03bc = [0.485, 0.456, 0.406] and standard deviation \u03c3 = [0.229, 0.224, 0.225]. During model training, data augmentation is injected to simulate field environmental fluctuations, including random horizontal flips (p = 0.5), random vertical flips (p = 0.2), random affine transformations (rotation \u00b1 20\u00b0, translation \u00b1 5%, scale 0.9\u20131.1), and photometric jitter (brightness \u00b1 0.15, contrast \u00b1 0.15, saturation \u00b1 0.15).",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_4_3_b1)

    # 4.4.4 Sequence construction for temporal learning (EXACT PART B HEADING)
    p_4_4_4 = create_paragraph(doc, text="4.4.4 Sequence construction for temporal learning", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_4_4)

    p_4_4_4_b1 = create_paragraph(
        doc,
        text="In precision foliar disease management, isolated static snapshots fail to capture pathogen incubation kinetics and symptom escalation. KrishiAI addresses this limitation through temporal sequence structuring across successive diagnostic scans. When a field scout or farmer conducts recurring foliar assessments over time, the system sequences consecutive diagnostic records into a temporal observation chain. Each time step encodes: (1) calibrated class probabilities p\u0302_i, (2) informational Shannon entropy H_norm, (3) phenological growth stage transitions, and (4) cumulative meteorological stress indices (ambient temperature, persistent relative humidity, and rainfall duration). This structured temporal sequence feeds the Agronomic Vulnerability Index (AVI) computation engine, tracking whether foliar lesions are stabilizing under applied treatments or expanding toward catastrophic canopy defoliation. By framing diagnostic evaluations as temporal sequences, KrishiAI transitions precision agriculture from reactive classification to proactive epidemiological trajectory forecasting.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_4_4_b1)

    # 4.4.5 Data splitting and validation strategy (EXACT PART B HEADING)
    p_4_4_5 = create_paragraph(doc, text="4.4.5 Data splitting and validation strategy", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_4_5)

    p_4_4_5_b1 = create_paragraph(
        doc,
        text="To guarantee rigorous and unbiased empirical evaluation, the primary dataset partitions follow an explicit stratified split: 70% for model training (1,400 images), 15% for validation and calibration parameter optimization (350 images), and 15% held out for final independent testing (350 images) across all 14 pathology classes. To eliminate data leakage\u2014a pervasive flaw in agricultural vision literature caused by near-identical burst frames or duplicate laboratory leaves\u2014all image repositories were processed using perceptual hashing (pHash) and cryptographic SHA-256 fingerprinting prior to partitioning. Near-duplicate images were consolidated or isolated to single splits, ensuring zero overlap between training and evaluation subsets. In contrast to synthetic k-fold cross-validation that repeatedly re-samples laboratory images, KrishiAI validates model stability through fixed held-out validation and external cross-domain benchmarking against the 90-image PlantDoc field test set and local smartphone captures, ensuring verified generalization under realistic operational conditions.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_4_5_b1)

    # 4.5 DATA SET DESCRIPTION
    p_4_5 = create_paragraph(doc, text="4.5 DATA SET DESCRIPTION", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=16.0, space_before_pt=12.0, space_after_pt=5.6,
                             keep_with_next=True)
    new_elements.append(p_4_5)

    p_4_5_b1 = create_paragraph(
        doc,
        text="The empirical foundation of KrishiAI rests on a dual-dataset benchmark strategy combining controlled laboratory reference collections with unconstrained, in-situ field diagnostic imagery. This structured approach allows the vision backbone to learn fine-grained pathological feature representations while systematically auditing its generalization boundaries and failure modes under real-world agricultural conditions.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_5_b1)

    # 4.5.1 Data Acquisition and Understanding (EXACT PART B HEADING)
    p_4_5_1 = create_paragraph(doc, text="4.5.1 Data Acquisition and Understanding", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_5_1)

    p_4_5_1_b1 = create_paragraph(
        doc,
        text="The primary training and foundational benchmark corpus is derived from the globally recognized PlantVillage repository (Hughes & Salath\u00e9, 2015). Captured under standardized laboratory imaging conditions, PlantVillage features leaves excised from host plants, flattened against uniform black or gray sheet backgrounds, and illuminated by constant diffused artificial lighting. KrishiAI extracts 14 specific target pathology and healthy classes spanning five economically critical agricultural crops: Corn/Maize, Grape, Pepper Bell, Potato, and Tomato. Understanding the characteristics of this benchmark reveals that while it provides clean, high-contrast visual representations of foliar lesions (allowing deep convolutional layers to learn discriminative pathogen morphology without background clutter interference), it completely lacks natural field artifacts such as soil variations, companion weeds, overlapping foliage, and extreme solar glare. To understand real-world model behavior, the project acquired and evaluated two external out-of-domain benchmarks: the PlantDoc dataset (Singh et al., 2020) and a dedicated field test collection of 22 rural smartphone photographs taken in active tomato fields, establishing a realistic baseline for agricultural domain shift.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_5_1_b1)

    # 4.5.2 Feature Engineering and Sequence Construction (EXACT PART B HEADING)
    p_4_5_2 = create_paragraph(doc, text="4.5.2 Feature Engineering and Sequence Construction", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_5_2)

    p_4_5_2_b1 = create_paragraph(
        doc,
        text="Feature engineering in KrishiAI operates through a hybrid approach combining deep convolutional feature extraction with post-hoc statistical calibration and agronomic sequence construction. The core feature extractor is MobileNetV2, which utilizes inverted residual blocks with depthwise separable convolutions (3\u00d73 spatial depthwise convolutions followed by 1\u00d71 pointwise projections) and linear bottlenecks to maximize representational capacity while maintaining ultra-low parameter counts (3.5 million parameters) and compute requirements (approx. 300 MFLOPs). MobileNetV2 transforms conditioned foliar tensors into an unconstrained 14-dimensional raw logit vector z = [z1, z2, ..., z14]. To prevent the overconfidence commonly observed under field domain shifts, post-hoc Platt temperature scaling is applied using the empirical parameter T* = 0.9075, reducing Negative Log-Likelihood (NLL) from 0.040062 to 0.037789, Brier score from 0.020168 to 0.019578, and Expected Calibration Error (ECE) from 0.9821% to 0.9407% on held-out validation distributions. Calibrated probabilities are then mapped into two uncertainty features: Maximum Softmax Probability (c_AI = max_i p\u0302_i) and Normalized Predictive Shannon Entropy (H_norm = -1/ln(14) \u2211 p\u0302_i ln(p\u0302_i)). These features are assembled into sequential tuples alongside phenological and meteorological data, driving the dynamic risk assessment engine.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_5_2_b1)

    # 4.5.3 Synthetic Data Generation Usi (EXACT PART B HEADING)
    p_4_5_3 = create_paragraph(doc, text="4.5.3 Synthetic Data Generation Usi", align=WD_ALIGN_PARAGRAPH.LEFT,
                               bold=True, size_pt=14.0, space_before_pt=10.0, space_after_pt=4.0,
                               keep_with_next=True)
    new_elements.append(p_4_5_3)

    p_4_5_3_b1 = create_paragraph(
        doc,
        text="In precision agricultural deep learning, synthetic data generation and augmentation pipelines (Synthetic Data Generation Using Data Augmentation) are deployed to expand limited training distributions and enhance model invariance against ambient environmental fluctuations. Rather than relying on generative adversarial models that risk introducing unrealistic synthetic lesion artifacts, KrishiAI implements a mathematically grounded photometric and geometric augmentation pipeline applied on-the-fly during training. Geometric transformations include random horizontal flips (p = 0.5), random vertical flips (p = 0.2), and affine transformations (random rotation \u00b1 20\u00b0, translation \u00b1 5%, and scaling factor 0.9\u20131.1), effectively simulating arbitrary leaf presentation angles relative to mobile camera lenses. Photometric transformations inject subtle color jitter (brightness factor \u00b1 0.15, contrast \u00b1 0.15, saturation \u00b1 0.15) to emulate changing solar elevations, cloud cover, and camera sensor variations across different smartphone models. This synthetic data generation strategy significantly bolsters the feature extractor's resilience against domain shift while preserving authentic botanical lesion morphology across all 14 target pathology classes.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_5_3_b1)

    # 4.6 WORKFLOW DIAGRAM
    p_4_6 = create_paragraph(doc, text="4.6 WORKFLOW DIAGRAM", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=16.0, space_before_pt=12.0, space_after_pt=5.6,
                             keep_with_next=True)
    new_elements.append(p_4_6)

    p_4_6_b1 = create_paragraph(
        doc,
        text="The complete end-to-end diagnostic, verification, and auditing workflow of KrishiAI is systematically diagrammed in Figure 4.2. The pipeline guarantees that no raw, unverified, or misclassified image can trigger hazardous chemical recommendations without passing multiple independent computational safety checks: (1) Request Ingestion and Parsing, where the user selects their intended crop category, provides field metadata, and submits the foliar image via WebRTC stream or file upload; (2) Defensive Quality Gating, where the Pre-Inference Gateway verifies resolution (W, H \u2265 64), focus sharpness (\u03c3\u00b2_Laplacian \u2265 0.00015), and botanical pigmentation (\u03c1_foliage \u2265 15%), immediately terminating failing inputs with an informative recapturing advisory; (3) Calibrated Deep Inference, where MobileNetV2 evaluates all 14 classes, yielding unconstrained logits scaled by T* = 0.9075 into calibrated probabilities p\u0302_i; (4) Uncertainty Evaluation, where the system verifies that c_AI \u2265 0.45 and H_norm \u2264 0.72, issuing an Uncertainty Warning if violated; (5) Crop Conflict Auditing, where the predicted class botanical family is matched against the user's dropdown crop selection (in the event of a discrepancy, the Crop Conflict Protocol is activated, an alert is generated, and a mandatory Chemical Hold is placed on all pesticide advisories); (6) Agronomic Vulnerability Index (AVI) Assessment, where the system synthesizes pathogen base virulence, crop growth stage multiplier, environmental risk factors, and farm mitigation credits into a normalized AVI score (0\u2013100); and (7) Cryptographic Blockchain Logging, where the diagnostic event, SHA-256 image digest, calibrated probabilities, and AVI rating are serialized into a JSON block and appended to the local blockchain ledger via Proof-of-Work (PoW) nonce mining with difficulty level 2, enabling certified agronomists to audit, confirm, or override diagnoses with digital signatures.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_6_b1)

    # Figure 4.2 Drawing and Caption
    new_elements.append(fig_4_2_p)
    p_cap_f42 = create_paragraph(
        doc, text="Figure 4.2. End-to-End Foliar Pathology Diagnostic and Verification Workflow",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=11.0,
        space_before_pt=3.0, space_after_pt=10.0, keep_with_next=True
    )
    new_elements.append(p_cap_f42)

    # Caption Table 4.2 and Table 4.2
    p_cap_t42 = create_paragraph(
        doc, text="Table 4.2. Security and Integrity Verification Pipeline Functions",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=11.0,
        space_before_pt=9.0, space_after_pt=4.0, keep_with_next=True
    )
    new_elements.append(p_cap_t42)
    new_elements.append(tbl_4_2)

    # 4.7 SUMMARY
    p_4_7 = create_paragraph(doc, text="4.7 SUMMARY", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=16.0, space_before_pt=12.0, space_after_pt=5.6,
                             keep_with_next=True)
    new_elements.append(p_4_7)

    p_4_7_b1 = create_paragraph(
        doc,
        text="Chapter 4 presented the comprehensive methodology, technical stack, system architecture, data processing pipeline, and operational workflows underpinning KrishiAI. By uniting in-browser WebRTC image capture with deterministic spatial pre-inference filtering, edge-optimized MobileNetV2 inference, post-hoc Platt temperature calibration, dual uncertainty gating, crop-conflict auditing, and tamper-evident blockchain verification, the proposed system provides a robust and academically rigorous solution to foliar pathology monitoring in smallholder agriculture. The integration of empirical domain constraints with statistical calibration eliminates common field failure modes such as confidence inversion and catastrophic misclassification. With the methodological framework established, Chapter 5 details the specific engineering objectives and verifiable technical milestones formulated to validate this architecture.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=12.0, space_after_pt=10.0, line_spacing=1.5
    )
    new_elements.append(p_4_7_b1)

    # Empty paragraph spacer before Chapter 5
    p_spacer = create_paragraph(doc, text="", align=WD_ALIGN_PARAGRAPH.LEFT,
                                bold=False, size_pt=12.0, space_after_pt=0.0, line_spacing=1.0)
    new_elements.append(p_spacer)

    # Insert new_elements before Chapter 5
    print(f"Inserting {len(new_elements)} elements before CHAPTER 5...")
    for elem in new_elements:
        ch5_p_elem.addprevious(elem)

    # Remove old Chapter 4 elements
    print("Removing old Chapter 4 elements...")
    for old_elem in ch4_elements:
        if old_elem.getparent() is not None and old_elem not in [tbl_4_1, tbl_4_2, fig_4_1_p, fig_4_2_p]:
            body.remove(old_elem)

    # Ensure CHAPTER 5 has page_break_before = True
    ch5_p = docx.text.paragraph.Paragraph(ch5_p_elem, doc)
    ch5_p.paragraph_format.page_break_before = True

    # Save target document
    print(f"Saving target document to: {TARGET_DOC}")
    doc.save(TARGET_DOC)
    print("Document saved successfully!")

if __name__ == "__main__":
    main()
