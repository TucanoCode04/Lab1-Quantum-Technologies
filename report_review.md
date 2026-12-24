# Review of the final report: what is still open

One part per experiment, plus one for the form of the whole report. The points already solved were removed, so the ID numbers have gaps.

| Part | IDs | High | Medium | Low |
|---|---|---|---|---|
| 1. BB84 and Chapter 1 | BB | 4 | 20 | 28 |
| 2. Backflash | BF | 3 | 12 | 16 |
| 3. SPAD and Appendix | SP | 7 | 18 | 22 |
| 4. Spectroscopy | CS | 4 | 17 | 16 (+6 already approved by the professor) |
| 5. Form of the whole report | FO | 3 | 19 | 16 |

**Where to edit:** only in the folder `report`, not in `report_v2`. Davide copies the changes into `report_v2`.

**References:** cite only the papers given in the slides and handouts. Ignore any suggestion below that needs another paper.

**Line and page numbers** refer to `report_v2` before the last corrections. Search for the quoted text instead of trusting the number.

**Already done in `report_v2`:** typos and grammar, plots, table layout, bibliography. You do not need to redo these in `report`. Nothing in the results or the conclusions of the four experiments was changed: those points are listed here for you to decide and to write.

---

# Start here

## A. Only the group can answer these (notebook or memory)

| ID | Question |
|---|---|
| SP-01 | Beam splitter: the readings 13.17 nW and 2.714 uW give 23.1 dB, the analysis uses 20 dB. With 23.1 dB, eta_0 becomes about 34% instead of 16.7%. Which one is right? |
| SP-26 | Was N_env in the quick check 790 or 700? Please check the notebook. |
| BB-14 | Three extra rounds with Eve are in `Dati BB84.txt` but not in the report. Were they measured? With them the result is 8/24 = 33%, not 8/21 = 38%. |
| BB-14 | The same file has notes about changing a bit to obtain 25% ("Truccati"). The report uses the values marked "Veri". Please confirm this, explain the note, and decide if it should stay in the repository. |
| BF-03 | Who gave eta_OTDR = 0.196 +- 0.004? Probably the professor, to confirm. |
| CS-01 | Cite Steck revision 1.6 (the numbers you used), or update the numbers to revision 2.3.4? The first is easier. |
| FO-03 | Where does Fig. 5.1 (cesium levels) come from? |

## B. Most important points still to fix

| ID | What |
|---|---|
| SP-17 | The sentence "they need the information to be always transmitted correctly" gives the wrong reason why efficiency matters in QKD: a lost photon is not an error. Please rewrite it; a new sentence is suggested. |
| SP-03, SP-04 | The scatter of the points is attributed to the VOA, but the data do not show the cause. With the other standard treatment, D_t is 6.5 +- 4.3 us instead of 10 +- 3 us. |
| SP-05, SP-06 | Dead time is called negligible at 38 dB, but the fit gives a loss of about 13% there. The 58% probability does not explain this loss. |
| SP-07 | The efficiency does not decrease regularly with the count rate: the 44 dB point is the highest. |
| BB-02, BB-03 | No uncertainty on 40.4%, 0% and 38.1%, and no calculation behind "statistically consistent". The values are given in the points. |
| CS-02, CS-03, CS-05 | I_sat is for pi-polarized light, not isotropic; the dips do not "align accurately" (offset of about 23 MHz); the calibration uncertainty seems counted twice. |
| BF-01 (Davide) | The +-0.034 does not include the choice of the window: moving its start by one bin changes P_L by about +7% or -6%. Decide if the text should say it. |
| SP-02 | The 2% uncertainty on tau is only 0.09 dB, too small for a chain made of nominal values. |
| BB-04 | Bob's random results are unbalanced towards 0 (11 ones out of 44), and all 8 errors are 1 -> 0. The report does not mention it. |
| BB-06, BB-07 | Chapter 2 has no figure, and does not give the physical reason of the security (no-cloning, non-orthogonal states). |
| CS-06, CS-07 | The quoted uncertainties are only statistical, and the +-1 °C of the cell is not propagated to n_th. |

## C. Figures

Figures 3.2, 4.3, 5.1 and 5.2 stay as they are. Their size and captions were adjusted in `report_v2`, and all the plots were made again there. You do not need to change them.

## D. Form

- The chapters read as written by different people: "we" appears 57 times in Chapter 4 and 2 times in Chapter 2, and the section structure changes in every chapter (FO-07, FO-22 to FO-25).
- No abstract and no general conclusions (FO-09).
- US Letter paper instead of A4, and bitmap fonts (FO-11, FO-12). There is no page limit, so A4 is possible.
- A one-page style sheet to agree on is at the end of Part 5.

## E. How to read the rest

- Points marked "hypothesis, to discuss" are not supported by the data. They should not go into the report as they are.
- Not verified by anybody: datasheets of the SPAD, VOA and power meter (models not known), some books, and part of the papers.

---

# Part 1. Experiment I (BB84) and Chapter 1

Pages: "p. N" is the number **printed** on the page. The file is `pages/p-(N+1).png` (example: printed p. 5 = `p-06.png`).
Lines without a file name are in `bb84/bb84.tex`. "main.tex" is `Lab_of__Quantum_Technology_v2.tex`.
"Kit manual" = Thorlabs EDU-QCRY1 manual, MTN005660-D02, Rev C, 1 Dec 2020 (text read). "Slides" = `2026_Qcomm_polito.pdf`.

## Summary

- The chapter is clear and honest about the classical light. **All tables are internally correct**: I recomputed sifting, matches, errors, key and OTP with a script and found no wrong entry.
- **No uncertainty is given anywhere**, although the slides ask for it. "Statistically consistent" is written without a number (the numbers do support it: 1.4 sigma in both cases).
- **Bob's "random" results are strongly unbalanced towards 0** (11 ones out of 44; with Eve 1 out of 13), and all 8 errors are 1 -> 0. The report does not mention it.
- Missing theory: no-cloning theorem / non-orthogonal states, probability of detecting Eve, QBER thresholds from the literature.

## Findings

### High

**BB-02. No uncertainties on any result** - pp. 9, 12, 13, `bb84.tex:372-377, 804-812, 825-832`
- Now: 40.4%, 0%, 38.1% with no uncertainty.
- Problem: slides 30-32 ("What will you evaluate? Uncertainties!") ask for them. Three digits with no uncertainty also suggest a precision that 21 events cannot give.
- Calculation (binomial):
  - sifting: sqrt(0.404*0.596/52) = 6.8% -> (40 +/- 7)%
  - QBER with Eve: sqrt(0.381*0.619/21) = 10.6% -> (38 +/- 11)%; 95% Clopper-Pearson interval 18%-62%
  - QBER without Eve: 0/21 does not mean "exactly 0": 95% one-sided upper limit = 1 - 0.05^(1/21) = 13.3%
- Fix: add these values in the equations or in the next sentence, and one sentence in the theory: "The number of errors follows a binomial distribution, so the standard uncertainty is $\sqrt{Q(1-Q)/N_{\mathrm{comp}}}$." (For 0/21 this formula gives 0, so quote the upper limit instead.)

**BB-03. "Statistically consistent" / "compatible with statistical fluctuations" without a number** - pp. 9, 12, 13, `bb84.tex:377, 812, 832`
- Problem: the conclusion is right, but no calculation is shown.
- Calculation:
  - sifting: expected 26 +/- 3.6; observed 21, i.e. 1.4 sigma; P(21 or fewer) = 10.6%
  - Eve: expected 21*0.25 = 5.25 errors, sigma = sqrt(21*0.25*0.75) = 1.98; observed 8, i.e. 1.4 sigma; P(8 or more) = 13.0%
- Fix, line 377: "For 52 rounds the expected number of matching bases is $26 \pm 3.6$; the observed 21 is $1.4\sigma$ below, so it is statistically consistent with 50%." Line 812: "For 21 bits and an error probability of 0.25, the expected number of errors is $5.3 \pm 2.0$; the observed 8 is $1.4\sigma$ above it (probability of 8 or more errors: 13%)."

**BB-04. Bob's random outcomes are unbalanced, and this is not mentioned** - pp. 7-8, 12, `bb84.tex:186, 188, 738, 816`
- Now: the electronics reproduces "the 50% probability of obtaining either measurement outcome" and "the kit reproduces the measurement statistics of the BB84 protocol".
- Your data, only rounds where Bob's basis differs from the incoming state:

| Case | Rounds | Bob = 1 | Expected | P(this few or fewer) |
|---|---|---|---|---|
| Without Eve (31 discarded rounds) | 31 | 10 | 15.5 | 3.5% |
| With Eve (Eve and Bob different) | 13 | 1 (only round 33) | 6.5 | 0.17% |
| Together | 44 | 11 | 22 | 0.06% |

- Eve's own random outcomes look normal: 6 ones out of 13.
- Consequence: **all 8 errors are "Alice 1, Bob 0"** (rounds 6, 12, 21, 31, 32, 44, 45, 46). In the 13 mismatched rounds Alice had nine 1s (8 errors) and four 0s (0 errors). So "compatible with fluctuations" is true for the *number* of errors, but not for their *pattern*.
- Caution: I looked for this after seeing the data, so the probabilities are indicative. The manual shows an invented example with the same pattern and says there it is pure chance (p. 29, note 8).
- Fix: report the counts, and do not write that the 50/50 statistics was reproduced by the data. Suggested text: "In the rounds with different bases Bob recorded the value 1 in 11 of 44 cases, instead of the expected 22; all eight errors are of the type $1 \rightarrow 0$."
- Hypothesis, to discuss (not supported by data yet): unequal light on, or alignment of, Bob's two sensors, so that the electronics did not see "equal" intensities. The manual says the random choice happens when the two sensors receive equal intensities (p. 33) and asks to test all 8 cases first (p. 37). Did you do this test?

**BB-06. No figure in the whole chapter** - pp. 5-13
- Problem: a reader cannot see where laser, HWPs, PBS and sensors are, or where Eve stands. The prereport had a protocol figure (Fig. 1.1); this version has none (commented placeholder at lines 66-68).
- Fix: (1) a labelled scheme of Alice - Eve - Bob in Section 2.2, or your own photo of the set-up; (2) optionally a protocol scheme in 2.1.
- Do not reuse `fig_bb84_protocol.png` as it is: its bit convention is different from Table 2.1, and its column 10 is wrong (photon at -45° measured in "+", marked with a red cross, but the final "Key bits" row still shows 0 instead of "-").
- `fig_bb84_demonstration_kit_optional.png` is a Thorlabs advertising picture (logo, mascot, laser warning). If you use it, crop it, label the parts and write the source.

### Medium

**BB-07. The physical reason for the security is missing** - pp. 5-6, lines 15-20, 74-80
- The text never mentions the no-cloning theorem or that the four states are not all orthogonal. Slides 4 and 16-17 give this as the basis of QKD security, and your prereport had it.
- Fix, after line 75: "Because the four states are not all mutually orthogonal, Eve can neither copy an unknown state (no-cloning theorem) nor distinguish the states with certainty without disturbing them." Cite Gisin 2002, Sec. II C 2.

**BB-08. Consequence of classical light for the security is missing** - pp. 8, 13, lines 188, 839-840
- The text says it is not true single-photon detection, but not *why* this matters. The manual says it clearly (Sec. 5.8, p. 19): with a classical source Eve can take a part of the light and send the rest to Bob, without being noticed.
- Fix, line 839: add "With classical pulses Eve could split off part of the light without introducing errors; the detection of Eve shown here therefore holds only for the intercept-resend attack we simulated."

**BB-09. Probability of detecting Eve is missing** - pp. 6, 12
- With ideal intercept-resend on all bits, comparing n bits detects Eve with probability P = 1 - (3/4)^n. For n = 21: 1 - 0.75^21 = 99.8%. For n = 10 it would be 94%.
- Fix: add this formula after Eq. (2.4) and the value 99.8% in Section 2.4.2. It also justifies comparing all 21 bits.

**BB-10. The zero-error criterion is not explained, and no real threshold is given** - pp. 6, 10, 12, 13, lines 99, 441, 817, 834
- "Zero-error criterion adopted for this demonstration" appears without a reason. In a real system the QBER is never zero, as line 100 itself says.
- Literature: secure key possible below about 11% with one-way post-processing (Shor-Preskill); up to 18.9% and 20.0% with two-way; insecure above 25% (Lo and Lütkenhaus 2007, Sec. on security proofs).
- Fix, line 99: "...not a universal security threshold; for example, for one-way post-processing a secret key can be extracted up to a QBER of about 11% [ref]." Line 441: "We accepted the key only if no error was found, because no error correction was implemented."
- Note: your 95% limit without Eve (13.3%) is above 11%, so 21 bits are not enough to certify a real key. This is worth one sentence.

**BB-11. The most direct test of the theory is not reported** - pp. 11-12, lines 643-646, 736-738
- Line 738 says different bases were "potentially introducing discrepancies", with no number. From your tables: in the 8 rounds with the same basis there are 0 errors; in the 13 rounds with different bases there are 8 errors (62%, expected 50%, i.e. 6.5 +/- 1.8).
- This explains the 38.1%: Eve chose the wrong basis in 13/21 = 62% of the rounds (expected 50%), and Bob was wrong in 8/13 = 62% (expected 50%). 0.619*0.615 = 0.381.
- Fix, line 738: "All eight errors occurred in the 13 rounds in which Eve used the wrong basis, i.e. 62% of them, compared with the expected 50%."

**BB-12. Eve's knowledge of the key is not reported** - p. 11, lines 643-646
- Eve's bit equals Alice's in 12 of 21 rounds (57%): 8/8 with the same basis and 4/13 with different bases. The ideal value is 75%; P(12 or fewer) = 5.6%. Gisin 2002 (Sec. II C 3) says Eve gains 50% information with this attack.
- Fix: one sentence with 12/21.

**BB-13. How many rounds were sent with Eve: 52 or 21?** - pp. 11-12, lines 555, 562, 654
- "For each experimental round, Eve randomly selected..." suggests 52. "The measurement outcomes were recorded for the 21 experimental rounds retained" suggests that only 21 were sent or written down.
- In real BB84 Eve acts before sifting, on all rounds. The manual asks to send all 52 rounds and to choose *new* random bases and bits (Exercises 9-10).
- Fix: say exactly what you did. If only 21 rounds were sent: "Only the 21 rounds with matching bases were repeated."

