# Understand the DSP labs

**COU 07506 • Weeks 1–13 • Lab 0 through Lab 7B**

Start each week by predicting one result on paper. Run the notebook, compare the output with your prediction, then change one parameter and predict what will change. If you are asked to explain a line, name its input, the operation, and the units of its output.

The numbers below are reference checks from the supplied examples and synthetic practice data. Measurements of your voice, machine, listening experience and computer speed belong to your own run.

## Read the Python first

| Expression | Meaning | Try it |
|---|---|---|
| `np.arange(N)` | Integer indices 0 to N−1 | N = 4 gives [0,1,2,3] |
| `t = n/fs` | Turn sample positions into seconds | Index 80 at 8 kHz is 10 ms |
| `np.sin(2*np.pi*f*t)` | f cycles per second, with the phase in radians | Double f and count the cycles |
| `x[::4]` | Take indices 0,4,8,… | Divide the rate by four |
| `x[::-1]` | Read the array backwards | Compare with a tapped delay line |
| `X @ w` | Weighted sum for each row | [2,3] @ [4,5] = 23 |
| `np.abs(X)` | Magnitude of real or complex values | The magnitude of 3+4j is 5 |
| `np.argmax(A)` | Index of the largest entry | Use f[index] to read Hz |
| `np.allclose(x,y)` | Compare results within floating-point tolerance | Tiny errors can be harmless |
| `assert condition` | Stop if a check fails | Explain the expected value before changing anything |

**Units to remember.** Rate is measured in samples per second. One sample lasts 1/fs seconds. A record of N samples lasts N/fs seconds. A transform of length N has bin spacing fs/N. Use 20 log₁₀ for amplitude ratios and 10 log₁₀ for power ratios. Squaring the amplitude explains the factor of two.

## 01 · Lab 0 · Sequences and sound

[Notebook](COU07506_Week01.ipynb) · Show the four stems, changed parameters and the waveform with rate and duration.

- `n == 0` produces a Boolean mask. Converting it to numbers gives one at zero and zero elsewhere. The step uses ≥ instead. Multiplying by the step suppresses the negative-index samples.
- A negative base alternates signs. Its absolute value controls growth. An impulse response growing as 1.1ⁿ cannot be BIBO stable because even a unit impulse produces an unbounded output.
- A sampled cosine repeats when the phase increment over an integer number of samples is an integer multiple of 2π. For 1/7.5 = 2/15 cycles per sample, 15 samples give two full turns.
- A stereo array has one row per instant and two columns. Taking the mean across columns makes it mono. Normalization divides by the peak, preserving time and pitch. At 48,000 Hz, a minute in mono has 2,880,000 values. Use the actual WAV rate for your answer.

**Try it.** Change the exponential base to −1. Its magnitude stays constant. Explain why the absolute sum still diverges.

## 02 · Lab 1A · Sampling and quantization

[Notebook](COU07506_Week02.ipynb) · Show the alias table and SQNR graph.

A 7 Hz cosine sampled at 10 Hz advances 0.7 cycles per sample. Going forward 0.7 of a turn reaches the same point as going backward 0.3. Cosine is even, so the sampled values match a 3 Hz cosine. For rates 10, 12, 14 and 20 Hz the aliases are 3, 5, 7 and 7 Hz. At exactly twice the frequency a sine starting at zero can vanish at every sample.

`signal.decimate` removes frequencies above the lower Nyquist limit before dropping samples. Compare paired players at k = 8. Write down what you hear. The practice chirp should fold repeatedly without a filter.

With a 2 V span and three bits there are eight levels spaced 0.25 V apart. In the supplied quantizer the largest code is +0.75 V. Adding one bit halves the step and approximately quarters the noise power, yielding 6.02 dB. The measured overall fit was 6.37 dB/bit. Low-bit clipping and a short repeating sine affect the fit.

## 03 · Lab 1B · Convolution, systems and delay

[Notebook](COU07506_Week03.ipynb) · Show the system table and matching impulse responses.

For y[n] = Σ x[k]h[n−k], take n = 2 in the pre-lab. The valid sum is 1×0 − 1×1 + 2×2 = 3. The last nonzero product can occur at (L−1)+(M−1), giving L+M−1 positions. The compiled function evaluates the same sum much faster.

Linearity asks whether a weighted sum passes through unchanged in form. Time invariance asks whether shifting before or after gives the same result. Squaring fails the first, multiplying by n fails the second and a fixed moving average passes both.

Cross-correlation slides one waveform past the other. At 1 kHz, 37 samples give 37 ms or 343×0.037 = 12.691 m one way. Reversing the argument order changes the lag sign. Increase noise to SD 4 and the seeded peak moves to 87 samples.

