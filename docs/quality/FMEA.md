# FMEA-style academic risk assessment

**Version:** 1.0 • **Date:** 3 December 2026 • **Scope:** academic exploratory workflow

Academic quality-engineering case study. Records document implemented controls and evidence retrospectively. See [scope and limitations](../SCOPE.md) for interpretation.

## Scoring rubric (project-specific)

Severity (S): 1 minor documentation/format effect; 2 meaningful analytical or interpretation effect; 3 major validity, traceability or data-use risk. Occurrence (O): 1 unlikely under current controls; 2 plausible; 3 observed or currently unresolved. Detection (D): 1 likely detected by explicit automated control; 2 partial/manual detection; 3 previously unreported or no adequate control. RPN = S × O × D (1-27). Scores are judgement-based, not measured frequencies or an official ICH scale. Severity is retained after controls. Residual estimates are judgement-based. A release gate overrides RPN; low RPN cannot establish acceptability. The risk estimates do not establish formal risk acceptance.

| Risk | Failure mode | Before S/O/D | RPN | After S/O/D | RPN | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| R-01 | Unreported sample exclusions | 3/3/3 | 27 | 3/3/1 | 9 | OPEN_GATE |
| R-02 | Counts dropped by null rank | 3/3/3 | 27 | 3/1/1 | 3 | MONITOR |
| R-03 | Loss of pairing | 3/3/3 | 27 | 3/1/1 | 3 | MONITOR |
| R-04 | Sensitive zero replacement | 3/3/3 | 27 | 3/3/1 | 9 | OPEN_GATE |
| R-05 | Changed or malformed input | 3/2/3 | 18 | 3/1/1 | 3 | MONITOR |
| R-06 | Environment drift | 2/3/3 | 18 | 2/1/1 | 2 | MONITOR |
| R-07 | Unverified source and usage rights | 3/3/3 | 27 | 3/3/2 | 18 | OPEN_GATE |
| R-08 | Misleading plot | 2/3/2 | 12 | 2/2/1 | 4 | OPEN_GATE |

The full rationale is in [FMEA_REGISTER.csv](FMEA_REGISTER.csv). Reassess upon change, incident or new provenance evidence. OPEN_GATE means no scientific release; MONITOR means technical mitigation is demonstrated but ongoing verification applies when inputs or code change.

Methodological context: [EMA ICH Q9(R1) quality risk management](https://www.ema.europa.eu/en/scientific-guidelines/ich-q9-quality-risk-management). The pharmaceutical guidance is a learning reference, not a binding standard for this academic exercise.