**BB-14. Three extra rounds in your notes are not in the report** - p. 12; `bb84/Dati BB84.txt`
- The notes have, for the Eve run, four bits after the 20 key bits: Alice "0 100", Eve "0 110", Bob "0 100". The first is round 51 (in the report). The other three appear nowhere in the report.
- If they are real sifted rounds, there were 24 compared bits and the QBER is 8/24 = 33.3%, not 38.1%.
- Fix: decide whether these rounds belong to the measurement. If yes, include them or say why they are excluded. See also the questions at the end.

**BB-15. The function of Bob's HWP is not explained** - p. 7, lines 174-176, 287
- The PBS always separates H and V. The text never says that Bob's HWP rotates the diagonal states onto H/V, so that the fixed PBS measures in the X basis. This is the key idea of the receiver. The correction in your notes ("explain Alice and Bob better, the reference system is the beam splitter") asks for the same thing.
- Fix, after line 174: "With the $45^\circ$ setting, Bob's HWP rotates the diagonal polarizations by $45^\circ$ onto $H$ and $V$, so that the fixed PBS distinguishes them. With the $0^\circ$ setting the rectilinear states are not rotated."

**BB-16. Physical HWP angles not given** - p. 7, lines 165-176
- The text says the numbers are not the physical angles, but does not give those.
- Fix: from alpha = 2 theta, the settings 0°, 90°, +45°, -45° correspond to theta = 0°, 45°, 22.5°, -22.5°. The kit mounts have 22.5° steps (manual p. 6). Move line 176 directly after line 172 and cite the manual (p. 12).

**BB-17. Eve's station incompletely described** - p. 7, line 172; p. 11, lines 555-558
- "Alice's (and Eve's) mount" is only half of it. Eve has a Bob-type receiver (0°/45° mount, PBS, two sensors) **and** an Alice-type transmitter (a second laser and a four-position mount). Kit parts: 2 lasers, 4 HWPs, 2 PBSs, 4 sensors (manual pp. 6-7).
- Line 108 says "a 635 nm laser source", so the reader thinks there is only one.
- Fix, line 108: "The kit contains two 635 nm laser modules (Alice and Eve), four HWPs in indexed rotation mounts, two PBSs, four optical sensors and the control electronics."

**BB-18. Laser operating mode not given** - p. 6, lines 108-121
- The kit has two modes: continuous wave (alignment) and short pulses, one per bit (measurement) (manual p. 32). The report never says that one bit = one pulse. The same for the sensors: "adjustment mode" and "measuring mode" (manual p. 33); the report names only the second, without explaining it (line 186).
- Fix: add one sentence for each. Also mention that the laser is class 2.

**BB-19. The 5-bit code for the letters is not given** - p. 10, line 447
- A reader cannot check R = 10001. The code is A = 0, B = 1, ..., Z = 25 in binary (manual p. 45). I checked: R = 17, O = 14, M = 12, A = 0, all correct.
- Fix: "...using five bits per character (A = 00000, B = 00001, ..., Z = 11001)".

**BB-21. The OTP result does not "confirm" what is written** - p. 10, line 538; p. 13, line 836
- "Bob successfully recovered ROMA, confirming that Alice and Bob obtained identical bit sequences". The equality was already verified by comparing all 21 bits, and the OTP uses only 20 of them.
- Fix: "Bob recovered the original message ROMA, as expected since the two sequences are identical." Line 836: "showed" instead of "confirmed".

**BB-22. How the ciphertext was sent is not said** - p. 10, line 497
- In the kit exercise the ciphertext is sent optically in the + basis (manual p. 40, Exercise 6). "Bob received the ciphertext" is unclear.
- Fix: state "sent optically in the $Z$ basis" or "communicated classically", as you did.

**BB-23. Random number generators not specified** - p. 8, lines 205, 285; p. 11, line 555
- Phone app, Python, dice? The OTP needs a "uniformly random" key (line 8), so the source matters.
- Fix: name the source and say it is pseudo-random, if that is the case.

**BB-24. "QKD" is never defined** - p. 4, `main.tex:140`; p. 6, `bb84.tex:100, 102`; p. 13, `bb84.tex:840`
- Fix: `main.tex:128`: "the BB84 quantum key distribution (QKD) protocol".

**BB-25. Chapter 1 does not say that the BB84 kit uses classical light** - p. 4, `main.tex:132-133`
- "The BB84 protocol establishes a shared secret key... It is demonstrated with the Thorlabs EDU-QCRY1 kit".
- Fix: "It is demonstrated with the Thorlabs EDU-QCRY1 kit, a classical-light analogy of the protocol, first without and then with an eavesdropper (Eve)."

**BB-26. The description of the protocol skips Bob's measurement** - p. 5, lines 15-17
- Alice encodes, then "Alice and Bob subsequently compare their basis choices". Bob's random choice and measurement are missing in between.
- Fix, before line 17: "Bob measures each state in one of the two bases, chosen at random."

**BB-27. Comparison between the two runs is only qualitative** - p. 12, line 814
- "Substantial increase". The number is easy: if both runs had the same error rate, the probability of all 8 errors falling in the Eve run is C(21,8)/C(42,8) = 0.17% (Fisher, one-sided).
- Fix: add this value in brackets.

### Low

**Content and wording**

- **BB-29. Unclear independence** - p. 6, line 63: "both bases are selected independently with equal probability" -> "Alice and Bob choose their bases independently, each with probability 1/2".
- **BB-30. Informal verb** - p. 5, line 15: "deals with the problem of establishing" -> "addresses the problem of distributing".
- **BB-31. Repeated opening** - p. 6, lines 100 and 102: "In practical QKD," / "In practical QKD systems,". Start line 102 with "Error estimation must then be followed by...".
- **BB-32. Name of the symbol** - p. 6, line 94: $\mathrm{QBER}_{\mathrm{ideal}}$ can be read as "ideal channel" (which is 0%). Better $\mathrm{QBER}_{\mathrm{IR}}$ (intercept-resend).
- **BB-34. First paragraph of 2.2.1** - p. 6, line 114: "were adjusted to approximately the same height to establish the optical path". Better: "The components were set to the same height so that the beam was parallel to the breadboard."
- **BB-35. Kit "convention"** - p. 7, line 129: transmitted = H and reflected = V is how the PBS cube works in this orientation; the *bit values* are the convention. "In the Thorlabs EDU-QCRY1 kit, the PBS transmits the horizontal ($H$) and reflects the vertical ($V$) component."
- **BB-36. "also"** - p. 7, line 144: "PBSs were also used at the receiving stations" suggests extra PBSs. These are the same two of the kit.
- **BB-37. "Optical axis"** - p. 7, lines 152, 159: write "fast axis", as in the slides (slide 9) and in the manual.
- **BB-38. Verb** - p. 7, line 182: "the PBS redirects" -> "directs"; the transmitted beam is not redirected.
- **BB-39. Electronics** - p. 8, line 186: "the electronics randomly activates one of the two detectors" -> "the electronics randomly lights the LED of one of the two sensors" (manual p. 33).
- **BB-40. Three names for the same object** - "optical detectors" (108), "optical sensors" (180, 182, 192), "detectors" (186, 192), "the detector" (289). Use "sensors" for the kit.
- **BB-41. "the detector" is singular** - p. 8, line 289: "The measurement outcome was read from the detector" -> "The outcome was given by which of the two sensors responded".
- **BB-42. Paragraph order** - p. 8, line 192: the alignment of the sensors comes after "For further details...". Move it before line 184.
- **BB-43. Section titles** - pp. 8, 10, lines 195, 545: "Alice and Bob" and "Alice and Bob with Eve" say little. Better "Key Exchange without Eve" and "Key Exchange with Eve".
- **BB-45. PBS and HWP defined several times** - PBS at lines 108, 116, 127; HWP at 108, 150 and in the title at 147. Define at line 108 only.
- **BB-49. Text repeated in 2.4** - pp. 10-11, lines 549, 560 and 652 say three times that Alice's sequence and Bob's bases were kept. Delete line 560 and shorten 652.
- **BB-50. "Not secret" repeated** - lines 451-452, 540, 837. Twice is enough (2.3.5 and the conclusions). Delete the second half of line 540.
- **BB-51. The conclusions mostly repeat 2.4.2** - pp. 12-13, lines 811-817 and 828-834 are almost the same sentences. Keep the discussion in one place and use the space for BB-04, BB-08 and BB-10.
- **BB-52. "over the same 21 sifted rounds"** - p. 13, line 828: a second transmission with the same settings, so "over the 21 repeated rounds".
- **BB-53. Chapter 1, comma** - p. 4, `main.tex:136`: "During an avalanche a Single-Photon" -> "During an avalanche, a Single-Photon".
- **BB-54. Chapter 1, wording** - p. 4, `main.tex:144`: "cesium gas" -> "cesium vapor" (title and line 128 use "vapor"); "by means of" -> "by".
- **BB-55. Chapter 1, "finite detection efficiency"** - p. 4, `main.tex:140`: clearer "a detection efficiency below 100%".
- **BB-56. Chapter 1 gives no context** - p. 4: it does not say where and when the experiments were done. The slides place the quantum communication part at INRiM.

**Equations, symbols, spacing**

- **BB-59. Extra blank lines before and after equations** - lines 132, 138, 153, 158, 162, 166-167, 371, 435, 803, 83, 88, 92, 98: they start a new paragraph and add space, for example before "where $I_0$ is...". Equations (2.1) and (2.2) are written without them, the others with them, so the spacing is not uniform. Remove the blank lines when the sentence continues.
- **BB-60. Unit spacing** - line 108: "635 nm" -> `635~nm` or `635\,nm`, so that it cannot break over two lines.
- **BB-61. One-sentence paragraphs** - whole chapter (for example lines 111-121, 205-211, 285-291, 738-742): almost every sentence is its own paragraph, so the text looks like a list. Join the sentences on the same topic.

**Layout and source**

- **BB-65. Last column out of line** - Table of the sifted bits only: with `@{}` and `\extracolsep{\fill}` the last column touches the end of the rule. Remove the final `@{}`.

- **BB-68. Header style** - Table 2.1 has bold headers, Tables 2.2-2.9 do not. Choose one.
## Checked and correct

- Tables 2.2 and 2.3: 52 rounds each; exactly 21 matching bases, in the rounds listed in Table 2.4; the sifted bits are the same for Alice and Bob in all 21.
- 21/52 = 40.4%, 0/21 = 0%, 8/21 = 38.1%.
- Tables 2.7 and 2.8: Alice's bases and bits and Bob's bases agree with Tables 2.2-2.4; Eve's rows are the same in both; 8 matching rounds (5, 19, 20, 29, 38, 39, 41, 51), all with equal bits; the highlighted columns are the right ones.
- Table 2.9: the 8 errors are in rounds 6, 12, 21, 31, 32, 44, 45, 46; the highlighted columns are the right ones.
- OTP: the key is the first 20 sifted bits; the XOR, the ciphertext and the decryption are correct.
- Theory: OTP equations, definition of |+> and |->, 50% sifting, 25% for intercept-resend, "not a universal threshold", Malus-type Eq. (2.5), HWP Eq. (2.6) (same as slide 9).
- HWP angles: "polarization rotation, not physical rotation" is correct (manual p. 12).
- Alignment procedure (laser rotation, HWP zero) agrees with the manual (Sec. 7.3).
- The text correctly says that the 21 disclosed bits are not secret, that a real protocol sacrifices only a subset, and that the kit is a classical simulation.
- Prereport: no contradiction with the report (same encoding, same 25%). It contains two things now lost: no-cloning (BB-07) and the protocol figure (BB-06). `reports/bb84.tex` is an empty file.

## Questions for the group

1. With Eve, did you send all 52 rounds or only the 21 sifted ones? (BB-13)
2. What are the three extra bits "100 / 110 / 100" in the notes? Real rounds? With which bases? (BB-14)
3. `Dati BB84.txt` contains notes about changing a bit to obtain 25% ("Truccati", "Modifichiamo il terzo bit extra"). The report does not use it, but the file is tracked in the git repository, next to the chapter. Is the repository shared with the teachers? Do you want that note there?
4. Did you test the 8 combinations of Alice's and Bob's settings before measuring, and was the sensor box in measuring mode in both runs? (BB-04)
5. How were the random numbers generated? (BB-23)
6. Was the ciphertext sent with the laser or just told to Bob? (BB-22)
7. Do you have your own photo of the set-up? (BB-06)

---

# Part 2. Experiment II: Backflash Characterization (Chapter 3)

Page numbers: "PDF 15 (p. 14)" = 15th page of the PDF, printed number 14. The chapter is on PDF 15-22 (printed 14-21).
Line numbers refer to `BackFlash/backflash.tex` unless another file is named.

## Summary

- The chapter is clear and the arithmetic is right: I recomputed the numbers from the raw histograms and get P_L = (1.130 +- 0.034)e-2, chi2/dof = 1.01.
- The formula agrees with slide 27.
- The +- 0.034 does not include the use of a 1550 nm efficiency for broadband light, and the text does not say it (BF-02).
- The origin of eta_OTDR = 0.196 +- 0.004, which gives half of the uncertainty, is never stated (BF-03).

## Findings

### High

**BF-01. (Davide) The quoted uncertainty leaves out the largest systematic effects**: PDF 20 (p. 19), PDF 22 (p. 21), `backflash.tex:210-231, 266-267`
- Now: "P_L = (1.130 +- 0.034)e-2"; "The uncertainty is dominated equally by counting statistics and by the reference-detector efficiency."
- Problem: this is true only for the two components that were included. Moving the first bin of the window changes the result by more than the total uncertainty (sum of 12 files, unweighted, so the reference is 1.136e-2):

  | Window (bins) | N_bf | P_L (e-2) | Change |
  |---|---|---|---|
  | 921-933 | 2397 | 1.221 | +7.4% |
  | **922-933 (used)** | **2231** | **1.136** | - |
  | 923-933 | 2095 | 1.067 | -6.1% |
  | 922-930 | 2168 | 1.104 | -2.8% |
  | 922-940 | 2237 | 1.139 | +0.3% |

  The end of the window does not matter, the start does. The excess under the reflection could raise the value to 2.4e-2 (Section 3.7.1).