**Recursion check.** At rest h[0] = 1. Then h[1] = 1 + 0.75 = 1.75. A constant input eventually gives y(1−0.75+0.125) = 2, hence 16/3.

## 04 · Poles, zeros and stability

[Notebook](COU07506_Week04.ipynb) · Show H1–H4 and the resonator.

Write H(z) as numerator divided by denominator. The numerator roots are zeros and the denominator roots are poles after cancellations. For a causal system test each pole's distance from the origin. A radius below one gives decay, one gives a persistent component and above one gives growth. H1 and H4 pass. H2 grows. H3 has an uncancelled pole at −1.

A conjugate pair makes a real oscillation. Its angle sets the oscillation frequency and its radius controls decay. At 8 kHz a 1 kHz oscillation has angle 2π×1000/8000 = π/4. Zeros at +1 and −1 suppress DC and Nyquist. The code slightly adjusts the pole angle to put the magnitude peak exactly at 1 kHz.

**Try it.** Reduce r from 0.97 to 0.8. The ringing dies sooner and the resonance widens.

## 05 · Lab 2 · FFT

[Notebook](COU07506_Week05.ipynb) · Show the FFT check, timings and log-log plot.

Trace [0,1,2,3] with a pencil. The bit-reversed order is [0,2,1,3]. Pair sums and differences give [2,−2,4,−2]. The second stage combines these using factors 1 and −j, producing [6,−2+2j,−2,−2−2j]. The copy of the upper half is necessary because the lower result also uses its old values.

At N = 4096 a reference run gave 327.81 ms for the matrix and 9.84 ms for the Python FFT. The ratio is about 33.3. Recheck on your own machine. The FFT reduces operations, but memory traffic, Python loops and transform setup also cost time.

Zero-padding a four-sample pulse samples the same spectrum more finely. It adds no observation time. In convolution the reason for padding is different. Two lengths 10,000 and 501 need 10,500 output positions. A 16,384-point FFT fits all of them without circular overlap.

## 06 · Lab 3 · Measuring real spectra

[Notebook](COU07506_Week06.ipynb) · Show the 50 Hz test, THD and labelled recording peaks.

The window reduces endpoint jumps and changes amplitude. Dividing by its sum corrects the coherent gain. Doubling positive interior bins accounts for their negative-frequency partners. DC and Nyquist have no distinct partner. A bin-centred sine of amplitude 3 must return 3.

The weak 160 Hz sine is −40 dB. Leakage from the strong tone alone was about −31 dB with a rectangular window, −63 dB with Hann and −93 dB with Blackman–Harris. Only the latter two put the interference well below the weak signal.

THD divides the root-sum-square of harmonics excluding the fundamental by the fundamental. Here √(2.5²+1.5²+0.8²)/10 = 30.23%. For your machine, compare peaks against rpm/60, blade count times shaft frequency, 50 Hz and 100 Hz. Mark uncertainty if several explanations fit. A long spectrogram window makes steady tones sharper and smears short events.

## 07 · Lab 4A · FIR design

[Notebook](COU07506_Week07.ipynb) · Show the window table and the three verified designs.

The ideal low-pass response extends indefinitely. Select a finite centred portion of the sinc and multiply by a symmetric window. Window shape controls sidelobes. More taps narrow the transition. The filter order is one less than the number of taps.

The 53-tap starter reached 49.63 dB rejection, just below 50 dB. The verified odd-length search found Hamming 55, Kaiser 49 and Remez 43. Remez distributes the allowed error across both bands. The 55-tap symmetric filter delays each passband component by (55−1)/2 = 27 samples. At 8 kHz this is 3.375 ms.

**Try it.** Locate the 2500 Hz line before filtering. Look for its reduction and listen for loss of high-frequency speech detail.

## 08 · Lab 4B · IIR design

[Notebook](COU07506_Week08.ipynb) · Show the order table, cost comparison and synthetic beat.

IIR feedback reuses previous output information. The bilinear transform maps an analogue filter into discrete time and warps the frequency scale. Prewarping makes the requested cut-off land in the right place. The same specification required Butterworth order 8, Chebyshev I and II order 5 and elliptic order 4.

At 500 Hz sampling the 50 Hz notch has zeros at angle ±0.2π. Bringing the poles closer to the zeros narrows the rejected band. The measured direct width fell from 16.02 Hz to 1.60 Hz between r = 0.9 and 0.99.

Forward–backward filtering uses the future and cancels phase lag. It squares the amplitude response. For live monitoring a causal stage must work with available samples. The demonstration uses a synthetic waveform for signal-processing practice.

## 09 · Lab 5 · Finite precision

[Notebook](COU07506_Week09.ipynb) · Show the radius sweep and explain your choice of precision.

In direct form II, w₁ and w₂ store the previous two internal states. Calculate w₀ and the output before shifting those states. A cascade feeds each second-order section's output to the next section. A parallel realization sums branch outputs.

