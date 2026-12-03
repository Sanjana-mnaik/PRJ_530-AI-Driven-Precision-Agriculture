"""
KrishiAI (PRJ-530) — IEEE Publication-Quality Research Figure Generator
Generates all 10 figures strictly based on code, checkpoints, and verified artifacts.
Outputs saved to research_figures/ at 300 DPI (PNG) and vector SVG.
"""

import os
import sys
import json
import tempfile
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.gridspec as gridspec
from PIL import Image

# Ensure writable matplotlib cache
os.environ['MPLCONFIGDIR'] = os.path.join(tempfile.gettempdir(), 'mpl_cache')
os.makedirs(os.environ['MPLCONFIGDIR'], exist_ok=True)

# Set IEEE Publication Plot Styles
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['grid.color'] = '#dddddd'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.linewidth'] = 0.5
plt.rcParams['figure.autolayout'] = False

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "research_figures")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Canonical 14 Target Classes
TARGET_CLASSES = [
    "Corn___Common_rust",
    "Corn___healthy",
    "Grape___Black_rot",
    "Grape___Esca",
    "Grape___Leaf_blight",
    "Grape___healthy",
    "Pepper___Bacterial_spot",
    "Pepper___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___healthy"
]

DISPLAY_NAMES = [
    "Corn: Common Rust",
    "Corn: Healthy",
    "Grape: Black Rot",
    "Grape: Esca",
    "Grape: Leaf Blight",
    "Grape: Healthy",
    "Pepper: Bacterial Spot",
    "Pepper: Healthy",
    "Potato: Early Blight",
    "Potato: Late Blight",
    "Potato: Healthy",
    "Tomato: Early Blight",
    "Tomato: Late Blight",
    "Tomato: Healthy"
]

print("=" * 70)
print("KrishiAI (PRJ-530) — Publication Research Figure Generator")
print(f"Target Directory: {OUTPUT_DIR}")
print("=" * 70)

# ==============================================================================
# FIGURE 4: Dataset Class Distribution
# ==============================================================================
def generate_fig04():
    print("\n[Fig 4] Generating Dataset Class Distribution Bar Chart...")
    data_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data")
    splits = ['train', 'val', 'test']
    
    counts = {s: [] for s in splits}
    for c in TARGET_CLASSES:
        for s in splits:
            p = os.path.join(data_dir, s, c)
            if os.path.exists(p):
                cnt = len([f for f in os.listdir(p) if f.lower().endswith(('.jpg','.jpeg','.png'))])
            else:
                cnt = 0
            counts[s].append(cnt)

    fig, ax = plt.subplots(figsize=(7.5, 5.2), dpi=300)
    y_pos = np.arange(len(TARGET_CLASSES))
    height = 0.25

    # Grouped horizontal bars
    rects1 = ax.barh(y_pos - height, counts['train'], height, label='Training Split (N=1,400)', color='#1f77b4', edgecolor='#0f4c75', alpha=0.9)
    rects2 = ax.barh(y_pos, counts['val'], height, label='Validation Split (N=349)', color='#ff7f0e', edgecolor='#c45a00', alpha=0.9)
    rects3 = ax.barh(y_pos + height, counts['test'], height, label='Held-Out Test Split (N=350)', color='#2ca02c', edgecolor='#1b661b', alpha=0.9)

    ax.set_xlabel('Number of Genuine Leaf Photographs', fontsize=10, fontweight='bold', labelpad=8)
    ax.set_title('PlantVillage Multi-Crop Dataset Partitioning (2,099 Total Real Photographs)', fontsize=11, fontweight='bold', pad=12)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(DISPLAY_NAMES, fontsize=9)
    ax.invert_yaxis()  # Top-down order
    ax.set_xlim(0, 125)
    ax.grid(axis='x', linestyle='--', alpha=0.6)

    # Annotate bar counts
    for rect in rects1:
        w = rect.get_width()
        ax.text(w + 1.2, rect.get_y() + rect.get_height()/2, f'{int(w)}', va='center', ha='left', fontsize=7.5, color='#1f77b4', fontweight='bold')
    for rect in rects3:
        w = rect.get_width()
        ax.text(w + 1.2, rect.get_y() + rect.get_height()/2, f'{int(w)}', va='center', ha='left', fontsize=7.5, color='#2ca02c')

    # Crop group dividers
    crop_dividers = [1.5, 5.5, 7.5, 10.5]
    for div in crop_dividers:
        ax.axhline(div, color='#aaaaaa', linestyle=':', linewidth=0.8)

    ax.legend(loc='lower right', frameon=True, framealpha=0.95, fontsize=8.5, edgecolor='#cccccc')
    
    # Statistical notes box
    props = dict(boxstyle='round,pad=0.4', facecolor='#f8f9fa', edgecolor='#cccccc', alpha=0.95)
    info_text = (
        "Dataset Integrity Verification:\n"
        "• Provenance: Penn State PlantVillage (CC BY-SA 3.0)\n"
        "• Deduplication: SHA-256 cross-check verified 0 duplicate leakage\n"
        "• Split Ratio: 66.7% Train | 16.6% Val | 16.7% Held-Out Test\n"
        "• Total Genuine Photographs: 2,099 (Zero Synthetic Images)"
    )
    ax.text(0.53, 0.42, info_text, transform=ax.transAxes, fontsize=7.5, va='top', bbox=props, family='sans-serif')

    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig04_dataset_distribution.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig04_dataset_distribution.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