- Fix, after Eq. (3.7): "The quoted uncertainty includes only counting statistics, eta_CH and eta_OTDR. Moving the first bin of the window by +-1 bin changes P_L by about +7% / -6%, and the backflash hidden under the reflection is not included (Section 3.7.1)." In the Conclusions write "The quoted uncertainty is dominated...".

**BF-02. The 1550 nm efficiency is used for broadband light, and this is not discussed**: PDF 15 (p. 14), PDF 21 (p. 20), `backflash.tex:36-37, 257`
- Now: P_L is "what an eavesdropper with an ideal detector (eta = 100%) at Bob's input could collect, which is the worst case for security".
- Problem: eta_OTDR and eta_CH are single numbers, but the efficiency of the reference SPAD and the transmission of the circulator depend on wavelength. Light that the circulator or the SPAD does not pass or detect well is under-counted.
  - So 1.13e-2 is an equivalent value that assumes the 1550 nm efficiencies for all the light. An ideal Eve could collect more. "Worst case" also conflicts with "lower bound" (line 239).
- Fix: change line 37 to "...the number of backflash photons that leave the DUT per detection, assuming for the whole backflash spectrum the efficiencies valid at 1550 nm", and drop "which is the worst case for security", or keep it only for the assumption eta = 100%. The size of the effect cannot be computed from our data.

**BF-03. eta_OTDR = 0.196 +- 0.004 has no source**: Table 3.1
- The text now says that the reference SPAD is not the detector of Chapter 4. The source of the value is still missing: it was probably given by the professor, but this must be confirmed.
- It gives almost all of u_B (2.04% out of 2.09%). When confirmed, write who provided it, at which wavelength, and that 0.004 is a standard uncertainty (k = 1).

### Medium

**BF-08. The reflection is not completely back to background at bin 922**: PDF 20 (p. 19), `backflash.tex:191`
- Now: "is back to the background level, so that no reflected light is counted".
- Problem: DUT OFF has 17 counts in bin 922 (sum of 12) and the background is 4.9 +- 2.2. The 12 extra counts become about 18 if scaled to the DUT-ON reflection (x 8027/5508), i.e. 0.5-0.8% of N_bf.
- Fix: "...is almost back to the background level; the residual reflected light is below 1% of N_bf."

**BF-09. The check of the 120.6 ns window compares different acquisitions**: PDF 17 (p. 16), `backflash.tex:62`
- Now: "acquiring the same 10 s ... the totals were 138 783 and 5 130, against 113 773 and 1 355".
- Problem: it was a separate acquisition, not "the same 10 s", and 113 773 / 1 355 are means of the 12 later files. The gap 138 783 - 135 500 = 3 283 is about 9 times sqrt(N) = 373, so it is not statistical. The same notebook page gives the 120.6 ns totals of that check: about 118 311 (DUT) and 1 324 (reference). With these, 118 311 + 21 800 = 140 100, only 1% from 138 783.
- Fix: replace "the same 10 s" with "a separate 10 s run" and use the notebook values. The DUT number on the 100 ps row is not fully readable: check it. Also write "dark counts (and afterpulses)".

**BF-10. eta_CH: Type A in Section 3.3, Type B in Section 3.6**: PDF 17 and 20 (p. 16, 19), `backflash.tex:124, 217`
- Problem: u(eta_CH) comes from repeated readings (s/sqrt(5)), so by the GUM it is Type A. In Section 3.6 it is called Type B because it is common to all acquisitions. "Common to all" and "Type B" are different ideas.
- Fix: rename step 3 "Common (systematic) contributions" and write "eta_CH (evaluated as Type A in Section 3.3) and eta_OTDR (Type B) are common to all acquisitions...". The number does not change.

**BF-11. The uncertainty of eta_CH includes only the reading scatter**: PDF 17 (p. 16), `backflash.tex:105, 124-129`
- Problem: the path was inserted once (five readings before, five after), so connector repeatability is not included. Neither are the wavelength of the "second laser", the linearity of the PM60, nor the polarisation dependence of the circulator. For scale: 0.1 dB of connector loss is 2.3%, five times the quoted 0.46%.
- Also, the readings are not real pairs, so the single ratios have no meaning. The result does not change: ratio of the means = 0.7339, u = 0.0029.
- Fix: give the wavelength of the second laser and add "The uncertainty includes only the repeatability of the readings, not that of the fiber connections."

**BF-12. mu "at the DUT" ignores the filter and circulator losses**: PDF 17 (p. 16), `backflash.tex:65-68`
- Problem: 5.97 nW was measured before the VOA and only the 57 dB are subtracted, so 0.093 is the value at the VOA output, an upper limit at the DUT.
- Fix: "The mean photon number per pulse after the VOA is ... ; at the DUT it is slightly lower because of the insertion loss of the filter and circulator." Change Table 3.1 too.

**BF-13. "fully explained by counting statistics" is too strong**: PDF 20 (p. 19), `backflash.tex:228`
- Problem: chi2/dof = 1.01 with 11 degrees of freedom shows consistency, not proof. Acquisitions 5-7 are all high and 8-11 all low.
- Fix: "is consistent with counting statistics".

**BF-14. The dark counts should not be in N_DUT, by our own method**: PDF 21 (p. 20), `backflash.tex:246-247`
- Now: both options are given without saying which is more consistent.
- Problem: a dark-count avalanche happens at a random time, so its backflash falls in the flat background and is subtracted. N_bf therefore contains only photon-triggered avalanches. Slide 27 says "valid detections". The effect, 2.6%, is similar to the total uncertainty (3.0%).
- Fix: keep the headline value, but add this reason and "the peak-only value, 1.16e-2, is the more consistent one", or list the 2.6% as a systematic effect.

**BF-15. Figure 3.4 shows the backflash too, but nobody says it**: PDF 19 (p. 18), `backflash.tex:150, 157-162`
- Problem: a second peak at 92.5 ns is clearly visible after the 91.9 ns peak (591 counts in bin 925). It is the backflash, because the DUT was on when connected. The reader sees an unexplained peak.
- Fix: label it in the figure and add to the caption "The smaller peak at 92.5 ns is the backflash (Section 3.4.3)."

**BF-16. The 81.9 ns peak: the condition is not explained**: PDF 18 (p. 17), `backflash.tex:98, 150`
- Problem: the lab log says this reflection appears with the DUT disconnected (fiber end in air), and the 91.9 ns one with the DUT connected. That is why Figure 3.3 has no peak at 81.9 ns. The report only says "input connector of the DUT", so the reader wonders where it went.
- Fix: "...at 81.9 ns (open fiber end at the DUT input, with the DUT disconnected) and at 91.9 ns (DUT connected). The first is absent in the other measurements, where the DUT is always connected."

**BF-17. Same symbol for two quantities; symbols not defined**: PDF 18 (p. 17), `backflash.tex:146, 150-153`
- Delta t is the bin width in 3.4.1 and the delay between reflections in 3.4.2. In Eq. (3.4) n is not defined and 1.468 has no source; it must be the *group* index. In Eq. (3.2) P, A, h, c and lambda are not defined.
- Fix: call the bin width t_bin; add "n = 1.468 is the group index of the fiber at 1550 nm" (Corning gives 1.4682 for SMF-28 Ultra).

**BF-18. The temporal profile of the backflash is not reported**: PDF 19 (p. 18), `backflash.tex:164-166`
- Problem: slide 26 is about the temporal profile, and the report itself says the profile identifies the detector (line 253), but gives no width.
- Fix: add "The backflash peak has a FWHM of about 0.5 ns, against about 0.2 ns for the reflection" (my values: 0.53 and 0.23 ns, not corrected for the detector jitter, about 150 ps on slide 25).

**BF-23. "Backflash hidden under the reflection" does not give a conclusion**: PDF 20-21 (p. 19-20), `backflash.tex:239-244`
- Problem: the paragraph gives 2.4e-2, then the drift, then 44 +- 26 counts, but never turns the last number into P_L. The final sentence on the reflectivity is not connected to the rest.
- Fix: add "Using the first DUT-OFF acquisition as reference, the excess would raise P_L to about 1.40e-2" ((2231 + 12 x 44) / 2231 x 1.13e-2).

### Low

**BF-24. "within 2%"**: PDF 18 (p. 17), line 145. 0.415 is the DUT-ON value; OFF is 0.407 and isolator 0.424, so OFF and isolator differ by 4%. Write "0.415 (ON), 0.407 (OFF) and 0.42 +- 0.02 (isolator), compatible with each other".

**BF-25. "≈ 7%"**: PDF 20 (p. 19), line 214. The 12 values go from 7.1% to 7.9%. Write "7-8%".

**BF-26. "≈410 in the last ones"**: PDF 21 (p. 20), line 241. The last three are 414, 429, 403 (mean 415). Write "≈415".

**BF-27. 91.8 ns or 91.9 ns**: lines 149-155, 169. The same reflection is at 91.8 ns in one place and 91.9 ns in another. Both are right (one bin of difference between two acquisitions), but say so, or write "91.8-91.9 ns".

**BF-28. "It comes from the same place as the chip reflection"**: PDF 19 (p. 18), line 166. Timing alone does not prove this: 0.7 ns could also be about 7 cm of fiber. The proof is that the peak disappears with the DUT off. Write "Since it appears only when the DUT is biased, it is the light emitted by the avalanche."

**BF-29. "blocks all the light"**: PDF 17 (p. 16), line 96. An isolator attenuates. Write "strongly attenuates the light travelling back".

**BF-30. "one backflash photon every 88 avalanches" and "one click every 88 pulses"**: lines 203, 232. The equal numbers are a coincidence (1/0.0113 = 88.5 and 1e7/113 773 = 87.9), but they look like a mistake. Use "about 1.1 backflash photons every 100 avalanches" at line 232.

**BF-31. "the probability that..." and "the number of..."**: lines 31, 37. P_L has two definitions. They are equal only when P_L << 1. Add "(for P_L << 1)".

**BF-32. Three names for one detector**: lines 21, 36, 51. "Reference SPAD", "Output" and the subscript "OTDR". Use "reference SPAD" in the text, delete "(``Output'')" (it is only a folder name), and say once that OTDR in the subscript means the reference SPAD.

**BF-35. DUT meaning**: line 21 has "Detector Under Test", `SPAD/spad.tex:56` has "Device Under Test". Choose one.

**BF-36. Subscripts**: lines 83, 146, 185-190. $t_{acq}$, $n_{win}$, $n_{bg}$, $N_{raw}$, $N_{bg}$ are italic, while $N_{\mathrm{bf}}$, $N_{\mathrm{DUT}}$ are upright. Use `\mathrm{}` everywhere; also $u_{tot}$ in the caption at line 224.

**BF-40. Figure 3.6 caption does not explain the error bars**: line 198. Add "error bars: sqrt(ON + OFF)".

**BF-41. Acquisition time of Figure 3.4 missing**: lines 98, 157-162. The background is 10.9 counts per bin, so with 0.0415 counts/s per bin it lasted about 260 s, not 10 s. Give the time if known, or "about 4 minutes".

**BF-43. Figure 3.1 quality**: PDF 15 (p. 14), line 16. A tilted screenshot with a grey background and dashed borders of the slide. Crop it or redraw it. The size (0.6) is fine.

**BF-47. Conclusions repeat the isolator result**: lines 264, 268. "removed by an isolator" and "with the isolator the backflash peak disappears". Delete the second.

**BF-48. Analysis code not included or mentioned**: Chapter 4 has its script and raw data in the appendix, Chapter 3 has nothing. Add the scripts to the appendix or one sentence on how the analysis was done (Python).

## Checked and correct

- N_bf = 2231 +- 48; per acquisition 166.8-206.0, mean 185.9. N_DUT = 1 365 278; mean 113 773.
- eta_CH = 0.7339 +- 0.0034, 1.34 dB; the five ratios in Table 3.2.
- Weighted mean 1.1304e-2, u_A = 0.0243e-2, u_B = 0.0236e-2 (2.09%), total 0.034e-2, chi2/dof = 1.01. Independent check: s/sqrt(12) = 0.0248e-2. The simple mean and the pooled value are both 1.136e-2, 0.2 sigma away.
- Background 0.415 counts/bin = 415 counts/s. The isolator file has 498 counts, about 501 expected from background only: no peak left.
- Reflection counts 8027 (ON) and 5508 (OFF); ranges 615-698 and 625 to about 410; excess 44 +- 26; upper bound 2.41e-2.
- DUT counts outside the peak 2.6%, 2.5 kcounts/s; peak-only P_L 1.16e-2.
- mu = 0.093 from 5.97 nW and 57 dB. Eq. (3.4) gives 9.79 ns. Isolator shift 10.6 ns, one way, gives 2.17 m.
- The formula for P_L agrees with slide 27.
- Dead time of the reference SPAD: negligible. At about 500 counts/s even 10 us would lose 0.5% (10 us is an example, the real setting is not known). Afterpulses of the reference that fall outside the window do not enter N_bf.
- The laser drift (N_DUT falls by 1.8% over the 12 files) cancels in P_L.

## Questions for the group

1. Who gave eta_OTDR = 0.196 +- 0.004? At which wavelength, and is it k = 1?
2. Which wavelength did the "second laser" for eta_CH have, and was the path measured in the direction DUT to reference?
3. Efficiency, bias, dead time and temperature settings of the two SPADs? The notebook says "DUT 80% efficiency", but the data give about 12% (0.0111 clicks per pulse / 0.093 photons). It is good that the report does not quote 80%.
4. Was anything touched between the DUT-ON and DUT-OFF series, and how long after switching off did the OFF series start?
5. How long was the acquisition of Figure 3.4, and was the DUT on all the time?
6. Can you read the DUT total on the "100 ps" row of the notebook (118 31?)?

**Hypothesis, to discuss (not for the report as it is):** the ratio backflash/reflection is 0.29 in the Figure 3.4 file and 0.28 in the 12 DUT-ON files. Two separate acquisitions with the DUT on agree, while the reflection drifts only in the OFF series. This suggests that the reflection changes after the DUT is switched off. Our data do not show the cause.

---

# Part 3. Experiment III, SPAD Characterization (Chapter 4) and Appendix A

Page numbers are the ones printed on the page. The chapter is p. 22 to p. 32, the appendix p. 49 to p. 54, the bibliography p. 55.
Line numbers refer to `snap/report_v2/SPAD/spad.tex` ("spad") and `spad_appendix.tex` ("app").

