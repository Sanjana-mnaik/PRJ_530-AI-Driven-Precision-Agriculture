# Yield Analysis Engine — KrishiAI

## Agronomic Risk-Factor Model Methodology
Yield analysis in KrishiAI combines computer vision disease severity with microclimate and phenological stress factors.

## Calculation Formula

$$\text{Yield Impact (\%)} = \text{Base Loss} \times \left(0.5 + 0.5 \times \frac{\text{Confidence}}{100}\right) \times M_{\text{stage}} + S_{\text{env}} + M_{\text{mitigation}}$$

Where:
- **Base Loss**: Baseline foliage/yield destruction factor derived from disease classification (e.g. Healthy = 0%, Early Blight = 20%, Late Blight = 35%, Common Rust = 25%).
- **Confidence Weighting**: Scales impact by the AI predictor confidence score.
- **Phenological Multiplier ($M_{\text{stage}}$)**: $1.25$ during Flowering/Fruiting stage, $1.10$ during Vegetative stage.
- **Environmental Stress ($S_{\text{env}}$)**: Temperature stress ($>32^\circ\text{C}$ or $<12^\circ\text{C}$ adds $+5\%$), Rainfall stress ($<30\text{mm}$ drought adds $+5\%$, $>250\text{mm}$ humidity adds $+7\%$).
- **Mitigation ($M_{\text{mitigation}}$)**: Drip/Sprinkler irrigation subtracts $-3\%$ risk.

## Risk Categories
- **Minimal / Low Risk**: $<5.0\%$ Impact
- **Moderate Risk**: $5.0\% - 18.0\%$ Impact
- **High Risk**: $18.0\% - 35.0\%$ Impact
- **Severe Risk**: $>35.0\%$ Impact