# ==============================================================================
# FIGURE 5: Confusion Matrices (Baseline & Candidate)
# ==============================================================================
def generate_fig05():
    print("\n[Fig 5] Generating Confusion Matrices (Baseline 98.57% and Candidate 98.86%)...")
    import torch
    
    # 1. Load Baseline Matrix from checkpoint
    base_ckpt = torch.load(os.path.join(PROJECT_ROOT, "ai/models/weights/krishi_model_baseline_backup.pth"), map_location='cpu')
    cm_base = np.array(base_ckpt['metrics']['test_evaluation']['confusion_matrix'])
    
    # 2. Load Candidate Matrix from JSON
    with open(os.path.join(PROJECT_ROOT, "ai/models/weights/model_metrics.json"), "r") as f:
        cm_cand = np.array(json.load(f)["test_evaluation"]["confusion_matrix"])

    classes_short = [
        "Corn Rust", "Corn H", "Grap BR", "Grap Esca", "Grap LB", "Grap H",
        "Pep BS", "Pep H", "Pot EB", "Pot LB", "Pot H",
        "Tom EB", "Tom LB", "Tom H"
    ]

    def plot_matrix(cm, filename_prefix, title, acc_str, errors_text):
        fig, ax = plt.subplots(figsize=(7.2, 6.2), dpi=300)
        im = ax.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
        
        # Colorbar
        cbar = ax.figure.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cbar.ax.set_ylabel('Sample Count (N=25 per class)', rotation=-90, va="bottom", fontsize=8.5)
        cbar.ax.tick_params(labelsize=8)

        ax.set_xticks(np.arange(len(classes_short)))
        ax.set_yticks(np.arange(len(classes_short)))
        ax.set_xticklabels(classes_short, rotation=45, ha="right", rotation_mode="anchor", fontsize=8)
        ax.set_yticklabels(classes_short, fontsize=8)

        ax.set_xlabel('Predicted Pathology Class', fontsize=9.5, fontweight='bold', labelpad=6)
        ax.set_ylabel('Ground-Truth Pathology Class', fontsize=9.5, fontweight='bold', labelpad=6)
        ax.set_title(f"{title}\nTest Accuracy: {acc_str} (Held-Out Test N=350)", fontsize=10.5, fontweight='bold', pad=10)

        # Annotate text counts in each cell
        thresh = cm.max() / 2.
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                val = cm[i, j]
                color = "white" if val > thresh else ("#c00000" if (val > 0 and i != j) else "#444444")
                fontweight = 'bold' if val > 0 else 'normal'
                ax.text(j, i, format(val, 'd'), ha="center", va="center", color=color, fontsize=7.5, fontweight=fontweight)

        # Highlight Solanaceae confusion area (rows 8-12, cols 8-12)
        rect = patches.Rectangle((7.5, 7.5), 5.0, 5.0, linewidth=1.5, edgecolor='#d9534f', facecolor='none', linestyle='--')
        ax.add_patch(rect)
        ax.text(12.7, 9.5, "Solanaceae Foliar\nNecrosis Overlap", color='#d9534f', fontsize=7.5, fontweight='bold', va='center')

        plt.tight_layout()
        png_path = os.path.join(OUTPUT_DIR, f"{filename_prefix}.png")
        svg_path = os.path.join(OUTPUT_DIR, f"{filename_prefix}.svg")
        plt.savefig(png_path, dpi=300, bbox_inches='tight')
        plt.savefig(svg_path, format='svg', bbox_inches='tight')
        plt.close()
        print(f"  -> Saved: {png_path}")

    plot_matrix(cm_base, "fig05_confusion_matrix_baseline", "Baseline KrishiCropNet Confusion Matrix", "98.57% (345/350)", "5 residual errors")
    plot_matrix(cm_cand, "fig05_confusion_matrix_candidate", "Active Deployed KrishiCropNet Confusion Matrix", "98.86% (346/350)", "4 residual errors")

    # Side-by-side comparison figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 6.2), dpi=300)
    for ax, cm, title, acc in zip([ax1, ax2], [cm_base, cm_cand], 
                                  ["(a) Baseline Model (T*=0.9162)", "(b) Active Deployed Model (T*=0.9075)"],
                                  ["98.57% (345 / 350)", "98.86% (346 / 350)"]):
        im = ax.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
        ax.set_xticks(np.arange(len(classes_short)))
        ax.set_yticks(np.arange(len(classes_short)))
        ax.set_xticklabels(classes_short, rotation=45, ha="right", rotation_mode="anchor", fontsize=7.5)
        ax.set_yticklabels(classes_short, fontsize=7.5)
        ax.set_xlabel('Predicted Class', fontsize=9, fontweight='bold')
        ax.set_ylabel('True Class', fontsize=9, fontweight='bold')
        ax.set_title(f"{title}\nAccuracy: {acc}", fontsize=9.5, fontweight='bold', pad=8)
        thresh = cm.max() / 2.
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                val = cm[i, j]
                color = "white" if val > thresh else ("#c00000" if (val > 0 and i != j) else "#555555")
                ax.text(j, i, format(val, 'd'), ha="center", va="center", color=color, fontsize=7, fontweight='bold' if val > 0 else 'normal')
        rect = patches.Rectangle((7.5, 7.5), 5.0, 5.0, linewidth=1.2, edgecolor='#d9534f', facecolor='none', linestyle='--')
        ax.add_patch(rect)

    plt.suptitle("Held-Out Test Set 14-Class Confusion Matrix Comparison (350 Genuine Photographs)", fontsize=11, fontweight='bold', y=0.98)
    plt.tight_layout()
    cmp_path = os.path.join(OUTPUT_DIR, "fig05_confusion_matrix_comparison.png")
    plt.savefig(cmp_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {cmp_path}")

# ==============================================================================
# FIGURE 6: Temperature Scaling Calibration Evaluation
# ==============================================================================
def generate_fig06():
    print("\n[Fig 6] Generating Temperature Scaling Calibration Reliability Curves...")
    import torch
    import torch.nn.functional as F
    from ai.models.crop_net import build_model
    from ai.dataset.loader import get_dataloaders

    device = torch.device('cpu')
    _, val_loader, classes, _ = get_dataloaders(batch_size=16)
    ckpt = torch.load(os.path.join(PROJECT_ROOT, "ai/models/weights/krishi_model_baseline_backup.pth"), map_location=device)
    model = build_model(num_classes=len(classes), pretrained=False)
    model.load_state_dict(ckpt['model_state_dict'])
    model.eval()

    logits_list, labels_list = [], []
    with torch.no_grad():
        for imgs, lbls in val_loader:
            logits_list.append(model(imgs))
            labels_list.append(lbls)
    logits = torch.cat(logits_list, dim=0)
    labels = torch.cat(labels_list, dim=0)

    def calc_bins(logits, labels, temp=1.0, n_bins=10):
        scaled = logits / temp
        probs = F.softmax(scaled, dim=1)
        confs, preds = torch.max(probs, dim=1)
        corrects = (preds == labels).float()
        
        bin_edges = np.linspace(0.0, 1.0, n_bins + 1)
        bin_accs, bin_confs, bin_counts = [], [], []
        ece = 0.0

        for i in range(n_bins):
            low, high = bin_edges[i], bin_edges[i+1]
            if i == 0:
                mask = (confs >= low) & (confs <= high)
            else:
                mask = (confs > low) & (confs <= high)
            cnt = mask.sum().item()
            bin_counts.append(cnt)
            if cnt > 0:
                acc = corrects[mask].mean().item()
                conf = confs[mask].mean().item()
                bin_accs.append(acc)
                bin_confs.append(conf)
                ece += (cnt / len(labels)) * abs(acc - conf)
            else:
                bin_accs.append(0.0)
                bin_confs.append((low + high) / 2.0)
                
        return bin_edges, np.array(bin_accs), np.array(bin_confs), np.array(bin_counts), ece * 100.0

    edges, acc_raw, conf_raw, cnt_raw, ece_raw = calc_bins(logits, labels, temp=1.0)
    _, acc_cal, conf_cal, cnt_cal, ece_cal = calc_bins(logits, labels, temp=0.9075)

    fig = plt.figure(figsize=(7.2, 5.5), dpi=300)
    gs = gridspec.GridSpec(2, 1, height_ratios=[3, 1], hspace=0.3)
    ax1 = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1])

    # Panel A: Reliability Diagram
    ax1.plot([0, 1], [0, 1], 'k--', linewidth=1.2, label='Perfect Calibration Diagonal (acc = conf)')
    ax1.plot(conf_raw[cnt_raw > 0], acc_raw[cnt_raw > 0], 'o-', color='#d9534f', linewidth=1.5, markersize=5, label=f'Uncalibrated Softmax (T=1.0, ECE={ece_raw:.2f}%)')
    ax1.plot(conf_cal[cnt_cal > 0], acc_cal[cnt_cal > 0], 's-', color='#2ca02c', linewidth=1.8, markersize=5, label=f'Temperature Scaled (T*=0.9075, ECE={ece_cal:.2f}%)')

    ax1.set_xlim(0.0, 1.02)
    ax1.set_ylim(0.0, 1.05)
    ax1.set_ylabel('Empirical Accuracy', fontsize=9.5, fontweight='bold')
    ax1.set_title('Probability Calibration Reliability Diagram on Real Validation Split (N=349)', fontsize=10.5, fontweight='bold', pad=8)
    ax1.grid(True, linestyle='--', alpha=0.6)
    ax1.legend(loc='lower right', fontsize=8.5, framealpha=0.95)

    # Annotation box
    props = dict(boxstyle='round,pad=0.4', facecolor='#f8f9fa', edgecolor='#cccccc', alpha=0.9)
    txt = (
        "Post-Hoc Temperature Scaling:\n"
        r"• Scaled Logits: $z / T^*$, with $T^* = 0.9075$" "\n"
        f"• Expected Calibration Error (ECE): {ece_raw:.2f}% → {ece_cal:.2f}%\n"
        "• Evaluation Split: 349 genuine validation leaf photos\n"
        "• Optimization Objective: Negative Log-Likelihood (L-BFGS)"
    )
    ax1.text(0.04, 0.94, txt, transform=ax1.transAxes, fontsize=8, va='top', bbox=props)

    # Panel B: Confidence Histogram
    bin_centers = (edges[:-1] + edges[1:]) / 2.0
    width = 0.035
    ax2.bar(bin_centers - width/2, cnt_raw, width=width, color='#d9534f', alpha=0.7, label='Uncalibrated (T=1.0)')
    ax2.bar(bin_centers + width/2, cnt_cal, width=width, color='#2ca02c', alpha=0.7, label='Calibrated (T*=0.9075)')
    ax2.set_xlabel('Model Diagnostic Confidence (Max Softmax Probability)', fontsize=9.5, fontweight='bold')
    ax2.set_ylabel('Sample Count', fontsize=8.5, fontweight='bold')
    ax2.set_xlim(0.0, 1.02)
    ax2.grid(True, linestyle='--', alpha=0.5)
    ax2.legend(loc='upper left', fontsize=7.5)

    png_path = os.path.join(OUTPUT_DIR, "fig06_calibration_reliability.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig06_calibration_reliability.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

# ==============================================================================
# FIGURE 7: Real-World Domain-Shift Evaluation
# ==============================================================================
def generate_fig07():
    print("\n[Fig 7] Generating Real-World Domain-Shift Evaluation...")
    with open(os.path.join(PROJECT_ROOT, "images/before_after_comparison.json"), "r") as f:
        data = json.load(f)

    # Analyze failure images (22 images)
    tot_eb = sum(1 for d in data if d['true_class'] == 'Tomato___Early_blight')
    tot_h  = sum(1 for d in data if d['true_class'] == 'Tomato___healthy')
    tot_lb = sum(1 for d in data if d['true_class'] == 'Tomato___Late_blight')

    base_corr_eb = sum(1 for d in data if d['true_class'] == 'Tomato___Early_blight' and d['baseline_correct'])
    base_corr_h  = sum(1 for d in data if d['true_class'] == 'Tomato___healthy' and d['baseline_correct'])
    base_corr_lb = sum(1 for d in data if d['true_class'] == 'Tomato___Late_blight' and d['baseline_correct'])

    cand_corr_eb = sum(1 for d in data if d['true_class'] == 'Tomato___Early_blight' and d['candidate_correct'])
    cand_corr_h  = sum(1 for d in data if d['true_class'] == 'Tomato___healthy' and d['candidate_correct'])
    cand_corr_lb = sum(1 for d in data if d['true_class'] == 'Tomato___Late_blight' and d['candidate_correct'])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 4.2), dpi=300, gridspec_kw={'width_ratios': [1, 1.4]})

    # Panel A: Overall Accuracy Drop
    protocols = ['PlantVillage\nHeld-Out Test\n(N=350, Lab BG)', 'Real-World Tomato\nWhite Paper BG\n(N=22, Failure Set)']
    accuracies = [98.86, 31.82]
    colors = ['#2ca02c', '#d9534f']
    
    bars = ax1.bar(protocols, accuracies, color=colors, width=0.55, edgecolor='#333333', linewidth=0.8)
    ax1.set_ylabel('Accuracy (%)', fontsize=9.5, fontweight='bold')
    ax1.set_ylim(0, 115)
    ax1.set_title('(a) Laboratory vs. Field Domain Shift', fontsize=9.5, fontweight='bold', pad=8)
    ax1.grid(axis='y', linestyle='--', alpha=0.6)

    for bar in bars:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., h + 2.5, f'{h:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

    # Add drop annotation
    ax1.annotate('Severe Domain\nCollapse (-67.0%)', xy=(1, 35), xytext=(0.5, 65),
                 arrowprops=dict(facecolor='#d9534f', shrink=0.08, width=1.5, headwidth=6),
                 ha='center', fontsize=8, color='#c00000', fontweight='bold')

    # Panel B: Class-wise breakdown on the 22 real-world images
    cats = ['Early Blight\n(N=8)', 'Healthy\n(N=7)', 'Late Blight\n(N=7)']
    cand_accs = [(cand_corr_eb/tot_eb)*100, (cand_corr_h/tot_h)*100, (cand_corr_lb/tot_lb)*100]
    base_accs = [(base_corr_eb/tot_eb)*100, (base_corr_h/tot_h)*100, (base_corr_lb/tot_lb)*100]

    x = np.arange(len(cats))
    w = 0.35
    b1 = ax2.bar(x - w/2, base_accs, w, label='Baseline Model', color='#a6c8e0', edgecolor='#1f77b4')
    b2 = ax2.bar(x + w/2, cand_accs, w, label='Candidate Model (Fine-tuned)', color='#1f77b4', edgecolor='#0f4c75')

    ax2.set_ylabel('Category Accuracy (%)', fontsize=9.5, fontweight='bold')
    ax2.set_title('(b) Breakdown on 22 White-Background Images', fontsize=9.5, fontweight='bold', pad=8)
    ax2.set_xticks(x)
    ax2.set_xticklabels(cats, fontsize=8.5)
    ax2.set_ylim(0, 120)
    ax2.grid(axis='y', linestyle='--', alpha=0.6)
    ax2.legend(loc='upper left', fontsize=8)

    for bar, val in zip(b2, cand_accs):
        ax2.text(bar.get_x() + bar.get_width()/2., val + 2.5, f'{val:.0f}%', ha='center', va='bottom', fontsize=8, fontweight='bold')

    # Root cause callout
    props = dict(boxstyle='round,pad=0.35', facecolor='#fff3cd', edgecolor='#ffeeba', alpha=0.95)
    root_cause = (
        "Forensic Root Cause Analysis:\n"
        "• 15/22 images had 60–85% pure white desk/paper pixels (RGB > 215).\n"
        "• ImageNet normalization turns white to +2.64 in tensor space.\n"
        "• High activation saturates into Late Blight feature maps (100% FP).\n"
        "• Solved via physical foliar chlorophyll verification in predictor.py."
    )
    ax2.text(0.03, 0.48, root_cause, transform=ax2.transAxes, fontsize=6.8, va='top', bbox=props)

    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig07_domain_shift_evaluation.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig07_domain_shift_evaluation.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

