# Before submitting on DIT-eLMS

The manual calls its final software lab **Lab 7B, Week 13**. The numbered notebooks follow that order. Read [understand.md](understand.md) alongside each notebook.

## Your own inputs

| Where | What you need to supply |
|---|---|
| Every week | Fill in the actual lab date. Check the name, registration number, BENG24COE and group 05 in the local title. Only the instructor signs the checkpoints. |
| Week 1 | Replace the three example devices with devices you actually used. Record 3–5 seconds of your voice and save it as `my_voice.wav`, ideally at 44.1 or 48 kHz. Read the actual rate from Task 1.3 and put it and the one-minute count into the first analysis answer. |
| Weeks 2, 7 and 10 | Reuse `my_voice.wav`. Listen to the paired players and write your observations where indicated. In Week 2 compare k = 8 as well as 4-, 8- and 12-bit sound. |
| Weeks 4 and 9 | Listen to the resonator and overflow examples. For Week 9 describe the audible difference. |
| Week 6 | Record ten seconds of a machine as `machine.wav`. Supply its identity and speed or blade count if known. Complete the peak and time-variation interpretation and attach the WAV or a private link to the submission. |
| Week 11 | The two-phone recording exercise is optional. The core simulated LMS and NLMS tasks are included. |
| Week 12 | For voice MFCCs, record “moja”, “mbili”, “tatu” as `words.wav`. Set the actual start and end times in `spans`. Confirm each label by listening. The alternative is the course's synthetic vowels. |
| Group | Form or confirm a group of 3–5. Discuss two forum topics in Week 1. Review the draft proposal in Week 4, agree on a topic, add member details and submit the approved proposal in Week 6. |

## Match the separate course handout

The manual references a second document, the Student Course Handout. Only the manual was provided. Check the following before treating the practice results as final.

- Compare Weeks 4–8 with the assigned worked examples. Task 6.5 uses a documented chirp and burst and Task 8.5 uses Gaussian waves. Check against Listings 2.7 and 3.4.
- For Week 11 use the actual values from Example 4.5 for pre-lab (a). The included two-weight calculation illustrates the method. Check the modulation and noise settings against Listing 4.4.
- For Weeks 12–13 check Listings 5.1–5.4. The supplied practice generator, bands, synthetic vowels and CNN were independently implemented. Replace `vibration_data.py` with the course file in the working directory and check feature definitions, class order, network and augmentation. Repeat both notebooks and update numerical interpretations after any change.
- The project draft and reflection use a proposed pump-monitoring topic. Adapt them to your group's decision and express the reflection in your own words.

## Run and review

1. Keep the personal copy on your computer. Use the registration-number filenames for DIT-eLMS. The public repository omits personal identifiers, recordings and private observations.
2. In Colab, upload the notebook and the required WAV or Python files in the Files panel of that runtime. In Jupyter, keep them next to the notebook. For a local environment install `requirements.txt` and open JupyterLab.
3. Restart the kernel or session and run all cells in order. Verify that audio and data cells identify the intended source. A plot from a fallback example cannot establish a personal observation.
4. Read the Markdown answers against your own results. Revise any reference figures that changed. Explain each calculation without reading the answer, then use your own wording. Complete the AI-use statement with the checks you actually performed. Tick the understanding confirmation only when it is true.
5. Show the checkpoint results in class. Keep [the record sheet](laboratory-record.csv) for initials and marks. Save or download the executed notebook with its outputs, reopen it and submit on DIT-eLMS by the lecturer's deadline. GitHub stores the working copies.

The lecture manual requests original observations, an individual understanding of the code and declared AI assistance. Signatures, marks, personal confirmations, listening impressions and submission dates remain yours or the instructor's.