## Summary

The arithmetic is right: I recomputed every table from `Data_file.xlsx` and all values agree. The weak part is what is assumed about the attenuation, and how the bad fit is explained.

1. **Your own beam-splitter readings give 23.1 dB, not 20 dB** (SP-01). With 23.1 dB, eta_0 would be about 34.5% instead of 16.7%. The data cannot say which is right, but the report must discuss it.
2. **The 2% uncertainty on tau is not believable** (SP-02). It equals 0.09 dB, while the chain is made of nominal values. So "16.7 +- 0.7 %" is too optimistic.
3. **The new chi-squared paragraph blames the VOA without evidence** (SP-03), and the scaling used is not "conservative" (SP-04). The other standard treatment gives D_t = (6.5 +- 4.3) us instead of (10 +- 3) us.
4. **Dead time is called negligible at 38 dB, but the fit gives a 13.5% loss there** (SP-05).

## Findings

### High

- **SP-01. Beam splitter: measured 23.1 dB, used 20 dB**: p. 25, p. 26, `spad:113, 127, 152`; `app:119-120`
  - Now: "The two fibers gave 13.17 nW and 2.714 uW, so we conclude that the second output was the one with the 99%". Later: "Beam splitter 1% output: 20 dB".
  - Problem: 10 log10(2.714e-6 / 13.17e-9) = **23.14 dB**. The weak output carries 13.17e-3/(2.714 + 0.01317) = **0.48%** of the light, not 1%. For a true 99:1 splitter with 2.714 uW on one arm, the other arm should give 2.714/99 = 27.4 nW, about twice the value written.
  - Is it a real inconsistency? Yes, between two numbers in the report. It is not a misunderstanding of the setup: tau is defined relative to the power-meter arm, so the ratio of these two readings is exactly the quantity needed. Three explanations are possible, and the files do not let me choose:
    (a) the 1% arm really has 3.1 dB more loss (real ratio, or a lossy fiber or connector that stayed in place): then 23.14 dB is right;
    (b) the 13.17 nW reading was low only during that check (bad mating, power drift): then 20 dB may be right;
    (c) 13.17 nW is a copying error.
  - Effect: eta scales as 1/tau, so 3.14 dB multiplies every efficiency by 2.06. D_t = -m/eta_0 does not change.

    | Fixed attenuation assumed | A_fix | eta_0 |
    |---|---|---|
    | Report: 25 + 20 + 1.5 | 46.50 dB | 16.7% |
    | Measured splitter, same connectors: 25 + 23.14 + 1.5 | 49.64 dB | 34.5% |
    | Measured splitter, no connector loss: 25 + 23.14 | 48.14 dB | 24.4% |

    The second value is above the 10-30% range on the slides. That is a hint against it, not a proof.
  - Fix: check the notebook. If 13.17 nW is confirmed, either use the measured ratio or keep 20 dB and say why. In both cases add, for example: "The measured ratio of the two outputs corresponds to 23.1 dB, 3.1 dB more than the nominal 20 dB. Using it instead of the nominal value would change eta_0 from 16.7% to 34.5%."

- **SP-02. u(tau) = 2% is much too small**: p. 28 Table 4.1, `spad:224, 265`; `app:121-122`
  - Now: "2.0% (relative)", source "Laboratory estimate".
  - Problem: 2% is only 0.086 dB on a total of 84.5 to 99.5 dB. In relative terms 0.2 dB = 4.7%, 0.5 dB = 12%, 1 dB = 26%. The chain contains:
    - the splitter, with a 3.1 dB open question (SP-01);
    - two 25 dB attenuators, of which one enters tau, taken as nominal;
    - three connectors at a "nominal" 0.5 dB each. A TODO at `spad:120` says this value was assigned "arbitrariamente";
    - the VOA, for which no insertion loss is mentioned. A datasheet I found in search (Agilent 81577A, 0-60 dB range) lists about 0.7-1.0 dB insertion loss, separate from the set attenuation. If yours has 1 dB that is not in the display, eta_0 goes from 16.7% to 21.1%.
  - Your own data also contradict 2%: the scatter of the six points around the line needs about 4.7% per point (SP-04).
  - Fix: build u(tau) from its parts (splitter, attenuator, each connector, VOA setting, VOA insertion loss) with the source of each. If this cannot be done, state clearly: "The quoted uncertainty does not include the tolerance of the nominal attenuation values, which is expected to dominate." The conclusions already suggest calibrating the chain; connect the two.

- **SP-03. The excess scatter is attributed to the VOA without support**: p. 32, `spad:434`
  - Now: "We therefore deduced that an additional Type-A uncertainty component associated with the VOA is present."
  - Problem: chi2_red = 22.8 (chi2 = 91.0, 4 degrees of freedom, p about 8e-19) shows only that the points scatter more than u_A. It does not say why. Nothing in the data isolates the VOA. Other candidates are also not excluded: repeatability of the power reading or of the coupling between sets, slow drift, polarization, background change between sets, or a wrong model.
  - The needed VOA errors would be -0.42 dB (47 dB point), -0.20 dB (50 dB), +0.14 dB (44 dB), +0.10 dB (41 dB). Two benchtop VOA datasheets seen in search quote +-0.1 dB accuracy, another VOA +-0.5 dB. So the VOA is possible but not demonstrated.
  - "Type-A" is also the wrong word. Type A means evaluated from repeated readings; the VOA setting was never repeated. The slides (page 39) list the VOA transmittance as a **Type-B** variable, and so does your Table 4.1.
  - Fix: "This shows that point-to-point fluctuations larger than u_A are present. Our data do not allow us to identify their origin; a possible contribution is the setting accuracy of the VOA, which was changed between the sets and was not calibrated."

- **SP-04. Multiplying by chi2_red is not the "conservative" choice, and the result depends on one point**: p. 32, `spad:434`; Table 4.4; `app:260-262`
  - Now: "a conservative approach was adopted in the code: whenever chi2_red > 1, the fit covariance matrix ... is multiplied by chi2_red".
  - Problem: this is the Birge-ratio method. It is a standard method and the numbers are computed correctly, but it assumes that all error bars are too small **by the same factor**. The relative weights stay the same, so the 38 dB point (u_A = 0.0005) still dominates. If instead each point has an extra fluctuation of similar size, as the VOA explanation implies, the term must be **added** to each error bar. I did both:

    | Treatment | eta_0 (fit part only) | m [1e-6 s] | D_t [us] |
    |---|---|---|---|
    | Report (scale by 4.8) | 0.167 +- 0.005 | -1.7 +- 0.5 | 10.4 +- 2.6 |
    | Added 4.7% per point, so that chi2_red = 1 | 0.161 +- 0.005 | -1.0 +- 0.7 | 6.5 +- 4.3 |
    | Report method without the 38 dB point | 0.159 | positive slope | -1.4 (not physical) |

    With the additive model the slope is only 1.5 standard uncertainties from zero. So eta_0 is stable (16-17%), but the dead time is weakly determined.
  - Fix: remove "conservative"; write "Birge-ratio scaling" and cite it; add one sentence saying that D_t is determined almost only by the 38 dB point, and give the alternative result.

- **SP-05. "Dead-time effects negligible" at 38 dB contradicts the result**: p. 27 `spad:175`; p. 30 `spad:422`; also p. 25 `spad:136`
  - Now: "even though this was slightly over our 10 kcps limit, dead-time effects were still considered negligible. At 35 dB ... started to be no longer negligible."
  - Problem: with your D_t = 10.4 us and N/t = 13001 Hz, D_t N/t = **13.5%**. That is about three times the total uncertainty of that point, and it is the reason for the slope. At the chosen limit of 10 kcps it is already 10%. If it were negligible, D_t could not be measured. The slides (page 41) ask for a linear fit at count rates negligible with respect to 1/D_t.
  - Fix: "The set at 38 dB (13 kcps) was the last one used. There N/t is about 13% of 1/D_t, so the dead-time loss is small but measurable, and this is what allows the fit to determine D_t. The point at 35 dB (22.9 kcps, about 24% of 1/D_t) was not included." Also explain why it was excluded: see SP-14.

- **SP-06. The 58% probability does not describe the efficiency loss**: p. 30, `spad:422-423`
  - Now: "At 53 dB this probability is about 3%, whereas at 38 dB it is about 58%".
  - The arithmetic is right (mu = 0.877 at 38 dB, 1 - e^-mu = 0.584; 2.7% at 53 dB). But the text uses it to explain the efficiency drop, which is only 13.5%. The reader sees 58% and 14% and cannot connect them. What matters is the fraction of time the detector is blind, D_t N/t = 1.3% at 53 dB and 13.5% at 38 dB.
  - Fix: replace the Poisson argument with: "The detector is blind for a fraction D_t N/t of the time: about 1% at 53 dB and about 13% at 38 dB. The photons arriving in these intervals are lost, and the efficiency decreases by the same fraction, as in Eq. (4.2)."

- **SP-07. "Decreasing as the count rate increases" is not what Table 4.2 shows**: p. 30, `spad:420`; p. 32 `spad:445`
  - Now: efficiency "lies in the range between 14.4% (38 dB) and 16.6% (44 dB), decreasing as the count rate increases"; conclusions: "The measurements also confirmed the progressive decrease in detection efficiency".
  - Problem: in order of count rate the values are 0.163, 0.157, 0.149, **0.166**, 0.159, 0.144. The maximum is the fourth point. The jump 47 to 44 dB is the largest feature in the plot: the net counts grow by 2.29 instead of the expected 2.00. The 47 dB point is 9.2% below the line (7.2 u_A, and 3.1 total uncertainties). The text never mentions it.
  - Fix: "The fitted line decreases with the count rate, but the individual points do not decrease monotonically: the 47 dB point lies 9% below the line and the 44 dB point 3% above it." In the conclusions: "are compatible with a decrease".

### Medium

- **SP-09. The SPAD is not identified**: p. 24, `spad:109-111`
  - Now: "It was a multi-channel single photon avalanche diode." Material, manufacturer, model, operating mode, temperature, efficiency setting and dead-time setting are missing. The TODO at line 110 relies on "Gemini".
  - Why it matters: Eq. (4.2) with a continuous laser assumes free-running operation. "Expected performance of the device" (`spad:445`) cannot be checked without a specification. For example, the ID Quantique ID230 page lists efficiency adjustable from 0 to 25% and dead time from 2 to 100 us; on such a device D_t is a setting, and the fit should be compared with it.
  - Chapter 3 says its detectors are free-running InGaAs/InP SPADs by ID Quantique. Do not copy this unless you know the device is the same.
  - "Multi-channel" may describe the module or the time tagger, not the diode. Check.

- **SP-10. Connector count and Figure 4.3 do not agree**: p. 26, `spad:147, 153`
  - Now: "Fibers x4: 0.5 dB x (4-1)", subtracting "one fixed attenuator and one optical fiber".
  - Figure 4.3 shows five links on the DUT line: laser-attenuator, attenuator-splitter, splitter-attenuator, attenuator-VOA, VOA-DUT. Two are before the splitter.
  - The power-meter arm also has its own connection. If it has the same loss, it cancels one connector of the DUT arm, giving 1.0 dB instead of 1.5 dB and eta_0 = 14.9% instead of 16.7%.
  - Fix: list the connections one by one, for both arms, and say which cancel. A TODO "ricontrollare" is still on this line.

- **SP-11. `analysis.py` is not the script of the appendix**: `SPAD_characterization/analysis.py`
  - It has `u_C = 0.0017` (line 38), ten times smaller than the 0.017 of the report and of the appendix, and gives u_tot(eta_0) = 0.0063 instead of 0.0069.
  - Fix: correct `analysis.py`, or replace it with the script of the appendix.

- **SP-12. "Type B" is used as if it meant "systematic"**: p. 29, `spad:295`
  - Now: "Type-B uncertainties are common to all measurements and do not scale statistically".
  - The GUM (0.7) and NIST TN 1297 (section 2) say there is not always a simple correspondence between A/B and random/systematic. A and B describe how the uncertainty is evaluated.
  - Two concrete problems here: (i) the VOA part of tau changes with every setting, so it is **not** common to all points; (ii) N_env is Type A but is the same number subtracted from all six points, so it **is** common. At 53 dB it is the largest contribution (2.9e-3 against 2.8e-3 from N).
  - Effect of (ii): small. A fit with this correlation gives eta_0 = 0.169 and D_t = 10.9 us.
  - Fix: "Contributions that are common to all points (lambda, t, C and the fixed part of tau) are not included in the fit, because they shift all efficiencies by the same factor. The correlation due to the common background N_env was neglected; its effect on eta_0 is about 1%."

- **SP-13. Validity of Eq. (4.2)**: p. 24, `spad:82-92`; p. 29, `spad:279`
  - Now: "If the **incident** photon rate is significantly lower than the maximum detection rate (N/t << 1/D_t)". N/t is the **detected** rate, not the incident one. At 38 dB they differ by a factor 6.5 (13.0 kcps against 84.6 k photons/s).
  - For an ideal non-paralyzable detector, true rate = N/(1 - N D_t), so eta = eta_0 (1 - D_t N/t) is exact in the detected rate; the approximation is needed only when writing it with the incident rate. The slides give the condition N/t << 1/D_t, so keep it, but correct "incident".
  - Fix: "If the detected count rate is much lower than the maximum rate (N/t << 1/D_t), the efficiency follows Eq. (4.2)." Add that afterpulsing is neglected.

- **SP-14. The 35 dB point**: p. 27, `spad:175`
  - The rate 22929 cps is given, but the power is not, and the point is neither in Table A.2 nor in the plot. The appendix says it reports "all raw experimental measurements".
  - With the power of the 38 dB set (3.06 uW), I estimate eta = 0.131; your line predicts 0.128. This is a possible extra check, only if the power was recorded.
  - Fix: say it was a single test reading, not a full set, if that is the case.

- **SP-15. Readings inside a set are not independent**: p. 28, `spad:235-246, 254`
  - Eq. (4.5) assumes independent readings. The power has a clear trend inside some sets: correlation with run number -0.92 (53 dB), -0.77 (50 dB), -0.85 (47 dB). So s/sqrt(n) is not a proper uncertainty for P. Also "the input variables are mutually independent" is not proven: N and P follow the same laser.
  - You triggered N and P together for this reason, but the analysis averages them separately. Computing eta for each run and then averaging uses the synchronization. I did it: the six efficiencies are unchanged to three decimals, so the effect on the result is negligible.
  - Fix: one sentence stating this check, or change the method.