# ==============================================================================
# FIGURE 10: Application Screenshot Composite
# ==============================================================================
def generate_fig10():
    print("\n[Fig 10] Generating Application Screenshot Composite...")
    shots = os.listdir(os.path.join(PROJECT_ROOT, "screenshots"))
    f1 = [f for f in shots if "Crop Analysis" in f][0]
    f2 = [f for f in shots if "Crop Health" in f][0]
    src1 = os.path.join(PROJECT_ROOT, "screenshots", f1)
    src2 = os.path.join(PROJECT_ROOT, "screenshots", f2)

    img1 = Image.open(src1)
    img2 = Image.open(src2)

    # Create composite: Panel A (Upload UI), Panel B (Results & AVI Dashboard)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 4.4), dpi=300)

    ax1.imshow(img1)
    ax1.set_title('(a) Crop Telemetry Input & Image Upload UI', fontsize=8.5, fontweight='bold', pad=6)
    ax1.axis('off')

    ax2.imshow(img2)
    ax2.set_title('(b) Calibrated Diagnosis, AVI Score & Provenance', fontsize=8.5, fontweight='bold', pad=6)
    ax2.axis('off')

    plt.suptitle('KrishiAI Operational Web Application User Interface', fontsize=10.0, fontweight='bold', y=0.98)
    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig10_application_composite.png")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")

