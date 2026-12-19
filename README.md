# COU 07506 · Digital Signal Processing

Weekly Jupyter notebooks for the 2026/27 DSP laboratory at Dar es Salaam Institute of Technology. These are working copies for study and testing. Personal details, recordings, instructor initials and completed listening notes stay with the submission copies.

## Google Colab

These links open the public practice copies. To keep edits, save a copy in your own Drive. Personal recordings are excluded. For voice exercises, use a private notebook and keep your WAV and its playback outputs private.

| Week | Notebook | Launch |
|---|---|---|
| 01 | [Signals and audio](COU07506_Week01.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week01.ipynb) |
| 02 | [Sampling, aliasing and quantization](COU07506_Week02.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week02.ipynb) |
| 03 | [Convolution and correlation](COU07506_Week03.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week03.ipynb) |
| 04 | [Poles, zeros and stability](COU07506_Week04.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week04.ipynb) |
| 05 | [FFT implementation](COU07506_Week05.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week05.ipynb) |
| 06 | [Spectral analysis](COU07506_Week06.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week06.ipynb) |
| 07 | [FIR design](COU07506_Week07.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week07.ipynb) |
| 08 | [IIR design and ECG](COU07506_Week08.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week08.ipynb) |
| 09 | [Finite precision](COU07506_Week09.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week09.ipynb) |
| 10 | [Multirate processing](COU07506_Week10.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week10.ipynb) |
| 11 | [Adaptive noise cancellation](COU07506_Week11.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week11.ipynb) |
| 12 | [Lab 7A · Classification](COU07506_Week12.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week12.ipynb) |
| 13 | [Lab 7B · 1-D CNN](COU07506_Week13.ipynb) | [Open in Colab](https://colab.research.google.com/github/gSky2004/COU07506-labs/blob/main/COU07506_Week13.ipynb) |

## Run a notebook

Start with [the submission checklist](START-HERE.md) and [the study guide](understand.md). The set ends at Week 13, Lab 7B. The [verified run](https://github.com/gSky2004/COU07506-labs/actions/runs/50510666242) used test audio and independent practice data. Check the companion handout and repeat recording-dependent work with the actual files. The [proposal](mini-project-proposal.md) is a discussion draft.

| Weeks | Topics |
|---|---|
| 1–3 | Sequences, sampling, quantization, convolution and correlation |
| 4–6 | Poles and zeros, FFT and real-signal spectra |
| 7–9 | FIR, IIR and finite word length |
| 10–11 | Sample-rate conversion and adaptive noise cancellation |
| 12–13 | Vibration features, classification and a 1-D CNN |

Open a notebook in Google Colab or run Jupyter with Python 3.11 or newer. For all weeks use `python -m pip install -r requirements.txt`. Start a fresh kernel and run the cells in order. The checks compare computed results with known examples or library functions.

Place a 3–5 second mono or stereo WAV named `my_voice.wav` in the notebook working directory for voice exercises. The test signals identify themselves when the recording is absent. The optional Octave file repeats Task 1.1.

## Submission

Use the lecturer's registration-based filename for the private copy. Complete the pre-lab, review every result, explain the analysis in your own words and add actual listening observations. Show the checkpoint evidence to the instructor. Complete the AI-use statement and submit the executed notebook through DIT-eLMS.

OpenAI Codex assisted with drafting code, checks and explanations. The verification steps are listed in the notebooks.