- **SP-16. D_t: say why Type B is ignored**: p. 30, `spad:319`
  - Now: "only the Type-A components were considered", with no reason. The reason is good: common factors in tau, C and lambda multiply m and eta_0 equally and cancel in D_t = -m/eta_0.
  - Fix: add that sentence. It also shows that D_t does not depend on SP-01.

- **SP-17. Wrong reason for the importance of efficiency in QKD**: p. 23, `spad:44`
  - Now: "because they need the information to be always transmitted correctly".
  - A lost photon is not an error; it is discarded in sifting. Efficiency affects the key rate, and the maximum distance together with dark counts.
  - Fix: "The detection efficiency directly affects the key rate and, together with the dark counts, the maximum distance of a QKD link." Add a citation (e.g. `gisin2002`, already in the .bib; I did not open it to verify the passage).

- **SP-18. Quenching is not needed "for this reason"**: p. 22/23, `spad:30-31`
  - Now: the device cannot count simultaneous photons. "For this reason, a quenching circuit ... is necessary". The second sentence does not follow from the first. Quenching is needed because the avalanche is self-sustaining.
  - Fix: "Since the avalanche is self-sustaining, a quenching circuit ... is necessary to stop it". Note that "Geiger Mode" is listed among the non-ideal properties, but it is the working principle.

- **SP-19. Physical Validity section is too general**: p. 32, `spad:439`
  - "typical range for a SPAD operating at 1550 nm": write InGaAs/InP SPAD if confirmed, and cite (slides page 22: 10-30%).
  - "Indeed, this efficiency range avoids an excessive number of dark counts (caused by thermal noise)": unclear. Efficiency grows with the excess bias, and so do the dark counts. The slides also list tunneling and defects as causes.
  - Fix: "A higher excess bias increases the efficiency but also the dark count rate, so the efficiency is usually limited to this range."
  - The measured background (793 cps) is a characteristic of the detector and is never compared with anything. The slides give 10^1-10^5 Hz in free-running mode. Add one sentence.

- **SP-20. Clicks are treated as photons in the attenuation estimate**: p. 25, `spad:134-141`
  - Eq. (4.3) converts 10 k **clicks**/s to power. With an efficiency of about 16%, 10 k clicks/s need about 60 k photons/s, i.e. about 8 fW and 111 dB, not 1 fW and 120 dB.
  - The sentence "in order to detect all of the photons they should be spaced exactly 10 us" should be "at least 10 us". Also, the detector never detects all of them, since eta < 1.
  - Fix: say it is an upper estimate that assumes 100% efficiency.

- **SP-21. Background: dark counts or environment?**: p. 26 `spad:169`; Table A.3
  - With the laser off you measure dark counts **plus** stray light. The text calls the result "dark counts", the symbol says "env". Use "background counts".
  - "around 750-800": the real range is 761-834, mean 792.8. Write "about 790 (range 761-834)".

- **SP-22. Starting-point numbers do not match the data**: p. 26, `spad:172`
  - The text gives 1.1 kcps and about 300 cps net at 53 dB. The recorded set has 1215 and 422 cps net. For 50 dB: 700 in the text, 773 in the data.
  - "more than two orders of magnitude below the 100 kcps limit" is true for the net rate, but dead time depends on the total rate: 100000/1215 = 82, less than two orders.
  - Fix: "preliminary readings gave...", then quote the recorded values.

- **SP-23. Sources of the Type-B values**: p. 28, `spad:209`, Table 4.1
  - "the graphical user interface, which typically introduces an uncertainty of 1 ms": no source; elsewhere it is called "conservative" (`spad:166`). Use one description: an assumption.
  - The manual (3.4% at k = 2), the laser specification (0.1 nm), and the 34 ps and 100 ps values need instrument models and citations.
  - 34 ps: the Swabian page lists 34 ps as the typical **RMS jitter** of the Time Tagger 20 (digital resolution 1 ps). If this was your instrument, "nominal resolution" is wrong at `spad:118` and `spad:209`.

- **SP-24. The chi-squared paragraph is hard to read**: p. 32, `spad:432-434`
  - It is one 15-line block, starts from two lines of Python, and explains basic statistics at length. The code belongs in the appendix.
  - Its position is also late: the scaling already affects Table 4.4 and Figure 4.4.
  - Suggested replacement (after SP-03 and SP-04): "The fit gives chi2_red = 22.8 with 4 degrees of freedom, while a value near 1 is expected if u_A describes all the fluctuations. The points therefore scatter around the line more than their Type-A uncertainties. For this reason the uncertainties of the fit parameters were multiplied by sqrt(chi2_red) = 4.8 (Birge ratio). The origin of this additional scatter cannot be identified from our data."
  - What is correct in the present text: 22.8, 4.8, 4 degrees of freedom, "only the 53 dB bar crosses the line" (0.64 u_A), "38 dB just outside" (1.13 u_A), others far (2.7, 7.2, 4.0, 3.7 u_A).

- **SP-25. Missing discussion of the quality of the total uncertainty**: p. 32, `spad:443-445`
  - "both in good agreement with the expected performance of the device": the expected performance is never given for eta_0, and D_t is only "on the order of 10 us". Write "compatible with the nominal dead time of about 10 us and with the 10-30% range typical of these detectors".
  - "ultimately limited by Type-B contributions": for eta_0, the fit part (0.0054) is **larger** than the Type-B part (0.0044), because of the excess scatter. The conclusion holds only for a single point.

- **SP-26. The efficiency may depend on N_env = 790 being correct**: p. 27, `spad:183`
  - The TODO says to check the notebook: 790 gives 0.146, 700 gives 0.155. I confirm both numbers. Table A.3 run 1 has 790, so the text is consistent with the data. If the notebook says 700, the text describes a calculation that was not the one made in the lab.

### Low

- **SP-32. Order of the tables**: `spad:345` cites Table 4.4, then 4.2, then 4.3. Order the tables as cited. Figure 4.4 and Tables 4.3 and 4.4 are on p. 31, after the text that discusses them (p. 30).
- **SP-36. Table 4.4**: add chi2_red and the A and B parts of eta_0 (0.005 and 0.004).

- **SP-38. Units for the count rate**: Hz (`spad:361, 420`, plot), cps (`spad:172, 175`) and kcps (`spad:111, 134, 136, 172, 175`). Choose one; cps is clearer for random events.
- **SP-41. chi-squared symbol**: `\chi_{red}^2` in italics at `spad:308`, `\chi^2_{\text{red}}` elsewhere.
- **SP-42. Different names for total uncertainty**: u_c in Eq. (4.6), u_tot in Eqs. (4.10) and (4.14). The GUM term is "combined standard uncertainty", u_c.
- **SP-43. "confidence level of 68.3%"**: `spad:204`. With n = 10 (9 degrees of freedom), and 4 in the fit, k = 1 covers a little less than 68.3%. Add "approximately".
- **SP-44. u_B,max is not the largest value for eta_0**: `spad:305`. Since eta_0 = 0.1674 is above all points, its own Type-B part is 0.0044, slightly more than 0.00435. No visible effect, but "conservative" is not exact. Simpler: use the relative 2.6% everywhere.
- **SP-45. "about 30 times"**: `spad:428`. 15 dB is a factor 31.6; write "about 32 times".
- **SP-46. ODR text**: `spad:288-289`. "sum of squared orthogonal distances" is right only for equal weights; with Eq. (4.12) it is "weighted". Also say that u(R_i) has a negligible effect: a weighted fit in y only gives the same eta_0 and D_t (0.1674, 10.4 us). N appears in both x and y, so their errors are not independent; also negligible here.
- **SP-47. `scipy.odr` is deprecated**: the SciPy page says it will be removed in 1.19.0. `requirements.txt` has 1.18.1. Add the version used.
- **SP-50. SPAD defined twice** in 10 lines, with two spellings: "Single-Photon Avalanche Diode" (`spad:6`), "Single Photon Avalanche Diode" (`spad:10`), "single photon avalanche diode" (`spad:111`). Also repeated in Chapter 1. Similarly "single-photon detector" / "single photon detector" (`spad:112`).
- **SP-51. DUT used before it is defined**: `spad:47` uses it, `spad:56` defines it. BS is used at `spad:127` without definition.
- **SP-52. Section titles**: "Theoretical Concept" and the method are inside "Introduction"; make a separate section "Theory". "Setup" (4.2.2) inside "Experimental Setup"; use "Beam-Splitter Check and Attenuation". "Results Analysis" / "Results": use "Results and Discussion". "Experimental Measurements" is used for both 4.3.3 and A.1.
- **SP-53. Order**: Section 4.4.1 defines Type A then Type B, but treats Type B first.
- **SP-54. Informal or wrong English**:
  - `spad:39` "It represents the" -> "The"
  - `spad:58` "number of clicks of the detected photons" -> "number of clicks"
  - `spad:92` "non-paralyzable dead-time considerations" -> "for a non-paralyzable detector"
  - `spad:95` "The experimental setup used to perform the experiment" -> "The setup"; "some fixed attenuations" -> "attenuators"
  - `spad:113` "channeling the two parts one to" -> "sending one part to"
  - `spad:114` "This was the power meter used as a reference" adds nothing; give the model
  - `spad:118` "amount of clicks" -> "number of clicks"; "communicate with a software" -> "with the software"; the tagger reads the electrical pulse of the detector module, not "the macroscopic current"
  - `spad:125` "an additional one of 20dB" -> "20 dB of additional attenuation"
  - `spad:145` "so that both branches get the effect" -> "so that it acts on both branches"
- **SP-55. Tense**: the introduction uses future ("we will focus"), theory uses past ("we used"), setup mixes both. Use past for what was done, present for theory.
- **SP-56. Data Verification list**: p. 27, `spad:178-190`. Ten bullets for one check, about a third of a page. Reduce to one sentence with the inputs that differ from Table 4.1.
- **SP-59. Listings split across pages**: A.1 (p. 49/51), A.4 (p. 51/52), A.5 (p. 52/53), A.7 (p. 53/54). Better: keep the analysis part, remove the plotting listing A.7 (about 90 lines), and link the repository.
- **SP-60. Appendix code**: `u_eta0_B = uB_biggest` is described as conservative, see SP-44; comment "P saved in [uW]" although the array is already in W.
- **SP-61. Table A.3**: P_env is negative (-0.011 nW). Add that it is the zero offset of the power meter, if so. Its effect is nil (P is about 3 uW). "Dark counts" in the caption: see SP-21.
- **SP-64. "whereas the number of photons is not"**: `spad:47`. The meaning is not clear and there is no source. Suggest: "Optical power is used as the reference because it can be traced to the SI through calibrated detectors", with `lopez2020`.
- **SP-65. Em dashes** without spaces are used often (`spad:166, 172, 429, 433`). Check consistency with the other chapters.

## Checked and correct

- All raw data in Tables A.1-A.3 match `Data_file.xlsx`; all means and standard uncertainties are right.
- Efficiencies: 0.1627, 0.1574, 0.1485, 0.1657, 0.1588, 0.1443. All values in Tables 4.2 and 4.3 are right after rounding, and the variance percentages too.
- Fit: m = (-1.735 +- 0.485)e-6 s; eta_0 = 0.1674 +- 0.0054 (A) +- 0.0044 (B) = +- 0.0069; D_t = (10.36 +- 2.59) us; chi2_red = 22.76, square root 4.77. Same with my own script and with the appendix code.
- Slope m = -eta_0 D_t, the derivatives of eta and D_t, the covariance term and its sign.
- The code rescales the covariance once, not twice: `cov_beta` is unscaled in SciPy.
- u(C) = 3.4%/2 = 1.7%; tau from 1.122e-10 to 3.548e-9; relative uncertainty of lambda 0.0065%.
- Eq. (4.1) and Eq. (4.2) are the same as slides 39 and 41; the Type-A/Type-B list is the same as slide 39.
- 1.282e-15 W for 10 k photons/s; 119 dB from 1 mW; 72 dB and 132 dB totals; eta = 0.146 in the quick check.
- The spread of the counts is compatible with Poisson statistics in all sets (lowest p-value 0.06, at 41 dB).
- mu and the probabilities 3% and 58% as numbers (the problem is their use, SP-06).

## Questions for the group

1. Does the notebook really say 13.17 nW? Which fibers and connectors were used for that check, and did they stay in place?
2. Which SPAD was it (model, free-running or gated, efficiency setting, dead-time setting)?
3. Where does 2% on tau come from? Who gave 0.5 dB per connector?
4. Which VOA was it? Does its display include the insertion loss? What accuracy does the manual give?
5. How many connections were on each arm?
6. Was the background measured only once, before the runs? At what time was each set taken?
7. Was the power recorded at 35 dB? How many readings were taken?
8. Is N_env in the quick check 790 or 700 in the notebook?
9. Which time tagger and power meter were used? Is "34 ps" from the datasheet?

**Hypothesis, to discuss (not for the report as it is):** the points at 53, 50 and 47 dB go down regularly, then the efficiency jumps by about 11% at 44 dB. This could come from the VOA changing an internal step between 47 and 44 dB. Nothing in the files proves it. It can be tested by measuring the VOA with the power meter at the same settings.

---

# Part 4. Experiment IV: Cesium Vapor Spectroscopy (Chapter 5)

Page numbers are the **printed** ones (33-48). The PDF page is one more (34-49), because the title page is not counted. `tex` = `spectroscopy/spectroscopy_full.tex`.

## Summary
- The chapter is solid: I re-ran the script on the raw data and all the tables reproduce (differences of at most 1 in the last digit). The density formula and the line strengths are correct.
- Points to correct: values attributed to Steck "Revision 2.3.4" come from revision 1.6 (CS-01); I_sat is for pi-polarized light, not isotropic (CS-02); the measured dips are 22-24 MHz away from the references at 23 °C, while the text says they "align accurately" (CS-03).
- The quoted uncertainties are only statistical, and far too small compared with the visible systematic effects.
- The remarks on the approach approved by the professor are in a separate section (CS-46 to CS-51).

## Findings

### High