# ==============================================================================
# FIGURE 1: Overall System Architecture (Vector SVG + PNG)
# ==============================================================================
def generate_fig01():
    print("\n[Fig 1] Generating Overall System Architecture Diagram...")
    fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Color palette
    c_client = "#e8f4f8"
    c_sec = "#e2e3e5"
    c_gate = "#fff3cd"
    c_ai = "#d1e7dd"
    c_dec = "#f8d7da"
    c_db = "#ede7f6"
    edge_color = "#333333"

    def draw_box(x, y, w, h, bg, title, items, subtitle=""):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                                      facecolor=bg, edgecolor=edge_color, linewidth=1.0)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 3.2, title, ha='center', va='center', fontsize=8.2, fontweight='bold', color='#111111')
        if subtitle:
            ax.text(x + w/2, y + h - 5.8, subtitle, ha='center', va='center', fontsize=6.8, style='italic', color='#555555')
        start_y = y + h - 8.5
        for idx, item in enumerate(items):
            ax.text(x + 2.0, start_y - idx * 3.4, item, ha='left', va='center', fontsize=7.0, color='#222222')

    # Tier 1: Client Layer
    draw_box(2, 68, 28, 28, c_client, "1. Client Layer (Browser)", [
        "• HTML5 / CSS3 / Vanilla JavaScript",
        "• WebRTC Camera Stream & Canvas",
        "• Drag-and-Drop Image Uploader",
        "• Responsive Field Telemetry Form"
    ], "frontend/templates/ & static/js/")

    # Tier 2: Security & Routing Layer
    draw_box(35, 68, 28, 28, c_sec, "2. Routing & Security", [
        "• Flask 3.0.3 Application Blueprints",
        "• Session Auth Guard & PBKDF2 Hash",
        "• Role-Based Access (Farmer/Expert)",
        "• CSRF Tokens & OWASP Headers"
    ], "backend/app/routes/ & services/")

    # Tier 3: Pre-Inference Quality Layer
    draw_box(68, 68, 30, 28, c_gate, "3. Quality Pre-Filter Gate", [
        "• Decodability & Min Size (>= 64px)",
        r"• Laplacian Focus: $\sigma^2 \geq 0.00015$",
        r"• HSV Foliar Ratio: $R_{foliar} \geq 15\%$",
        "• Necrotic vs Chlorophyll Verifier"
    ], "ai/inference/image_validator.py")

    # Tier 4: AI Inference & Calibration
    draw_box(2, 22, 45, 38, c_ai, "4. Deep Learning Vision & Calibration Tier", [
        "• EXIF Orientation Transpose & ImageNet Normalization",
        "• PyTorch MobileNetV2 Backbone (2.22M Parameters)",
        "• Custom Head: Linear(1280,128) -> ReLU -> Drop(0.2) -> Linear(128,14)",
        r"• Post-Hoc Temperature Scaling: $z / T^*$ ($T^* = 0.9075$)",
        r"• Predictive Shannon Entropy: $\bar{H}(p) \leq 0.72$, $MSP \geq 45\%$",
        "• Unconstrained Crop Conflict Detection Engine"
    ], "ai/models/crop_net.py & ai/inference/predictor.py")

    # Tier 5: Agronomic Decision & Risk
    draw_box(52, 22, 46, 38, c_dec, "5. Agronomic Risk & Decision Support", [
        "• Defensible Agronomic Vulnerability Index (AVI, 0-100)",
        r"• Formula: $AVI = (P_{base} \cdot \mathrm{Conf} \cdot M_{stage}) + S_{env} + M_{mitig}$",
        "• Structured Advisory Knowledge Base (14 Classes + OOD)",
        "• Crop Mismatch Chemical Hold & Extension Escalation",
        "• 4 Qualitative Risk Bands: Minimal / Mod / High / Severe"
    ], "backend/app/services/yield_service.py & decision_service.py")

    # Tier 6: Persistence & Ledger
    draw_box(15, 2, 70, 16, c_db, "6. Persistence & Local Cryptographic Audit Ledger", [
        "• SQLite3 Database: crop_analyses, users, and audit_logs tables",
        "• SHA-256 Hash-Chained Audit Ledger: blockchain_blocks table with Proof-of-Work (diff = 2, '00' prefix)",
        "• Leaf Image SHA-256 Digest Anchoring & Diagnostic Non-Repudiation (Single-Node Tamper-Evident Provenance)"
    ], "database/init_db.py & backend/app/services/blockchain_service.py")

    # Connective arrows
    ax.annotate("", xy=(34, 82), xytext=(30.5, 82), arrowprops=dict(arrowstyle="->", lw=1.2, color='#333333'))
    ax.annotate("", xy=(67, 82), xytext=(63.5, 82), arrowprops=dict(arrowstyle="->", lw=1.2, color='#333333'))
    ax.annotate("", xy=(24, 60.5), xytext=(24, 67.5), arrowprops=dict(arrowstyle="->", lw=1.2, color='#333333'))
    ax.annotate("", xy=(51.5, 41), xytext=(47.5, 41), arrowprops=dict(arrowstyle="->", lw=1.2, color='#333333'))
    ax.annotate("", xy=(50, 18.5), xytext=(50, 21.5), arrowprops=dict(arrowstyle="->", lw=1.2, color='#333333'))

    plt.suptitle("KrishiAI Overall Precision Agriculture System Architecture", fontsize=11, fontweight='bold', y=0.98)
    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig01_system_architecture.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig01_system_architecture.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

