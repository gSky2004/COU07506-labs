# Mini-project proposal for group discussion

## Detecting changes in water pump sound

**Weeks 4 and 6 · Draft for the group to review**  
Group members, recording site, instructor feedback and agreed dates are still to be supplied. The group should agree on the topic before posting or submitting it.

### Problem and question

A change in the sound of a pump may justify a closer inspection. Can short audio recordings distinguish an ordinary running state from start-up and background sound on a pump excluded from training? The output is a suggestion for human review. An audio label alone cannot establish a mechanical fault.

### Proposed data collection

With permission, record from a consistent position near at least three pumps. Stay clear of moving parts and electrical connections. Observe ordinary operation without interfering with equipment. Aim for ten independent clips per state and pump when feasible. Log machine ID, session, state, microphone position, sample rate and any speed or blade-count information. Exclude conversations and identifying details. If only one pump is available, evaluate on separate days and limit the claim to that machine.

### Method and evaluation

1. Convert WAV recordings to mono and resample with anti-alias filtering to 8 kHz. This retains the 0–2 kHz region of interest with room for a transition band.
2. Assign pumps to evaluation groups before segmentation. Keep all windows from a given pump on the same side of each split.
3. Use one-second Hann-windowed frames with 50% overlap. Compare RMS, crest factor, dominant frequency and band energies with the week 6 plots. Check the pipeline against a known 50 Hz sine and an added harmonic.
4. Compare a majority-class baseline and a simple level threshold with a Random Forest. Choose thresholds using training data only. Report predictions by recording using a majority vote over windows.
5. Hold out one pump at a time. Report class counts, confusion matrices, per-class precision, recall and F1. Discuss false alarms, site noise and variation in speed. With only three machines, report results for each separately.

### Work plan

| Weeks | Proposed group work |
|---|---|
| 4–6 | Agree on the question, seek site permission and check a pilot spectrum |
| 7–9 | Collect independently labelled recordings and document exclusions |
| 10–11 | Verify resampling and prepare grouped splits |
| 12–13 | Compare features and models and review errors |

Divide collection, DSP implementation, evaluation and documentation among the actual members. Keep a record of individual contributions. Store private recordings separately and share only approved, de-identified results.

### AI-use draft

OpenAI Codex suggested this proposal, the evaluation plan and validation checks. The group still needs to confirm that the site, data volume and labels are feasible and document its own work.