The quantizer rounds coefficients to multiples of 2⁻ᵇ. Small changes in a high-order polynomial can move its roots sharply. The direct form first passes at 15 fractional bits, fails at 16, then passes from 17 through 24. The cascade passes from 5, but a tiny numerator can round to zero. Check both stability and gain. Fractional bits exclude sign and integer bits.

**Try it.** Add one to 32767. Wrap gives −32768. Saturation gives 32767. Explain the jump in the waveform.

## 10 · Lab 6A · Changing sample rate

[Notebook](COU07506_Week10.ipynb) · Show polyphase agreement and the timing table.

A 1600 Hz tone becomes 400 Hz after direct decimation from 8 to 2 kHz. In the reverse task zero insertion repeats the 300 Hz spectrum at 1700, 2300 and 3700 Hz. Filtering removes those copies, and gain four restores amplitude.

For 44.1 to 16 kHz divide both rates by 100. Interpolate by 160 and decimate by 441. The implementation combines these operations. In a polyphase decimator the coefficients at positions k, k+D, k+2D, … belong to one phase. The delayed input samples align that phase with each output. Summing the phases reproduces direct filtering at the retained instants.

A 247-tap 48 → 8 kHz design used 11,856,000 direct versus 1,976,000 polyphase products/s. Timing also includes memory copying and function calls.

## 11 · Lab 6B · Learning to cancel noise

[Notebook](COU07506_Week11.ipynb) · Show the learning curves, SNR table and level jump.

The reference microphone provides noise v. The primary input d contains the wanted signal plus noise arriving through an unknown path. The weighted reference estimates that unwanted part. The error e = d − wᵀv is the cleaned output. The update w ← w + 2μev moves weights toward a better noise estimate.

For x = 1 and d = 2 with μ = 0.25, each step closes half the gap. Starting at zero gives 1, 1.5 and 1.75. In the simulation, cancellation improved SNR from −6.10 to 15.66 dB. Larger steps can adapt quickly but add steady-state error.

A tenfold amplitude jump multiplies power by 100. A fixed LMS step can become unstable. NLMS divides by the input vector's squared length plus a small positive constant to handle silence.

## 12 · Lab 7A · Features and honest testing

[Notebook](COU07506_Week12.ipynb) · Show the classifier reports and calculate precision, recall and F1 by hand.

Each recording becomes 11 numbers. RMS measures overall level. Crest factor compares the highest absolute sample with RMS. Kurtosis highlights rare extremes. The spectral centroid is a magnitude-weighted average frequency. Seven bands describe where energy occurs. MFCCs give a compact summary of the log-mel spectral envelope.

The practice generator produced 800 independent records. The 75/25 split gives 600 for training and 200 for testing. Both models scored 97%. Read confusion matrix rows as actual classes and columns as predictions. Six imbalance examples were labelled healthy. For imbalance, precision = 44/44 = 1, recall = 44/50 = 0.88 and F1 = 88/94 ≈ 0.936.

The separate leakage experiment had 77 recordings on both sides of the random frame split. Its score was 82%. Holding out complete recordings reduced it to 33%. That is the relevant estimate for unseen sources in that experiment. The two experiments use different simulated signals.

## 13 · Lab 7B · Learning filters from recordings

[Notebook](COU07506_Week13.ipynb) · Show the parameter count, learning curves and first-layer responses.

The tensor axes mean batch, channel and time. A single-channel recording needs the middle dimension, supplied by `unsqueeze(1)`. A convolution learns local patterns, ReLU keeps positive responses, max-pooling selects a local maximum and reduces the sample count. Global averaging leaves one value per channel. The final linear layer produces four class scores.

Count weights and biases as output channels × (input channels × kernel width + 1). The first layer uses 8(33+1) = 272. The full model uses 3,828 parameters. The ten-class pre-lab question describes a separate architecture with 9,594.

During each training batch, `zero_grad` clears old gradients. The forward pass produces scores. Cross-entropy measures the prediction error. `backward` computes gradients and `step` updates the weights. Predicting on held-out data uses no weight updates. Compare the two small runs to isolate augmentation. A difference between the full and small datasets also reflects sample count.

**Read the reference results.** The full network got 191 of 200 test examples right (95.5%). The forest got 194 (97%). Both recognized all simulated bearing examples without false positives. At the smaller training size the test score moved from 88.5% to 89.5% with augmentation. This modest improvement applies to one split. Try other training seeds before drawing a strong conclusion.

**Before presenting.** Trace k0 in the kernel plot. It peaks at 992 Hz, close to the simulated bearing resonance, while k5 peaks at DC. Compare the gains at 32, 64 and 96 Hz. A simulation cannot establish that the model works on a real pump.