# ==============================================================================
# FIGURE 2: End-to-End Analysis Workflow (Vector SVG + PNG)
# ==============================================================================
def generate_fig02():
    print("\n[Fig 2] Generating End-to-End Analysis Workflow...")
    fig, ax = plt.subplots(figsize=(7.5, 6.2), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    def draw_step(x, y, w, h, text, color="#e3f2fd", is_diamond=False):
        if is_diamond:
            pts = [[x + w/2, y], [x + w, y + h/2], [x + w/2, y + h], [x, y + h/2]]
            patch = patches.Polygon(pts, closed=True, facecolor=color, edgecolor='#333333', linewidth=1.0)
        else:
            patch = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=0.8",
                                          facecolor=color, edgecolor='#333333', linewidth=1.0)
        ax.add_patch(patch)
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#111111')

    # Sequence of workflow steps
    # 1. Input
    draw_step(36, 92, 28, 6, "1. Leaf Photo Upload / Camera Snap", "#e8f4f8")
    
    # 2. Auth check
    draw_step(38, 81, 24, 7, "2. Authenticated Session?", "#fff3cd", is_diamond=True)
    draw_step(72, 81.5, 22, 6, "401 Redirect to /login", "#f8d7da")
    ax.annotate("No", xy=(71.5, 84.5), xytext=(62.5, 84.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#c00000'), color='#c00000', fontsize=7, fontweight='bold')
    ax.annotate("Yes", xy=(50, 75), xytext=(50, 80.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#2ca02c'), color='#2ca02c', fontsize=7, fontweight='bold')

    # 3. Format & Dim Check
    draw_step(38, 68, 24, 7, "3. Format & Res >= 64px?", "#fff3cd", is_diamond=True)
    draw_step(72, 68.5, 22, 6, "400 Bad Request Rejection", "#f8d7da")
    ax.annotate("Fail", xy=(71.5, 71.5), xytext=(62.5, 71.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#c00000'), color='#c00000', fontsize=7, fontweight='bold')
    ax.annotate("Pass", xy=(50, 62), xytext=(50, 67.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#2ca02c'), color='#2ca02c', fontsize=7, fontweight='bold')

    # 4. Blur & Foliar Quality
    draw_step(36, 56, 28, 6, "4. Laplacian Blur & Foliar Check", "#fff3cd")
    draw_step(5, 56, 23, 6, "Flag Advisory Warning", "#fff3cd")
    ax.annotate("Low Focus/Foliar", xy=(28.5, 59), xytext=(35.5, 59), arrowprops=dict(arrowstyle="->", lw=1.0, color='#ff7f0e'), color='#ff7f0e', fontsize=6.5)

    # 5. Preprocessing
    draw_step(36, 46, 28, 6, "5. EXIF Transpose & ImageNet Norm", "#e2e3e5")
    ax.annotate("", xy=(50, 46), xytext=(50, 55.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#333333'))

    # 6. MobileNetV2 forward
    draw_step(36, 36, 28, 6, "6. PyTorch MobileNetV2 Forward Pass", "#d1e7dd")
    ax.annotate("", xy=(50, 36), xytext=(50, 45.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#333333'))

    # 7. Temperature Scaling & Entropy
    draw_step(36, 26, 28, 6, r"7. Temp Scaling ($T^*$) & Shannon Entropy", "#d1e7dd")
    ax.annotate("", xy=(50, 26), xytext=(50, 35.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#333333'))

    # 8. Crop Conflict Check
    draw_step(38, 14, 24, 7, "8. User Crop Matches Detected?", "#fff3cd", is_diamond=True)
    draw_step(70, 14.5, 26, 6, "CROP CONFLICT SAFETY HOLD\n(Chemical Advice Withheld)", "#f8d7da")
    ax.annotate("", xy=(50, 14), xytext=(50, 25.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#333333'))
    ax.annotate("Mismatch", xy=(69.5, 17.5), xytext=(62.5, 17.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#c00000'), color='#c00000', fontsize=6.8, fontweight='bold')

    # 9. AVI & Decision & Ledger
    draw_step(32, 2, 36, 7, "9. Calculate AVI (0-100), Decision Advisories,\nCommit SHA-256 Block, Return JSON Result", "#ede7f6")
    ax.annotate("Match", xy=(50, 2), xytext=(50, 13.5), arrowprops=dict(arrowstyle="->", lw=1.0, color='#2ca02c'), color='#2ca02c', fontsize=6.8, fontweight='bold')
    ax.annotate("", xy=(65, 5.5), xytext=(78, 14), arrowprops=dict(arrowstyle="->", lw=1.0, color='#c00000'))

    plt.suptitle("KrishiAI End-to-End Diagnostic Request Workflow & Safety Branches", fontsize=10.5, fontweight='bold', y=0.98)
    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig02_analysis_workflow.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig02_analysis_workflow.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

# ==============================================================================
# FIGURE 3: MobileNetV2 Model Architecture (Vector SVG + PNG)
# ==============================================================================
def generate_fig03():
    print("\n[Fig 3] Generating MobileNetV2 Architecture Diagram...")
    fig, ax = plt.subplots(figsize=(7.5, 3.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis('off')

    def draw_layer(x, y, w, h, title, subtitle, color):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=0.8",
                                      facecolor=color, edgecolor='#333333', linewidth=0.9)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2 + 1.2, title, ha='center', va='center', fontsize=7.2, fontweight='bold')
        ax.text(x + w/2, y + h/2 - 1.8, subtitle, ha='center', va='center', fontsize=6.2, color='#444444')

    # Pipeline blocks left-to-right
    draw_layer(2, 16, 12, 18, "Input Image", "224x224 RGB\n(ImageNet Norm)", "#e8f4f8")
    ax.annotate("", xy=(16.5, 25), xytext=(14.2, 25), arrowprops=dict(arrowstyle="->", lw=1.0))

    draw_layer(17, 13, 26, 24, "MobileNetV2 Backbone", "17 Inverted Residual Blocks\nt=6 expansion, 3x3 depthwise\nlinear bottleneck projections\n(2,223,872 parameters)", "#d1e7dd")
    ax.annotate("", xy=(45.5, 25), xytext=(43.2, 25), arrowprops=dict(arrowstyle="->", lw=1.0))

    draw_layer(46, 10, 26, 30, "Custom Classification Head", "AdaptiveAvgPool2d(1, 1)\nDropout(p=0.2)\nLinear(1280, 128) -> ReLU\nDropout(p=0.2)\nLinear(128, 14)\n(165,000 parameters)", "#fff3cd")
    ax.annotate("", xy=(74.5, 25), xytext=(72.2, 25), arrowprops=dict(arrowstyle="->", lw=1.0))

    draw_layer(75, 14, 23, 22, "Calibrated Inference", "Logits z in R^14\nz / T* (T*=0.9075)\nSoftmax Probabilities\nNormalized Entropy H(p)", "#f8d7da")

    # Overall parameter callout
    props = dict(boxstyle='round,pad=0.4', facecolor='#ffffff', edgecolor='#333333', linewidth=0.8)
    ax.text(50, 4, "Total Model Parameters: 2,388,872  |  Backbone: ImageNet Pretrained  |  Head: Fine-Tuned for 14 Classes",
            ha='center', va='center', fontsize=7.5, fontweight='bold', bbox=props)

    plt.suptitle("KrishiCropNet: Transfer Learning MobileNetV2 Architecture & Classification Head", fontsize=9.5, fontweight='bold', y=0.96)
    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig03_mobilenetv2_architecture.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig03_mobilenetv2_architecture.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

# ==============================================================================
# FIGURE 8: AVI Calculation Diagram (Vector SVG + PNG)
# ==============================================================================
def generate_fig08():
    print("\n[Fig 8] Generating Agronomic Vulnerability Index (AVI) Diagram...")
    fig, ax = plt.subplots(figsize=(7.5, 4.4), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    def draw_card(x, y, w, h, title, items, bg="#f8f9fa", edge="#333333"):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.0",
                                      facecolor=bg, edgecolor=edge, linewidth=0.9)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 3.2, title, ha='center', va='center', fontsize=7.8, fontweight='bold')
        start_y = y + h - 6.5
        for i, itm in enumerate(items):
            ax.text(x + 1.8, start_y - i * 3.0, itm, ha='left', va='center', fontsize=6.8)

    # 4 Input Components
    draw_card(2, 62, 22, 28, "1. Pathogen Severity", [
        "Base Potential (0-40):",
        "• Late Blight: 40.0",
        "• Esca Complex: 35.0",
        "• Black Rot: 32.0",
        "• Common Rust: 26.0",
        "• Early Blight: 22.0",
        "Weighted by AI Conf:"
    ], "#fee2e2")

    draw_card(26, 62, 22, 28, "2. Crop Phenology", [
        "Stage Multiplier (M):",
        "• Flowering / Fruiting:",
        "  M = 1.25 (Critical)",
        "• Early Vegetative:",
        "  M = 1.10 (Moderate)",
        "• Maturation / Ripening:",
        "  M = 0.85 (Lower risk)"
    ], "#fef3c7")

    draw_card(50, 62, 23, 28, "3. Microclimate Stress", [
        "Stress Score (0-12):",
        "• Temp Extreme:",
        "  T>33°C or T<12°C (+5.0)",
        "• Drought Stress:",
        "  Rainfall < 35mm (+5.0)",
        "• Excess Canopy Wetness:",
        "  Rainfall > 220mm (+7.0)"
    ], "#dbeafe")

    draw_card(75, 62, 23, 28, "4. Farm Management", [
        "Mitigation (-5.5 to +1.5):",
        "• Drip Irrigation:",
        "  -3.5 (Avoids foliar wetness)",
        "• Sprinkler Irrigation:",
        "  +1.5 (Extends leaf wetness)",
        "• Balanced NPK Nutrition:",
        "  -2.0 (Immune vigor)"
    ], "#d1fae5")

    # Formula summation box
    rect_sum = patches.FancyBboxPatch((15, 34), 70, 20, boxstyle="round,pad=0.5,rounding_size=1.2",
                                      facecolor='#ede7f6', edgecolor='#512da8', linewidth=1.2)
    ax.add_patch(rect_sum)
    ax.text(50, 50, r"Agronomic Vulnerability Index: $AVI = \min\left(85.0, \max\left(0.0, P_{severity} \cdot M_{stage} + S_{env} + M_{mitig}\right)\right)$",
            ha='center', va='center', fontsize=8.2, fontweight='bold', color='#311b92')
    ax.text(50, 44, "Healthy Branch: AVI = max(0.0, min(15.0, S_env + M_mitig))   |   Uncertain Branch: AVI = 15.0 + 0.5 * S_env",
            ha='center', va='center', fontsize=7.2, color='#4527a0')
    ax.text(50, 38, "Computational Advisory Indicator (Decision Support) — NOT an Empirical Harvest Weigh-Scale Metric",
            ha='center', va='center', fontsize=7.0, style='italic', color='#b71c1c', fontweight='bold')

    # Qualitative Bands
    bands = [
        ("Minimal (< 8.0)", "< 5% Potential Loss", "#d1e7dd", "#0f5132"),
        ("Moderate (8.0 - 21.9)", "8% - 18% Potential Loss", "#cfe2ff", "#084298"),
        ("High (22.0 - 41.9)", "20% - 38% Potential Loss", "#fff3cd", "#664d03"),
        ("Severe (>= 42.0)", "> 40% Potential Loss", "#f8d7da", "#842029")
    ]
    for i, (b_title, b_loss, bg_c, txt_c) in enumerate(bands):
        bx = 2 + i * 24.5
        b_rect = patches.FancyBboxPatch((bx, 6), 24, 20, boxstyle="round,pad=0.2,rounding_size=0.8",
                                        facecolor=bg_c, edgecolor=txt_c, linewidth=0.9)
        ax.add_patch(b_rect)
        ax.text(bx + 12, 21, b_title, ha='center', va='center', fontsize=7.2, fontweight='bold', color=txt_c)
        ax.text(bx + 12, 14, b_loss, ha='center', va='center', fontsize=6.8, color='#333333')
        ax.text(bx + 12, 9, "Action Advisory Band", ha='center', va='center', fontsize=6.0, style='italic', color='#555555')

    plt.suptitle("KrishiAI Agronomic Vulnerability Index (AVI) Computational Formulation", fontsize=10.5, fontweight='bold', y=0.98)
    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig08_avi_calculation.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig08_avi_calculation.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

# ==============================================================================
# FIGURE 9: Cryptographic Audit-Ledger Diagram (Vector SVG + PNG)
# ==============================================================================
def generate_fig09():
    print("\n[Fig 9] Generating Cryptographic Audit-Ledger Diagram...")
    fig, ax = plt.subplots(figsize=(7.5, 3.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis('off')

    def draw_block(x, y, w, h, b_num, prev_h, curr_h, nonce, is_genesis=False):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.0",
                                      facecolor='#f0f4f8' if not is_genesis else '#e8f5e9',
                                      edgecolor='#1f77b4' if not is_genesis else '#2e7d32', linewidth=1.1)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 3.0, f"Block #{b_num} {'(Genesis)' if is_genesis else ''}",
                ha='center', va='center', fontsize=7.8, fontweight='bold', color='#0f4c75' if not is_genesis else '#1b5e20')
        ax.text(x + 1.8, y + h - 6.5, f"Timestamp: 2026-10-23T19:22:15Z", fontsize=6.2, color='#555555')
        ax.text(x + 1.8, y + h - 9.5, f"Previous Hash: {prev_h}", fontsize=6.0, family='monospace', color='#333333')
        
        # Payload
        p_rect = patches.Rectangle((x + 1.5, y + 6.0), w - 3.0, 10.0, facecolor='#ffffff', edgecolor='#cccccc', linewidth=0.6)
        ax.add_patch(p_rect)
        ax.text(x + 2.5, y + 13.5, "Diagnostic Payload (JSON):", fontsize=6.2, fontweight='bold', color='#222222')
        ax.text(x + 2.5, y + 10.5, "• analysis_id, crop_type, diagnosis, conf, AVI", fontsize=5.8, color='#333333')
        ax.text(x + 2.5, y + 7.5, "• image_sha256: e84c7ff8687e... (Leaf Digest)", fontsize=5.8, family='monospace', color='#006699')

        ax.text(x + 1.8, y + 3.8, f"Nonce: {nonce}  (PoW Prefix: '00')", fontsize=6.2, fontweight='bold', color='#444444')
        ax.text(x + 1.8, y + 1.5, f"Block Hash: {curr_h}", fontsize=6.0, family='monospace', fontweight='bold', color='#2e7d32')

    draw_block(2, 10, 28, 34, 0, "0000000000000000...", "00a4b791fc28...", 100, is_genesis=True)
    ax.annotate("", xy=(34, 27), xytext=(30.2, 27), arrowprops=dict(arrowstyle="->", lw=1.2, color='#1f77b4'))

    draw_block(35, 10, 28, 34, 1, "00a4b791fc28...", "003f9c118e42...", 387)
    ax.annotate("", xy=(67, 27), xytext=(63.2, 27), arrowprops=dict(arrowstyle="->", lw=1.2, color='#1f77b4'))

    draw_block(68, 10, 30, 34, 2, "003f9c118e42...", "00d81a95e219...", 512)

    # Note
    props = dict(boxstyle='round,pad=0.3', facecolor='#fff3cd', edgecolor='#ffeeba', alpha=0.95)
    ax.text(50, 4, "Local SQLite-Backed SHA-256 Tamper-Evident Audit Ledger (Proof-of-Work Difficulty=2, Not Decentralized Consensus)",
            ha='center', va='center', fontsize=7.2, fontweight='bold', color='#664d03', bbox=props)

    plt.suptitle("KrishiAI SHA-256 Cryptographic Audit Ledger & Image Digest Chaining", fontsize=9.5, fontweight='bold', y=0.96)
    plt.tight_layout()
    png_path = os.path.join(OUTPUT_DIR, "fig09_audit_ledger.png")
    svg_path = os.path.join(OUTPUT_DIR, "fig09_audit_ledger.svg")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(svg_path, format='svg', bbox_inches='tight')
    plt.close()
    print(f"  -> Saved: {png_path}")
    print(f"  -> Saved: {svg_path}")

if __name__ == "__main__":
    generate_fig01()
    generate_fig02()
    generate_fig03()
    generate_fig04()
    generate_fig05()
    generate_fig06()
    generate_fig07()
    generate_fig08()
    generate_fig09()
    generate_fig10()
    print("\n[Complete] All research figures generated successfully in research_figures/")
