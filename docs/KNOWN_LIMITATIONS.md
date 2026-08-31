# Known limitations

1. APS/RAPS implementations are deterministic score-grid approximations and omit randomized tie handling.
2. Expert targets are simulated through a stylized majority aggregation protocol, not a full Dawid–Skene or annotator-specialty model.
3. Synthetic hierarchies mimic chapters, blocks, and labels but are not the Vietnamese ICD catalogue.
4. The HNCS closure objective values taxonomy compactness, not clinical harm.
5. Full-paper configuration is computationally large and should be executed in pre-registered blocks.
6. OOD scenarios do not carry a conformal guarantee without recalibration or a shift-aware method.