**CS-01. Constants are not those of the cited Steck revision**: p. 40, 42, 45; `tex:449, 508, 602`; `references.bib:6`
- Now: Gamma/2pi = 4.5612 MHz [7]; splitting (1.167680 ± 0.000078) GHz; [7] = "Revision 2.3.4, 8 August 2025".
- Problem: I opened both versions. Revision 2.3.4 gives **4.575(12) MHz** and **1167.680(30) MHz**. The report's numbers, 4.5612(57) MHz and 1167.680(78) MHz, are in **revision 1.6 (14 October 2003)**, the one cited by the course handout. Fig. 5.1 is also the old figure (it shows "(78)").
- Fix, option A (simple, no number changes): in the .bib write `note = {Revision 1.6, 14 October 2003}`, `year = {2003}`, URL `https://steck.us/alkalidata/cesiumnumbers.1.6.pdf`. Option B: keep 2.3.4, use 4.575 and 0.000030, and redo the densities. The effect is small: n scales as 1/Gamma, so n changes by 4.5612/4.575 - 1 = -0.3%.

**CS-02. I_sat is not for isotropic light**: p. 46; `tex:663`
- Now: "I_sat ≈ 2.5 mW/cm2 for isotropic light on the 133Cs D1 line [7]".
- Problem: Steck lists this D1 value as "Effective **Far-Detuned** ... (D1 line, **pi-polarized** light)": 2.4981(22) in rev. 1.6 and 2.5055(65) in rev. 2.3.4. The only "isotropic" value is for the D2 line (F=4 to F'=5, about 2.71).
- Fix: "I_sat ≈ 2.5 mW/cm2 for far-detuned, pi-polarized light on the 133Cs D1 line [7]".

**CS-03. "Align accurately" is not true at the quoted precision**: p. 42-44; `tex:487, 495`, Table 5.4
- Now: "The absorption dips align accurately with the expected transition positions, validating the per-pair calibration procedure".
- Problem: at 23 °C, Table 5.4 minus Table 5.2 gives -23.8, -21.9, -23.3, -22.6 MHz, with quoted errors of 0.1 MHz. It is visible in Fig. 5.8. At the other temperatures (my re-run) the shift is -17 to -13 (29 °C), -10 to -7 (34 °C), -1 to +4 (39 °C) and -22 to -17 MHz (44 °C). It is almost the same for the four lines, so it is a common offset between the pump-on trace (used for the calibration) and the pump-off trace. It hardly affects widths or areas, but it must be stated.
- Fix: "The fitted centers are shifted by a common offset of about -23 MHz (0.08 ms) from the reference values, much smaller than the Doppler width. The offset is nearly equal for the four lines, so it does not affect the widths and the areas."
- Hypothesis, to discuss: laser drift between the two acquisitions.

**CS-05. Calibration uncertainty counted twice in the text**: p. 44 and 47; `tex:544, 685`
- Now: Table 5.4 says u(sigma_D) already includes u(m_p)/m_p; Eq. (5.33) adds u(m_p)/m_p again.
- Check: for 4→3 at 23 °C, using u(sigma) of Table 5.4 in Eq. (5.33) gives more than 2 x 358.4 x 0.07/167.39 = 0.30 °C; Table 5.8 has 0.28. The script uses the fit error only, so the **table is right and the text is inconsistent**.
- Fix: after Eq. (5.33) add "where u(sigma_D,i) is here the fit contribution only", or remove the m_p term and use the total uncertainty of Table 5.4.

### Medium

**CS-06. Uncertainties are statistical only, and this is not said**: Tables 5.2-5.6 and 5.8
- Now: for example m(F=4) = 268.99 ± 0.05 MHz/ms, T = 85.27 ± 0.28 °C.
- Problem: in Table 5.3 m(F=4) goes from 265.99 to 271.85 (2.2%), about 100 times its error. The four temperatures at 23 °C differ by 60 °C with errors of 0.3-0.5 °C. The fits use about 10^4 points per window as if they were independent, but the noise is correlated (autocorrelation about 0.2 up to 100 points) and the fit residuals are systematic (up to 0.004 in ln T at 23 °C, 0.03 at 44 °C).
- Fix: add once: "The quoted uncertainties are statistical (fit covariance) and do not include systematic effects; the spread among the four transitions is a more realistic estimate."

**CS-07. Uncertainty of the cell temperature not propagated to n_th**: p. 45-47; `tex:621`, Table 5.7
- From Eq. (5.29), n_th(24 °C)/n_th(23 °C) = 1.107. So the ±1 °C of Eq. (5.16) means about **±11% on n_th**. The report gives n_th with 4 digits and no error.
- Fix: write n_th(23 °C) = (3.8 ± 0.4) x 10^10 cm^-3 and mention it in the caption of Table 5.7.

**CS-08. How the heated cell temperature was measured is missing**: p. 38; `tex:347`
- Missing: which thermometer, where it touched the cell, uncertainty at 29-44 °C, waiting time. The vapor pressure depends on the temperature of the cesium reservoir, so the reader needs this.

**CS-09. Beam diameter and intensity not given**: p. 35, 38, 46; `tex:146, 326`
- The whole discussion uses I/I_sat, but only a generic "1-2 mm" is given and the working-point intensity is never computed. With 283 uW: 36 mW/cm2 (1 mm) or 9 mW/cm2 (2 mm), so I/I_sat ≈ 4-14.
- Also "even 135.5 uW **can already exceed** I_sat" is too weak: it gives 17 and 4.3 mW/cm2, so it exceeds I_sat over the whole range.
- Fix: "...even 135.5 uW exceeds I_sat (4-17 mW/cm2)"; after Eq. (5.15) add "corresponding to 9-36 mW/cm2 for the same diameters".

**CS-10. Threshold current: value and data do not agree well**: p. 37; `tex:267-269`, Fig. 5.3
- Now: I_th = (52.9 ± 0.7) mA.
- Problem: the point at 55 mA is still at the below-threshold level (0.0032 mW), while the fit predicts 0.09 mW; at 60 mA the power is 0.39 mW. The result depends on the range: a line on 60-75 mA gives 50.0 mA, on 100-200 mA gives 55.8 mA, on all points above 55 mA gives 52.3 mA. So ±0.7 mA is optimistic. The handout asks for the fit interval and the extrapolation of the linear part.
- Also missing: the slope a = 0.0426 mW/mA (from the script), and the fact that the 3% error bars are drawn but not used in the fit.
- Fix: state the fit interval and the slope, and quote an uncertainty that includes the range, e.g. I_th = (53 ± 3) mA.

**CS-11. V_PP = 12 V has no current equivalent**: p. 37; `tex:286`
- The reader cannot know how many mA are scanned. From the baseline (0.722 V at 250 ms, 0.544 V at 295 ms) and P proportional to I - I_th, the scan is about 23 mA peak-to-peak around 136 mA, i.e. about 2 mA/V.
- Fix: give the modulation coefficient or the current excursion. See Question 1.

**CS-12. The Lamb-dip width is never reported**: p. 40-41; `tex:416`
- gamma_t is fitted but not given. At 23 °C it is 0.096-0.123 ms, i.e. HWHM = 29-35 MHz, or FWHM about 58-71 MHz, against 4.6 MHz natural. The handout discusses exactly this (saturation, tilted beams).
- Fix: add a gamma column to Table 5.2 and one sentence of comparison.

**CS-13. Unsupported sentence on laser linewidth and collisions**: p. 42; `tex:508`
- Now: "the diode laser linewidth and collisional broadening are expected to be even smaller." No citation or value. Fix: cite the laser datasheet or delete.

**CS-14. Theory for S_ge and c_F^2 has no citation**: p. 34-35, 39, 45; `tex:105, 409, 602`
- Eq. (5.7), the c_F^2 values and the reduced matrix element have no source. Fix: cite Siddons et al. (already in `qt_references.bib` as `siddons2008`, never cited), which defines C_F^2, the factor 2(2I+1) and the matrix element. For Eq. (5.6) cite [9].

**CS-16. Doppler width used before being defined**: p. 34; `tex:78`
- "This width is much larger..." but sigma_D has no formula or number there. Fix: after Eq. (5.5) add "with sigma_D = omega_ge sqrt(k_B T/(M c^2)), about 2pi x 152 MHz at 23 °C".

**CS-17. Crossover resonances not mentioned**: p. 34, 39
- A reader who knows saturated absorption expects them. Here they would lie halfway between F'=3 and F'=4, 584 MHz (3.8 sigma_D) from each line, where the Doppler factor is exp(-7.4) = 6 x 10^-4, so they are not visible.
- Fix: one sentence in Section 5.5.3 saying this.

**CS-18. The laser type is missing and the cavity model is generic**: p. 36; `tex:212-226`
- The course slides (Laser & optics, p. 33) say the laser is a Thorlabs **DBR** diode at 895 nm. The report never says it, and Eq. (5.11) describes a simple Fabry-Perot cavity. In a DBR the grating also selects the mode.
- Fix: name the laser and write that Eq. (5.11) is a simplified picture. Section 5.4.2 has no citation at all (tuning, refractive index, Joule heating): cite the slides or a textbook.

**CS-19. Spikes in the data not mentioned**: p. 39-41, 43, Figs. 5.4-5.8
- Narrow spikes are visible near 255.3 ms (sub-Doppler) and 258.6 ms (Doppler) and were kept in the fits. Fix: say so, or mask them.

**CS-20. Quadratic baseline not justified**: p. 38; `tex:373`
- "accurately captures the slight curvature" has no evidence. The handout asks to inspect the residuals of a linear fit first. My test: degree 1, 2 or 3 changes sigma_D by less than 0.3 MHz at 23 °C (at most 0.5 MHz in all datasets).
- Fix: add "Using a first- or third-order polynomial changes sigma_D by less than 0.5 MHz".

**CS-21. Beam splitter not identified as polarizing; angle between beams**: p. 35; `tex:122, 158`, Fig. 5.2
- The first element is called "a beam splitter". A half-wave plate attenuates only with a **polarizing** beam splitter (the handout confirms it is a PBS). The figure says "BEAM SPLITTER" twice.
- The text says the pump goes "along the same line as the probe", but Fig. 5.2 shows an angle. The handout notes that a tilt broadens the dip. Fix: "polarizing beam splitter (PBS)" everywhere, and "nearly along the same line, with a small angle".

**CS-22. Two very different I_sat in the same sentence**: p. 46; `tex:663`
- Foot's formula gives (pi/3)hc/(lambda^3 tau) = 0.83 mW/cm2, then the text gives 2.5 mW/cm2, without comment. The factor 3 comes from the effective dipole for pi-polarized light. Fix: give the number 0.83 and say that 2.5 is used.

**CS-23. "Within uncertainties ... across the entire temperature range" is slightly false**: p. 46; `tex:670`
- (n - alpha n_th)/std = +0.4, **+1.1**, +0.5, -0.5, **-1.0**. Fix: "agree within about one standard deviation".

### Low

**CS-24. Factor range**: p. 44, `tex:567`. "5.5-5.9" should be **5.5-6.0**: kappa_peak(4→3) grows by 25.00/4.20 = 5.95.

**CS-26. Same symbol, different meanings**. A: thermistor coefficient, area, and script A; T: temperature and transmittance; I: intensity, current, nuclear spin; L: cell length and orbital momentum; alpha: detector responsivity and density scaling; sigma: cross-section and width; sigma_D: angular in Eqs. (5.5)-(5.6) but linear from Section 5.6. Easiest fixes: transmittance → \mathcal{T}, responsivity → \mathcal{R}, linear width → sigma_nu.

**CS-27. Same quantity, different symbols**. Density n and N (Eq. 5.32); I_sat and I_s (Eq. 5.32); frequency f and nu; m_p is a scan rate but reads as the proton mass (use r_p).

**CS-28. Beer-Lambert written twice**: Eqs. (5.1)-(5.3) and (5.18)-(5.19), and called "Beer-Lambert" (p. 33) and "Lambert-Beer" (p. 38). Refer back to Eq. (5.2) and use one name. Eq. (5.10) is also just Eq. (5.9) inverted: keep one.

**CS-29. D1 notation**: upright D$_1$ on p. 33-35, italic $D_1$ from p. 39. Use D$_1$ everywhere.

**CS-30. "Lamb dip" is never introduced**: add it in Section 5.3 next to "hole burning".

**CS-31. "Frequency" for angular frequency**: p. 33, `tex:24`, "a laser of frequency omega_L" → "angular frequency omega_L".

**CS-32. Wrong "Therefore"**: p. 34, `tex:71`. That only the velocity component along the beam counts follows from k·v, not from the previous sentence. Move it directly after Eq. (5.4).

**CS-33. Unclear sentence**: p. 34, `tex:96`, "exploiting the higher precision ..., a more reliable Gaussian fit ... is performed". What improves is the frequency axis. Fix: "The sub-Doppler resonances are used to calibrate the frequency axis; each Doppler-broadened peak is then fitted with a Gaussian to extract...".

**CS-34. Unit names**: p. 45, `tex:615`, "Pascals ... Kelvin" → "pascal ... kelvin" (p. 36 already has "kelvin"). Say that the logarithms take P in Pa and T in K.

**CS-35. "std" in formulas**: define it once as the sample standard deviation of the four values (N-1, as in the script) and use the symbol s.

**CS-36. A_i,omega = 2pi x 10^9 A_i**: p. 45, `tex:596`. The 10^9 is a unit conversion. Write 2pi A_i, with A_i in Hz.

**CS-37. Manual section title**: p. 37, `tex:314`: Section 5.5.1 ("Raw Acquired Spectra..."). Other references have only the number. Delete the title.

**CS-38. Repeated information**: temperatures listed on p. 38 twice (`tex:349, 356`); L = 7.50 cm given in Eq. (5.16), `tex:385` and `tex:603`; so u(L) appears three times. Refer to Eq. (5.16).

**CS-39. Tone**: "increases dramatically" (Introduction) → "by a factor of about 7"; "Faithful exponential temperature scaling" → "Exponential temperature scaling"; "clean, model-independent" see CS-51.

**CS-40. Missing acquisition settings**: p. 37-38. The handout asks for sampling and averaging. From the CSV header: SDS1204X-E oscilloscope, 1 us sampling interval, 70000 points. Add them.

### Physics points already approved by the professor (for information)
You do not need to change these. They are useful for an oral question.

**CS-46. Size of the power broadening.** Eq. (5.34) with I/I_sat = 4-14 gives a FWHM of 10-18 MHz. A Voigt profile with this width, fitted with a Gaussian, gives sigma ≈ 155-157 MHz instead of 152. The measured mean is 159.7, which needs about 26 MHz. So the mechanism has the right sign but explains a part of the excess.

**CS-47. Saturation in a Doppler-broadened line.** "Selectively reduces the absorption near line center, leaving the wings unaffected" is true for a homogeneous line. In a Doppler-broadened line each frequency has its own resonant atoms, so to first approximation the whole profile is reduced and its shape stays almost Gaussian.

**CS-48. Non-linear scan inside each pair.** The line 4→3 gives 85 °C and 4→4 gives 25 °C, with the same laser and atoms. A scan rate that increases within the pair does exactly this. A cubic curve through the four Lamb dips gives local rates of 262 and 275 MHz/ms instead of 269 for both; then T = 68, 39, 52, 51 °C: the spread falls from 25 to 12 °C, with the same mean (about 52 °C). It is only an estimate (4 points, 4 parameters). Your own `temperature_notes.md` (Cause 2) already says this, but the report does not mention it. The sentence "Restricting each linear calibration to its own doublet maximizes the accuracy" (`tex:468`) is therefore strong.

**CS-49. Optical pumping and the spread of the densities.** The decay probability to the dark state is 1/4 (4→3), 7/12 (4→4), 3/4 (3→3), 5/12 (3→4). Taken alone it does **not** explain the pattern: 3→3 has the largest value but a high density. Multiplied by the excitation strength S_FF' (7/12, 5/12, 1/4, 3/4) it gives 0.146, 0.243, 0.188, 0.313: the two F'=3 lines are the least pumped and have the highest n, as measured. More precise text: "Because the optical-pumping rate, i.e. the product of the excitation strength and the probability of decaying into the dark ground state, is smaller for the two transitions to F'=3...".

**CS-50. "Nearly constant" ratio.** The ratio falls from 0.157 (29 °C) to 0.113 (44 °C), i.e. -28%, and the Arrhenius slope is -3273 K against -3767 K (13% smaller), so "run parallel" is approximate. The error of alpha (0.009) treats the spread among lines as random, but it has the same pattern at every temperature.

**CS-51. Reasons against the Voigt profile.** The stated reason (I changes along the cell) is acceptable, but a Gaussian fit is not "model-independent". Safer: "simple estimates". For information, a Voigt fit with shared widths on the F=3 pair at 23 °C gives sigma = 156.9 MHz (42 °C) and about the same quality as the Gaussian fit; the 151 MHz (19 °C) in your notes comes from the other dataset, `CSV24_NEW`.

## Checked and correct
- nu_0, lambda = 894.59 nm, I = 7/2, M = 2.2069 x 10^-25 kg, and the four reference detunings.
- c_F^2 = 7/12, 5/12, 7/36, 7/12: they agree with Steck's S_FF' multiplied by (2F+1)/9. Level labels, line order, scan direction.
- Eqs. (5.6), (5.7), (5.27) and the matrix element: I re-derived the density formula from Steck's definitions and it agrees.
- sigma_D^th at all temperatures; FWHM = 2.355 sigma; 3.5% velocity increase; +5.3 MHz.
- Tables 5.2-5.8: re-run from the raw CSV files. alpha = 0.129 ± 0.009 and I_th = 52.9 ± 0.7 also reproduce (as fits).
- Steinhart-Hart: 10 kOhm → 25.00 °C, 8.145 kOhm → 29.74 °C. Power splittings 17/83 and 16/84.
- Misplacements -750.5 and -878.4 MHz; relative increases of Table 5.3.
- Quantization steps 2 mV and 4 mV, the same on AC and DC: confirmed in the data and in the CSV headers.
- Taylor-Langmuir formulas equal those of the handout. At 23 °C they give 1.54 x 10^-4 Pa; the model in Steck rev. 2.3.4 gives 1.64 x 10^-4 Pa (6% more). Not checked against the original paper.

## Questions for the group
1. Was V_PP = 12 V applied directly to the LDC210C? About 2 mA/V seems small for a 1 A controller. Was there an attenuator, or was 12 V a display value (50 Ohm / high impedance)? I could not find the modulation coefficient online.
2. What was the beam diameter?
3. Did you measure the detector voltage with the laser blocked? V/V_0 is correct only if the dark offset is zero. At 44 °C the minimum signal is 0.096 V, so a small offset would matter.
4. Where was the thermometer on the heated cell, and how long did you wait at each step?
5. Did you realign or change anything between the pump-on and pump-off traces (offset of CS-03)?
6. Which laser model was it (DBR, 895 nm)?
7. Do you prefer to cite Steck rev. 1.6 (no number changes) or to update the constants to rev. 2.3.4?

---

# Part 5. Form of the whole report

Page numbers are **PDF pages**. Printed page = PDF page - 1 (the title page is not counted). File names are short: `main.tex` = `Lab_of__Quantum_Technology_v2.tex`, `bb84.tex`, `backflash.tex`, `spad.tex`, `spectro.tex` = `spectroscopy/spectroscopy_full.tex`, `app.tex` = `SPAD/spad_appendix.tex`.

## Summary

1. The report is complete, compiles without undefined references, and the tables have a good common look (booktabs, caption above). But it does **not** read as written by one person. Four or five voices are visible, and Chapter 5 alone has two (5.1-5.4 and 5.5-5.8).
2. Most visible differences: "we" appears 57 times in Chapter 4, 2 times in Chapter 2; one-sentence paragraphs are 77% of Chapter 2; sentences in 5.5-5.8 are almost twice as long as in Chapter 2.
3. Missing: abstract, final conclusions for the whole report, Bibliography in the table of contents, PDF title. Paper is US Letter and the text font is embedded as a bitmap.

## Comparison matrix

This table describes the report before the corrections of Chapter 2 tables, figures and references.

| Feature | Ch. 2 BB84 | Ch. 3 Backflash | Ch. 4 SPAD | Ch. 5 Spectroscopy |
|---|---|---|---|---|
| Pages (PDF) | 9 (6-14) | 8 (15-22) | 11 (23-33) + 6 of appendix | 16 (34-49) |
| Approx. words / numbered eq. environments (`align` excluded) | 2900 / 10 | 2100 / 7 | 4600 / 14 | 5600 / 32 |
| Figures / tables | **0** / 9 | 7 / 2 | 4 / 4 (+3 in App.) | 9 / 8 |
| Goal stated in the Introduction | no | yes, last sentence | yes | yes, first sentence |
| Where the theory is | subsections of Introduction | inside Introduction | subsections of Introduction | two separate sections (5.2, 5.3) |
| Setup / procedure | setup only; procedure mixed with results (2.3, 2.4) | one section | two sections | one section |
| Instrument models given | kit only | yes | **no models** | controllers only |
| Uncertainty treatment | none | Type A / Type B | Type A / Type B, very detailed | fit uncertainty and "std", no Type A/B |
| Separate Discussion | merged ("Discussion and Conclusions") | yes (3.7) | no ("Results Analysis") | no (inside 5.7) |
| Comparison with literature | no | yes | one sentence, no citation | yes |
| Conclusions with final number | yes | yes | yes | yes |
| Raw data / code in appendix | data in chapter | no | **yes, both** | no |
| `\cite` commands | 1 | 5 | 5 | 12 |
| Person | impersonal (2 we/our) | impersonal (4) | "we" (57) | "we" in 5.1-5.4 (46), impersonal in 5.5-5.8 (2) |
| Mean sentence length (words) / longest | 20 / 41 | 25 / 63 | 26 / 92 | 25 / 48, then **35 / 95** |
| One-sentence paragraphs | **80 of 104** | 3 of 14 | 16 of 61 | 9 of 60 |
| Spelling | American | **British** (normalised, grey, travelling) | American | American |
| Unit code | `$^\circ$`, plain "635 nm" | `1550~nm` | `\,\text{dB}` and `\text{dB}` | `\,\mathrm{}` and `\text{ }` |
| Units in brackets | - | ( ) in tables, [ ] in plots | [ ] | ( ), but [ ] in Fig. 5.3 and Eq. 5.26 |
| Lead-in to equations | mixed | mixed | nearly always ":" | mixed |
| `subsubsection` used | no | no | yes (5) | no |

Sentence counts come from a small script on the `.tex` files (equations counted as one word), so they are approximate.

## Findings

### High

**FO-03. Fig. 5.1 has no source in the caption**
- It shows Steck's level data and looks like the figure in his document. The group must confirm where it comes from.

**FO-07. The chapters do not have the same structure**: all chapters, see matrix
- Theory is in the Introduction (2, 3, 4) or in separate sections (5). Discussion is separate (3), merged with conclusions (2) or missing (4, 5). Setup and procedure are one section (3, 5) or two (4), and Chapter 2 has no procedure section.
- Fix, same six sections everywhere: *Introduction and Theory; Experimental Setup; Experimental Procedure; Data Analysis; Results and Discussion; Conclusions*. Minimum change: rename 2.3 "Alice and Bob" to "Key Exchange without Eve", 2.4 to "Key Exchange with Eve", 4.5 "Results Analysis" to "Results and Discussion", 5.7 to "Results and Discussion: Vapor Density and Temperature", and merge 5.2 + 5.3 in "Theory".

**FO-08. One symbol has several meanings, also inside the same chapter**: see the table in FO-30
- Worst cases: in Chapter 5, `I` is light intensity, laser current and nuclear spin; `T` is temperature and transmittance; `A` is a thermistor coefficient, a peak area, and (with other decorations) a fit amplitude; `n` is density and `N` in Eq. (5.32) is also density. `P_L` is information leakage in Chapter 3 and vapour pressure of the liquid in Eq. (5.30).
- Fix: replacements in FO-30.

### Medium

**FO-09. No abstract and no final conclusions of the whole report**: `main.tex:126-145`, end of `main.tex`
- Chapter 1 only describes the experiments. The reader finds P_L, eta_0 and the density only inside the chapters.
- Durham's guide asks for a stand-alone abstract (200 words or fewer in its first-level labs) with the key results as numbers; Columbia's guide calls it optional.
- Fix: abstract of 150-200 words after the title page, with QBER 0% and 38.1%, P_L = (1.130 ± 0.034) x 10^-2, eta_0 = (16.7 ± 0.7)%, D_t = (10 ± 3) µs, densities. Add half a page "Conclusions" as last chapter.

**FO-10. The introductions of Chapters 1, 2 and 4 repeat the same sentences**: `main.tex:128-141`, `bb84.tex:15`, `spad.tex:5-6`
- "encoding randomly generated bits into polarization states belonging to two mutually unbiased bases" is in both `main.tex` and `bb84.tex:15`. "Single-photon detectors are essential components of a QKD system" is in both `main.tex` and `spad.tex:5`. A comment in `spad.tex:4` already notes this.
- Fix: keep Chapter 1 as overview and link the experiments (QKD protocol, its detectors, detector side channel); say once why the spectroscopy is a separate topic. Rewrite the first lines of Chapters 2 and 4.

**FO-11. Text font embedded as bitmap (Type 3)**: whole PDF, `main.tex:6`
- `pdffonts` lists 22 Type 3 fonts: `[T1]{fontenc}` is loaded without an outline font. Text looks irregular on screen (visible in all page images).
- Fix: add `\usepackage{lmodern}` after `fontenc`. Tested on a copy: 0 Type 3 fonts.

**FO-12. US Letter paper, small margins and 10 pt font give lines that are too long**: `main.tex:1,10`
- Page 612 x 792 pt (Letter); in Italy A4 is standard. Full lines have about 111 characters; the usual typographic advice is about 60-75 (general rule, my knowledge, not checked in a source).
- Fix: `\documentclass[11pt,a4paper]{report}` and `margin=2.5cm`. Tested on a copy together with `lmodern`: 62 pages instead of 56, and 4 lines slightly too wide to fix (largest 22 pt, the code in `spad.tex:432`).

**FO-21. Blank lines before and after equations**: `bb84.tex:83,88,92,132,138,153,158,162,371,435,803`; `spad.tex:66,83,91,140`
- A blank line starts a new paragraph, so the space around equations is larger than in Chapters 3 and 5 and "where" becomes a new paragraph.
- Fix: delete them.

**FO-22. Chapter 2 is written in one-sentence paragraphs**: PDF p. 6-14
- 80 of 104 paragraphs are one sentence. It looks like a list of notes, especially 2.2 and 2.4.
- Fix: join sentences on the same topic, 3-6 per paragraph. This also saves about a page.

**FO-23. "We" in some chapters and passive in others**: see matrix
- Fix: choose one. My suggestion: impersonal past for what was done, present for theory and for figures, "we" only for decisions. The work is almost all in `spad.tex` (6-192) and `spectro.tex` (5-348).

**FO-24. Chapter 4 is too informal**: `spad.tex:44-178`
- Examples: "This has a lot of relevance", "take care of the attenuation", "both branches get the effect", "Then we were ready to start", "quick sanity check", "rough".
- Section 4.2.2 is a diary; it can become one paragraph plus a table of the attenuations.

**FO-25. Sections 5.5-5.8 are too dense**: PDF p. 39-49, `spectro.tex:351-725`
- Mean sentence 35 words, up to 95 words; 21 sentences above 40. Line 719 is one paragraph of 14 printed lines.
- Emphatic wording to delete: "exact same" (358), "directly isolates" (385), "independently confirmed" (409), "clean, model-independent" (515), "Two clear physical conclusions" (659), "Faithful exponential" (670), "far more robust" (670), "intrinsically far more sensitive" (721).
- Fix: one idea per sentence, maximum about 30 words.

**FO-26. Chapter 4 explains code in the text**: PDF p. 33, `spad.tex:432-434`
- "it is important to explain the meaning of the two lines of code in Listing A.5: `chi2_red = results.res_var`...". This explains Python to the reader, is a bold run-in title inside 4.5.3, and is about 18 lines long.
- Fix: explain only the physics (chi-square = 22.8, so parameter uncertainties multiplied by 4.8), in 4-5 lines, with a normal subsection title or none.

**FO-27. The same law is derived twice in Chapter 5**: `spectro.tex:29-41` and `380-389`
- Eqs. (5.1)-(5.3) and (5.18)-(5.19) are the same, called first "Beer-Lambert law", then "Lambert-Beer extinction law". The cell length (7.50 ± 0.08) cm is given at 334, 385, 603; Γ at 79, 508, 602; the strength factors at 409, 602 and in Table 5.6; I_sat at 145, 663, 725.
- Fix: in 5.5.2 write "From the Beer-Lambert law, Eq. (5.2), ln T = -κL". The spectroscopy handout says a detailed reproduction of the theory "is not required".

**FO-28. Other repetitions**
- `bb84.tex:549` and `560` (same sequences kept "to allow a direct comparison"); `811-812` and `831-832` (QBER above 25%); `816-817`, `829`, `834` (consistent with incompatible bases, zero-error criterion).
- PBS defined at `bb84.tex:108, 116, 127`; HWP at `108, 147, 150`; OTP at `8` and `199`; SPAD in `main.tex`, `backflash.tex:10`, `spad.tex:6`, `10`, `111`; DUT as "Detector Under Test" (`backflash.tex:21`) and "Device Under Test" (`spad.tex:56`), and Fig. 4.2 says "Detector Under Test".
- `spad.tex:166` and `198` give the same acquisition details; `spectro.tex:314-315` repeats the section title in brackets.

**FO-29. Acronyms never defined or used before their definition**
- Never defined: **QKD** (first at `main.tex:140`), BS (`spad.tex:127`), APD (`spad.tex:22`), FC, UPC, APC (`backflash.tex:56`, `spad.tex:119`), GUI (`spad.tex:223`), kcps/cps (`spad.tex:111`), NTC (`spectro.tex:182`), DC/AC (`spectro.tex:173`), VOA in Chapter 3 (`backflash.tex:80,81`), XOR (`bb84.tex:454`; "exclusive-OR" at 8), dof (`backflash.tex:228`).
- Used before the definition: DUT (`spad.tex:47`, defined 56), ODR (`199`, defined 288), FWHM (`spectro.tex:508`, defined 544).
- Defined and never used again: DCR (`spad.tex:37`), NIR (`112`).
- "Lamb dip" (`spectro.tex:411`) is not linked to "narrow dip / hole burning" at 94.
- Fix: list of acronyms after the table of contents, and one definition at first use.

**FO-30. Symbol conflicts: proposed changes**

| Symbol | Meanings now | Proposal |
|---|---|---|
| τ | attenuator transmittance (Ch. 4, from the slides); lifetime (`spectro.tex:80,663`) | keep Ch. 4; lifetime τ_e |
| η | η_CH transmission, η_OTDR efficiency (Ch. 3); efficiency (Ch. 4); T(t) transmittance (Ch. 5) | keep (slides), say in 3.1 that η_CH is a transmission |
| η_i | one of five transmission ratios (Table 3.2); efficiency at level i (Ch. 4) | η_CH,i in Ch. 3 |
| μ | photons per pulse (Ch. 3); photons per dead time (`spad.tex:422`); detuning μ_i (Ch. 5) | μ; μ_D; δ_i |
| N, n | counts; density N (`spectro.tex:665`); n = density, refractive index (`backflash.tex:153`), number of runs (`spad.tex:235`), bins n_win | density n in Eq. 5.32; refractive index n_r everywhere (already so in 5.11) |
| P_L | leakage (Ch. 3); liquid pressure (Eq. 5.30) | p_s, p_l for pressures |
| I | intensity, current, nuclear spin (Ch. 5) | I_inj for the current, I for the intensity, I_n for the nuclear spin |
| T | temperature, transmittance (Ch. 5) | transmittance 𝒯, or only "I/I_0" |
| T, T_K, T_Cs, T_nom, "Nominal T" | temperature | T_nom and T_D |
| A, 𝒜_i, A_g, A_l, A | area, optical depth, amplitudes, thermistor coefficient; attenuation (`backflash.tex:67`) | thermistor a, b, c |
| C | ciphertext, calibration factor, thermistor | as above |
| σ_D | angular (Eqs. 5.5-5.6), then linear frequency in MHz (Eq. 5.24 on); corrected only at `spectro.tex:683` | σ_ω in 5.3, σ_D for MHz |
| σ | cross-section, standard deviation, "1σ" | σ_abs for the cross-section |
| m | fit slope (Ch. 4), mode order (5.11), scan rate m_p | scan rate r_p |
| α | polarization angle, detector response (5.17), scale factor (5.7) | response R_d; scale factor s |
| I_sat, I_s | same thing in Eq. 5.32 and next lines | define I_s(ω) or use I_sat |
| ± | Type A (Ch. 3, 4), fit only or standard deviation "std" (Ch. 5) | say it in each caption |

**FO-32. Numbers in the text do not match the raw data table**: PDF p. 27, `spad.tex:169`
- "the recorded dark counts were around 750-800". Table A.3 goes from 761 to 834.
- Fix: "between 761 and 834 (mean 792.8)".

**FO-34. Bibliography missing from the table of contents**: PDF p. 2-4, `main.tex:161-162`
- Fix: `\usepackage[nottoc]{tocbibind}`.

**FO-35. Table of contents is long**: PDF p. 2-4
- 3 pages for 48 pages of text, with every subsection. The third page is mostly empty.
- Fix: `\setcounter{tocdepth}{1}` (one page), or keep subsections and accept two pages.

**FO-36. Statements without citation**
- `spad.tex:439` "usually falls between 10% and 30%"; `209` "the manual specifies 3.4%"; `111-118` specifications (10 µs, 34 ps, 100 ps).
- `backflash.tex:153` refractive index 1.468.
- `spectro.tex:43` D1 wavelength; `79` linewidth; `145` I_sat (cited only later); `185` "laser datasheet"; `416` line centroid (cited only in the caption of Table 5.2).

**FO-37. Appendix only for one experiment**: PDF p. 50-55
- Chapter 4 has raw data and 264 lines of code (5 pages). The others have nothing, although Chapters 3 and 5 also use Python.
- Fix: same rule for all. Suggestion: remove the plotting listing A.7 (89 lines) and say where all code is, or add short appendices for the other experiments.

### Low

**FO-39. PDF metadata and bookmarks**: Title and Author are empty. The log has 20 lines "Token not allowed in a PDF string" from 5 headings with formulas (`backflash.tex:101,181,246`; `spad.tex:275,310`): in the bookmarks the symbols are lost. Fix: `\hypersetup{pdftitle=...,pdfauthor=...}` and `\texorpdfstring{$\eta_0$}{eta0}`.

**FO-40. Page numbers and headers**: the contents are printed 1-3, so Chapter 1 starts on 4, and PDF page = printed + 1. No running header. Fix: roman numbers for the contents, arabic from Chapter 1; optional `fancyhdr` with the chapter name.

**FO-41. Links are invisible** (`hidelinks`, `main.tex:32`): good for print, but the reader does not see that they can be clicked. Optional: `colorlinks` with one dark blue.

**FO-42. Two headings with no text between them**: 3.2/3.2.1, 3.5/3.5.1, 3.7/3.7.1, 4.5/4.5.1, 5.5/5.5.1, 5.6/5.6.1, 5.7/5.7.1. The others (4.2, 4.3, 4.4, 5.4) have an introduction. Fix: one sentence each.

**FO-43. Weak or repeated heading titles**: 2.1.2 and 2.3.3 are both "Basis Sifting"; 4.2 "Experimental Setup" contains 4.2.2 "Setup"; 5.4 "Experimental Setup and Procedure" contains 5.4.1 "Experimental Setup"; 4.5 "Results Analysis" contains 4.5.1 "Results"; A.1 "Experimental Measurements" equals 4.3.3; 3.2.2 "How the Histograms Are Built" is conversational ("Histogram Construction"); 4.1.1 "Theoretical Concept" ("SPAD Working Principle").

**FO-44. Unnumbered level only in Chapter 4**: five `\subsubsection` (`spad.tex:46,79,131,206,230`) have no number and are not in the contents. "Attenuation" is the only one inside 4.2.2. Fix: remove the level or use it everywhere.

**FO-46. Unit names**: `spectro.tex:615` "in Pascals", "in Kelvin" -> "in pascals", "in kelvins" (already lower case at 195). `spectro.tex:416` normal space before THz. `bb84.tex:108` "635 nm" can break at line end.

**FO-47. Count rate has five units**: counts/s and kcounts/s (`backflash.tex:146,203,247`), cps and kcps (`spad.tex:111-175`), Hz (Table 4.2, Fig. 4.4, `420`), click/s (Eq. 4.3). Fix: s^-1 or counts/s everywhere; Hz only for periodic signals.

**FO-48. Italic text subscripts**: `backflash.tex:83,146` t_acq; `185-190` n_win, n_bg, N_raw, N_bg; `224` u_tot; `spad.tex:308` χ_red (upright at 432-434); `spectro.tex:286` V_PP. Fix: `\mathrm{}`. D1 is upright at `spectro.tex:43,53,145` and italic from 405 on: choose one.

**FO-49. "Type A" or "Type-A"**: Type A in Chapter 3 and in Tables 4.3-4.4 and Fig. 4.4; "Type-A" in the text of Chapter 4 and in the appendix; "type B" at `spad.tex:112`. Fix: "Type A", "Type B" (as in the slides), hyphen only before a noun or never.

**FO-50. Signs ≈, ~, ranges**: "≈879 ns" without space (`backflash.tex:60,146,149,165,169,241,247,257`) and "≈ 88" with space (`82,193,203,257,264`). Both `\sim` and `\approx` are used for "about" in Chapters 4 and 5. 

**FO-51. Dashes**: em dash without spaces in Chapters 4 and 5 (`spad.tex:166,172,429,433`; `spectro.tex:515,725`), never in Chapters 2 and 3. Fix: commas or brackets.

**FO-52. "i.e." with and without comma**: "i.e.," in `spad.tex`, "i.e." in `backflash.tex` (7 times), "e.g.," in `spectro.tex:373`. APS style puts commas.

**FO-56. Tables**: header bold in Tables 2.1, 4.1, 4.3, 4.4, A.1-A.3, normal elsewhere. Three font sizes (`\footnotesize`, `\small`, normal). Fix: the same header and `\small` for all.

**FO-57. Equations**: two displayed formulas in 5.5 have no number (`spectro.tex:406,465`). Tables 4.2-4.4 are cited in the order 4.4, 4.2, 4.3.

**FO-58. Code listings**: the box is wider than the text on the right side. Listings break across pages. `lambdaa` is a typo; say the SciPy version; `10**(-6)` can be `1e-6`. Fix: `xleftmargin=2em, xrightmargin=0pt, framexleftmargin=1.5em`.

## Checked and correct

- No undefined references or citations, no Overfull/Underfull warnings, no missing characters in the log.
- "Figure", "Table", "Section", "Eq." are used in the same way in all chapters (always "Figure", never "Fig."). This differs from APS but is uniform: keep it.
- Captions: always above tables and below figures; all end with a full stop except Fig. 4.4.
- Headings: Title Case in all chapters. Chapter titles all "Experiment N: ...".
- booktabs rules in all tables, no vertical lines. Decimal point everywhere; thousands with a thin space from five digits up in Chapter 3 and `spad.tex:175` (missing only in 13001.4 at `spad.tex:420` and in the tables).
- References numbered in order of citation; numeric citations placed before the full stop.
- Conclusions of all four chapters contain the final numbers, and P_L, η0, D_t, QBER agree with the chapter text.
- The spectroscopy chapter follows the order of the handout's "Suggested report structure".

## Questions for the group

1. `spad.tex:183`: the comment asks to check in the logbook if N_env was 790 or 700. It was probably not done: please check.
2. Where does η_OTDR = 0.196 ± 0.004 come from? Probably from the professor: please confirm (BF-03).

## Proposed style sheet (one page)

| Point | Rule |
|---|---|
| Page | A4, 11 pt, margins 2.5 cm, `lmodern`, `microtype` |
| Chapter sections | Introduction and Theory / Experimental Setup / Experimental Procedure / Data Analysis / Results and Discussion / Conclusions |
| Heading levels | chapter, section, subsection only; Title Case; at least one sentence between two headings |
| Introduction | last paragraph states the goal of the experiment |
| Conclusions | max 10 lines: final value with uncertainty, comparison, main limit |
| Person and tense | past and impersonal for what was done; present for theory, figures, results that are true now; "we" only for choices; no contractions |
| Sentences | max about 30 words; paragraphs of 3-6 sentences |
| Spelling | American: normalized, gray, traveling, toward, fiber, center, cesium |
| Acronyms | defined once, at first use in the report, plus a list after the contents; DUT = Device Under Test |
| Names | ID Quantique, photodetector, counter-propagating, one-time pad, Lamb dip, sub-Doppler |
| Units | always `siunitx`: `\qty{1550}{\nm}`, `\qty{57}{\dB}`, `\qty{23}{\celsius}`; count rates in counts/s |
| siunitx setup | `\sisetup{separate-uncertainty=true, group-minimum-digits=5, range-phrase=--, range-units=single}` |
| Uncertainty | word "uncertainty", never "error"; form (1.130 ± 0.034) x 10^-2; 2 significant digits; standard uncertainty k = 1, stated once in Chapter 1 |
| Type A / Type B | no hyphen; subscripts u_A, u_B, u_tot |
| "About" | `\approx` with normal spaces; `\sim` only for order of magnitude |
| Subscripts | words upright (`\mathrm`), variables italic |
| Symbols | table FO-30; short list of symbols if possible |
| Equations | all numbered; punctuation as part of the sentence; no blank line before; ":" only after a complete sentence |
| Dashes | 10--20 for ranges, no em dash; "i.e.," and "e.g.," with comma |
| Cross-references | "Figure", "Table", "Section" in full, "Eq. (x)"; "Equation" at the start of a sentence; every float cited before it appears |
| Figures | vector PDF; made at printed size; labels 9 pt, legend 8 pt; no title inside; units in ( ); same colours for the same data; panels (a), (b) |
| Figure widths | full plots 0.75; two panels 1.0; drawings 0.5-0.7 |
| Tables | `\small`, normal header, units in the header in ( ), no `\resizebox` |
| Floats | `[tbp]`, never `[H]` |
| Captions | first a noun phrase, then details; say what ± and error bars mean; full stop; source if not ours |
| References | `unsrtnat`; all authors up to 6, then et al.; DOI or URL with access date |
| Emphasis | italic at first definition only; bold only for the first word of list items, followed by ":" |
| Appendix | same content for all experiments (raw data, link or listing of the code) |

---
