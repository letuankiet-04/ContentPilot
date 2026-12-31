# Research Proposal — Draft v0.6

**Title (tentative):** Does a Cross-Channel Machine Learning Model Outperform Simple Rules? Predicting Above-Typical Videos of Mid-Sized YouTube Channels on Unseen Channels
**Team:** *[Team name]* — NCKH FALL 2026 · **Topic code:** *[RT-…]*
**Members:** Lê Tuấn Kiệt (PL), Đặng Hồng Phước (DG), Cao Trần Anh Khoa (LR), Vũ Tiến Đơn (MS), Nguyễn Phan Huy Bách (RW)
**Supervisor:** L.T.Q.Chi · **Version:** 0.6 (29/12/2026) · **Conflict of interest:** None

## §1 Abstract

Creators of mid-sized YouTube channels need to know, before publishing, whether a video is likely to perform better than the channel's usual level. Many machine learning studies report high accuracy in predicting YouTube views, but mostly by relying on post-upload data (likes, comments, early views), splitting data randomly by video, and rarely comparing against simple rules based on the channel's own history. Among the 34 studies we reviewed, none evaluates on channels absent from the training set.

This study asks: for channels with 10,000–100,000 subscribers in YouNiverse, does a single machine learning model shared across channels predict better than simple heuristic rules whether a channel's next video will exceed the median views of its 10 most recent videos, on both seen and unseen channels during training?

We compare LightGBM with three rules (H-maj, H-last, H-0) on the same videos, using only information available before upload. Seen channels are split by time; unseen channels are held out with GroupKFold. The primary metric is per-channel accuracy, compared with a paired Wilcoxon signed-rank test and Holm correction. A 10-channel mini-pilot showed that the pipeline runs end to end; the H-last rule had the highest accuracy in this small sample. Because view counts are snapshots taken at crawl time, results are interpreted as a retrospective evaluation. The results indicate whether a shared model is worth using for new channels, even if the answer is no.

**Keywords:** YouTube, view prediction, unseen-channel evaluation, heuristic baseline, YouNiverse, LightGBM

## §2 Problem Statement

**Context.** Creators of small and mid-sized channels need to know before publishing whether a video is likely to perform better than the channel's usual level. Current analytics tools only report past figures.

**Prior work.** Many papers report high performance in predicting YouTube views with machine learning, e.g. Endait et al. 2025 (XGBoost R² 0.96), Chang & Chien 2025 (accuracy 99.24%), Sangwan & Bhatnagar 2025 (R² 0.986). The closest work is Tyulemissova et al. 2026, which uses YouNiverse and compares LightGBM with a subscriber-only baseline (R² 0.776 vs 0.548), but at the channel level.

**Gap.** (1) High results depend on post-upload data: Endait 2025 drops to R² 0.04 when only pre-upload features are used. (2) None of the 34 papers evaluates on unseen channels. (3) 29 of 34 papers do not compare against simple rules based on channel history. (4) No paper predicts at the next-video level with a threshold relative to the channel itself, for 10k–100k channels.

**Benefit of closing the gap.** Creators of 10k–100k channels and creator analytics tools learn whether to trust a model trained on other channels before uploading a video, or simply look at the channel's own history. If the model does not beat simple rules, this is also evidence that the high R² and accuracy figures in the literature are hard to transfer to new channels.

**Expected contributions.** (1) Paired empirical evidence comparing a shared model with channel-history rules on seen and unseen channels, reported even when H0 is not rejected. (2) A public channel list and scripts for labels and features to allow replication. Novelty label: **extension** of Tyulemissova et al. 2026.

## §3 Related Work

We group the 34 papers in `evidence-table-merged.md` into four lines of work. None evaluates on channels absent from the training set.

**(a) Forecasting from early post-upload views.** LARM (Ma et al. 2017), Trzciński & Rokita 2017, F7NML 2020, RNN-MAS (Mishra et al. 2018) and HIP (Rizoiu et al. 2017; Rizoiu & Xie 2017) forecast future views from the video's own view series in its first hours or days. This line does compare with simple rules: the Szabo–Huberman log-linear rule (Trzciński 2017, F7NML 2020) or a percentile-persistence heuristic baseline (Rizoiu & Xie 2017). However, both the models and the rules require post-upload data, so they cannot be used while a creator is preparing to upload.

**(b) Tabular machine learning on metadata and engagement.** Manikandan et al. 2022 (RFR R² 94.6%), Prachi et al. 2024 (RF R² 0.91), Endait et al. 2025 (XGBoost R² 0.96), Chang & Chien 2025 (accuracy 99.24%) and Sangwan & Bhatnagar 2021, 2025 (R² 0.97–0.986) report very high figures. These papers use likes, comments or average daily views as inputs and split randomly by video. Endait et al. 2025 show that with only pre-upload features, R² falls to 0.036. Baselines are usually other models (Linear Regression, Decision Tree), not channel-history rules.

**(c) Content, thumbnails and text.** ViViD (Sarkar et al. 2023, accuracy 56.71%), Jang et al. 2024 (thumbnails, 137 brand channels), Kesharwani et al. 2025 (BERT + metadata), FUSEPOP (Şencan et al. 2026, Korean YouTube Shorts) and Huang et al. 2025 (72 Taiwanese YouTubers, accuracy 65.77%) use pre-upload features. Results are markedly lower than line (b), and none compares with channel-history rules or separates channels during evaluation.

**(d) Multi-channel studies with channel features.** Hoiles et al. 2017 use about 6 million videos from 25,000 channels (R² 0.80). Sargsyan et al. 2025 compare a model with the channel's average half-life on 71 news channels, but the target is the delay to reach half of the views, not whether a video exceeds its usual level. Tyulemissova et al. 2026 use YouNiverse and compare LightGBM with a subscriber-only baseline, but predict at the channel level with random splits.

**Summary.** Line (a) has simple baselines but needs post-upload data. Line (b) reaches high figures thanks to post-upload data and random splits. Line (c) works before upload but has no channel-based baseline. Line (d) is closest, yet no study asks whether the model works for new channels. Our study sits at the intersection of (c) and (d): pre-upload information only, comparison with channel-history rules, and separate evaluation on unseen channels.

**Differences from the closest work**

| Aspect | Tyulemissova et al. 2026 | This study | Difference |
|---|---|---|---|
| Data | YouNiverse, 131,105 channels > 10k subscribers | YouNiverse, channels with 10k–100k subscribers in the upload week | Channel-size range; subscribers taken by week, not at crawl time |
| Prediction unit | Channel (peak weekly view growth; viral top 10%) | The channel's next video | Video level |
| Label | Global, by category | Exceeds the median of the channel's previous k videos | Channel-relative threshold |
| Features | Weekly series statistics (incl. time-to-peak, decay) | Pre-upload information + channel history only | Avoids leakage |
| Baseline | Subscriber-only linear baseline | Channel-history heuristic rules | Baseline close to creators' practice |
| Evaluation | Random 80/20 + 5-fold; temporal split by peak time | By time (seen channels) and by channel — GroupKFold (unseen channels) | Includes unseen channels |

## §4 Research Questions

**RQ1 (as set by the supervisor):** For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

**H0 (unseen channels):** Per-channel accuracy of the ML model **does not differ** from the heuristic rule. **H1:** it differs. Test: paired Wilcoxon signed-rank by channel, two-sided, α = 0.05; repeated for seen channels, with Holm correction for the 2 tests.

**Practical acceptance threshold:** δ = 0.05 for the median paired accuracy difference (ML minus H-maj). A 5-percentage-point gain corresponds to one additional correct prediction per 20 videos for a typical channel. This is a design criterion fixed before the main experiment and has not been validated with users.

**Objective:** measure the difference in predictive performance between a shared model and simple rules, separately for seen and unseen channels.
**Scope:** English-language channels with 10k–100k subscribers in YouNiverse, videos from 2017–2019; thumbnails, video content, likes/comments and YouTube Shorts are **excluded**.

**Primary baseline:** H-maj, fixed before the main experiment because it uses the same history length as the label (see §6). H-last and H-0 are reported descriptively only and are not used to select favourable results.

**Mini-pilot results relevant to the RQ (29/12).** On 10 channels, a minimal LightGBM reached 54.3% accuracy (seen) and 41.5% (unseen), below H-last (60.1% and 55.2%). The sample is too small for inference: with 5 pairs, a two-sided Wilcoxon test cannot reach p < 0.05. We keep the RQ and H0/H1 unchanged. The mini-pilot served to check the pipeline and to inform δ = 0.05 and N = 200 channels per mode (power ≈ 88.8% by simulation, §6), not to draw conclusions.

**Interpretation limit:** view counts in YouNiverse are snapshots at crawl time (Oct–Nov 2019), not views at prediction time. Results are a **retrospective evaluation**, not evidence of real-world pre-upload forecasting.

## §5 Experiment Protocol

### 5.1. Tools, models and reproducible environment

- **Pinned environment** (per `scripts/requirements.txt` and `scripts/README.md`, tested on 28/12/2026): Python 3.11.9, `numpy==2.4.6`, `pandas==3.1.2`, `scipy==1.15.3`, `pyarrow==27.0.0`, `lightgbm==4.6.0`. When the two secondary models are added in Stage 3, a fixed `scikit-learn` version will be pinned in `scripts/requirements.txt` and `notes.md` before the main experiment.
- **Machine learning models:**
  - *Primary model (used for the 2 confirmatory tests in §6.2–§6.3):* **LightGBM** (`objective="binary"`, outputs a continuous probability `score_ml` for ROC-AUC and a binary label `pred_ml = 1[score_ml >= 0.5]`, single-threaded `num_threads=1` for byte-level reproducibility).
  - *Secondary models (descriptive and robustness across model families, not used to select p-values):* **Random Forest** and **Logistic Regression** (`scikit-learn`).
  - No large language model (LLM) is used in any prediction or labelling step.
- **Standardised code and automated tests (`scripts/`):**
  - `scripts/labels_and_heuristics.py`: computes `ref_median`, the `label`, the three baseline rules (`h_maj`, `h_last`, `h_0`) and the same-day upload flag `flag_same_day_uploads`; reviewed and tested through 8 synthetic test cases in `scripts/tests/test_labels_and_heuristics.py` (including the 3 hand-computed cases in `scripts/README.md`, the 2k-history condition, cross-channel leakage checks and handling of missing/negative values).
  - `scripts/compute_metric.py`: per-channel accuracy/F1/AUC, paired Wilcoxon signed-rank, rank-biserial r and Holm correction (`scripts/tests/test_compute_metric.py`).
  - `scripts/mini_pilot.py`: end-to-end pipeline on the original YouNiverse data, reproduced byte-for-byte on 10 channels (`team-synthesis/mini-pilot.md`, `scripts/tests/test_mini_pilot.py`).

### 5.2. Prompt

Not applicable. The experiment uses supervised tabular machine learning and deterministic heuristic rules only; no LLM is used to generate predictions or grade labels.

### 5.3. Data and pipeline *(DG section — draft pending DG update)*

YouNiverse (Horta Ribeiro & West, ICWSM 2021; Zenodo 4650046; version 1.1, license CC BY 4.0). Files used: `df_channels_en.tsv.gz` (6.0 MB), `df_timeseries_en.tsv.gz` (571.1 MB), `yt_metadata_helper.feather` (2,831 MB) — about 3.4 GB in total; the comment files (> 77 GB) and the 13.6 GB text file are not needed unless title/tag features are used (see `data/raw/README.md`). Channel selection: all channels with 10k–100k subscribers in the upload week *[or stratified sampling by category if too large]*. Videos: uploaded 01/2017 – 07/2019 *[to be confirmed]* so that views at crawl time are close to saturation. Label: 1 if views > median views of the **k = [10]** immediately preceding videos of the same channel. Features: duration, category, upload day/time, title/description length, number of tags; channel history (median/mean log-views of the previous k videos, recent rate of exceeding the median, gap between uploads, subscribers in the upload week, channel age).

### 5.4. Automatic labelling and clean-history conditions

- No manual labelling is needed; the binary label y(c,t) ∈ {0, 1} is computed automatically by `scripts/labels_and_heuristics.py:add_labels()` on data sorted by `(channel_id, upload_date, video_id)`:

*ref_median(c,t) = median(v(c,t−k), …, v(c,t−1));   y(c,t) = 1 if v(c,t) > ref_median(c,t), otherwise 0*

  using exactly the k valid preceding videos (`shift(1)`, excluding the target video) and a strict inequality `>` (a value equal to the median is labelled `0`).
- **Missing/invalid values and history length:** any row without k valid preceding videos, or with a missing (`NaN`), negative or non-finite `view_count`, receives `label = NaN` (never a default `0`). Because `H-maj` requires k valid past labels (`require_full_history=True`) and each past label itself needs k preceding videos, the earliest eligible video is the (2k + 1)-th video of a clean consecutive sequence (the **21st** video for k = 10, consistent with §6.1).
- **Same-day uploads:** since `yt_metadata_helper.feather` stores `upload_date` only at day level (`00:00:00`), the order of two videos uploaded on the same day by the same channel cannot be determined. The pipeline uses `flag_same_day_uploads()` and removes every 2k + 1 window containing duplicate upload dates or duplicate/missing `video_id`, logging the number of videos and channels removed at each filtering step.

### 5.5. Number of runs and control of randomness

- A fixed set of **K = 5 seeds** is used for the ML model (consecutive seeds from a base seed, e.g. `20261228..20261232` as in the mini-pilot; seeds fixed for splitting, bagging, feature sampling and `num_threads=1`). The heuristic rules are deterministic and do not depend on the seed.
- In the mini-pilot we report the **median across 5 seeds** (with min–max range) and check per-seed stability (`mini-pilot.md`). In the main experiment we take the **median accuracy across 5 seeds on the same videos of each channel** before computing the paired difference dᵢ, so each mode is tested with Wilcoxon exactly once (consistent with §6.2). The 5 seeds on the same channels are **never** pooled into 5N independent pairs, and seeds are not selected by p-value.

### 5.6. Run order and execution procedure

All configurations run on the same filtered and independently audited set of channels/videos, in four sequential steps:

1. **Input validation and labelling:** verify the SHA-256 of the 3 original YouNiverse files (`data/raw/README.md`), join the 10,000–100,000 subscriber weekly condition, run `add_labels()` and `add_heuristics(require_full_history=True)`, keep clean 2k + 1 windows and run the independent `audit()` function to re-verify every label and rule on the final set.
2. **Splitting into two modes:**
   - *Seen channels (`seen`):* strict temporal split within each channel (max t_train < min t_test).
   - *Unseen channels (`unseen`):* `GroupKFold` on `channel_id` (training and test channels fully disjoint; all imputation, encoding, scaling and hyper-parameter selection are fitted on training folds only).
3. **Training and prediction:** train the primary model (LightGBM) and secondary models (RF, LR) across all K = 5 seeds; write out-of-sample predictions in a standard format (`split, channel_id, video_id, label, pred_ml, score_ml, h_maj, h_last, h_0`) to a new run folder (existing folders are never overwritten).
4. **Evaluation and logging:** run `scripts/compute_metric.py` to produce `channels.csv`, `summary.csv`, `comparisons.csv`; record library versions, parameters, run time and exclusion counts in the log and `notes.md`.

### 5.7. Research ethics

- No human participants are involved and there is no intervention on the live YouTube system.
- All data come from the public YouNiverse v1.1 dataset (Zenodo 4650046, CC BY 4.0 license, fully cited as Horta Ribeiro & West, 2021); no comments or personally identifying viewer data are collected, and no platform protection is circumvented.
- We commit to reporting negative results in full (if H0 is not rejected or ML underperforms the heuristic) and to releasing the code and channel list for replication.

### 5.8. Fair baselines (consistent with §6.1–§6.2 and `scripts/compute_metric.py`)

All ML models and heuristic rules are scored on **the same set of valid test videos** (with 2k clean history videos) within the same `seen`/`unseen` mode, without access to any future variable:

- **`H-maj` (primary baseline — fixed in advance for the 2 confirmatory tests + Holm in §6.2–§6.3):** predicts `1` if at least 50% of exactly the k preceding labels of the same channel are `1` (2 · Σ y(c,t−j) ≥ k, j = 1…k, computed with integer sums in `labels_and_heuristics.py` to avoid floating-point error), otherwise `0`. Chosen as the primary baseline because it uses the same history length k as the label definition.
- **`H-last` (secondary baseline, descriptive only):** repeats the label of the channel's immediately preceding video (ŷ(c,t) = y(c,t−1)).
- **`H-0` (secondary baseline, descriptive only — aligned with §6.1 and `compute_metric.py`):** a constant rule that **always predicts `0`** ("does not exceed the median"). This convention matches the `h_0 == 0` check in `scripts/compute_metric.py`, avoids ambiguity when the majority class varies across channels/folds, and fits the strict `>` inequality on right-skewed view distributions (the mini-pilot observed a class-1 rate of 43.6% on seen and 45.0% on unseen). A majority-class rule learned from training data, if needed, will be a separate exploratory analysis.

### 5.9. Non-self-confirming metrics and leakage guards

- Per-channel accuracy (primary metric), class-1 F1 and ROC-AUC (secondary metrics) are all computed on labels derived directly from the real `view_count` in the original data; no model or LLM is used as a judge.
- **Automated checks before training:** assertions strictly exclude all post-upload fields of the target video (`view_count`, `like_count`, `dislike_count`, `comment_count`), never use `subscribers_cc` at crawl time as a feature or filter, and never use statistics computed on the test set.
- **Retrospective scope:** because the `view_count` of both the target video and the k history videos in YouNiverse is a snapshot at the late-2019 crawl date (there is no daily view series per video), all view-history features and past labels are explicitly reported as a **retrospective evaluation** (consistent with §6.1 and `mini-pilot.md`) and are not over-interpreted as real-time pre-upload deployment performance.

### 5.10. Failure classification (`fail_type`) and stopping rule

- **Failure classification:** every error or exclusion during the run receives a fixed `fail_type` code in the log, summarised in `notes.md`:
  - `DATA_INTEGRITY`: wrong SHA-256 of an original file, missing required columns, date parsing errors, or missing/negative/non-finite `view_count`.
  - `HISTORY_INCOMPLETE`: channel or video without 2k consecutive history videos within 10k–100k subscribers.
  - `AMBIGUOUS_ORDER`: duplicate `upload_date` among videos in the same 2k + 1 window of a channel (detected by `flag_same_day_uploads()`).
  - `SPLIT_LEAKAGE`: violation of the time cut-off (`max_train >= min_test`), duplicate `video_id`, or channels shared between training and the unseen test — the program stops with `ValueError`.
  - `MODEL_RUNTIME`: training error, out-of-memory (OOM) or time-limit overrun.
  - `METRIC_UNDEFINED`: a test channel with only one class (ROC-AUC undefined) or 2TP + FP + FN = 0 (F1 left as `N/A` per §6.2, never replaced by 0).
- **Stopping rule:** run all N valid channels (after fixing sample size and δ per §6.4) × K = 5 seeds for both `seen` and `unseen`. No early stopping when p < 0.05 is observed, and no channels or seeds are added or removed after seeing test results. Any scope change due to hardware limits (e.g. stratified sampling) must be recorded as an amendment in `notes.md` before re-running.

## §6 Evaluation Plan

### 6.1. Unit of comparison and test set

Each video has one out-of-sample prediction per method in each mode. For seen channels, testing is done only on the period after the channel's own training period. For unseen channels, out-of-fold predictions from GroupKFold by channel are pooled. Videos of test channels are never used to fit the model, preprocessing or hyper-parameters. New-channel history is used as input only when it is actually observable at prediction time.

LightGBM, H-maj, H-last and H-0 are evaluated on the same videos. H-0 is fixed at 0 as in the mini-pilot, measuring the performance of always predicting "not above the median" without estimating class proportions. The main analysis uses k = 10. H-maj needs k past labels, each requiring k earlier videos; with complete history, the earliest eligible video is the 21st. Rows without sufficient history are removed before scoring, and the numbers of videos and channels removed are reported. The availability time of every feature and past label is checked. Views at crawl date may contain information from after the target video's upload. When history observation times are missing, the analysis is explicitly labelled retrospective and no conclusion is drawn about pre-upload deployment.

### 6.2. Metrics and baselines

Accuracy for each channel is the number of correct predictions divided by the number of test videos of that channel. Each channel contributes one pair of scores regardless of its number of videos. We report the number of channels, the number of videos, and the mean and median per-channel accuracy of each method. Class-1 F1 is reported per channel (N/A if 2TP + FP + FN = 0). ML AUC uses continuous scores on channels with both classes. The number of channels for which each secondary metric is computable is reported; N/A is never replaced by 0.

H-maj is the primary baseline because it uses the same history length as the label. In the main experiment, the median accuracy across 5 seeds on the same videos of each channel is taken before computing differences, so each mode is tested once. H-last, H-0 and secondary models are descriptive; the baseline is not chosen by p-value. If the team wishes to test all three rules confirmatorily, §3 and the scripts must be changed before analysis, with Holm applied to six comparisons.

### 6.3. Hypothesis testing and practical significance

In each mode, let dᵢ = accuracy(ML) − accuracy(H-maj) on the same channel i. Independence between channels and symmetry of differences are checked. Under the symmetry assumption, H0 states that the distribution of differences is centred at 0 and H1 that it is not. A two-sided Wilcoxon signed-rank test is used. If differences are clearly asymmetric, the interpretation limits are reported and a sign test is used as a cross-check. Because channels share fold-level models, inference is conditional on the splitting and training procedure.

We report the median d over all channels, the number of non-zero pairs, W, the raw p-value, the Holm-adjusted p-value and the paired rank-biserial r = (T⁺ − T⁻)/(T⁺ + T⁻). Pairs with d = 0 are dropped from ranking; ties receive average ranks. If all differences are 0, W = 0 and p = 1 by convention and r is undefined. Exact sign-flip enumeration is used up to 16 non-zero pairs, then a normal approximation with tie correction. The approximation is reported explicitly for small samples.

H0 is rejected when the Holm-adjusted p < 0.05. ML is concluded to give a practically meaningful improvement in a mode only when the effect is positive and the median d reaches the pre-registered threshold δ > 0. If H0 is not rejected, we report insufficient evidence of a difference. A claim of equivalence would require a margin and a separate test.

### 6.4. Sample size and sensitivity

The data check on 28/12 found 110,999 channels with at least one video meeting the weekly condition and 73,041 channels with at least 21 such rows ([counting method](https://github.com/letuankiet-04/ContentPilot/blob/main/data/raw/README.md)). These are preliminary upper bounds under the in-period filtering convention, not the number of test pairs. The [retrospective mini-pilot](https://github.com/letuankiet-04/ContentPilot/blob/main/team-synthesis/mini-pilot.md) used 381 training videos, 236 test videos on 5 seen channels and 151 on 5 unseen channels. Across 5 seeds on the same sample, the median over seeds of the median per-channel accuracy difference (LightGBM minus H-maj) was 0 and −5 percentage points respectively. The median sample standard deviation of differences was 11.68 and 3.27 percentage points, and the median number of ties was 1 and 0. The small sample and crawl-date views allow only a retrospective feasibility assessment. The target is **N = 200 valid evaluation channels per mode**, including ties. N is not multiplied by the number of seeds. The channel list is fixed with a fixed seed before looking at scores, and the number of eligible channels in each mode is reported. If fewer are available, all valid channels are used and the analysis is labelled exploratory.

The [power simulation](https://github.com/letuankiet-04/ContentPilot/blob/main/scripts/power_analysis.py) uses 10,000 replications per scenario, a two-sided Wilcoxon test and Holm across the two modes. Channel differences are assumed independent, normally distributed before rounding to steps of 0.05 and truncated to [−1, 1]. One mode is shifted by +0.05 and the other by 0. With an assumed SD of 0.20 (higher than both pilot SDs), the rejection rate in the shifted mode is 46.70%, 66.66%, 79.62% and 88.76% for N = 80, 120, 160 and 200. N = 200 is chosen to exceed the 80% target on this grid. The Monte Carlo standard error at N = 200 is about 0.32 percentage points. If the SD rises to 0.25, power drops to 70.22%. This power reflects the ability to detect a statistical difference and does not guarantee that the observed median reaches δ. Dependence from shared models across channels may change the power.

Sensitivity is reported for k = 5, 10, 20 on the common set of videos with sufficient history, and for the two thresholds δ − ε and δ + ε, where ε = min(0.05, δ/2, (1 − δ)/2) with 0 < δ < 1. Any reversal of conclusions is stated explicitly. Subgroups by the channel's category_cc are defined in advance (missing values form a separate group), with the number of channels and the median difference reported per group. Any unplanned analysis is labelled exploratory. Secondary results never replace the main conclusion.

## §7 Threats to Validity

| Type | Threat | Mechanism | Mitigation |
|---|---|---|---|
| **Construct** | **Views are a late-2019 crawl snapshot (retrospective snapshot)** | Earlier videos may keep accumulating views after the target video's prediction date; videos uploaded close to the crawl date are not yet saturated. The label y, view-history features and `H-maj`/`H-last` are all affected. | Restrict target videos to uploads up to `31/07/2019` (at least ~3 months before the Oct–Nov 2019 crawl); compare ML and heuristics on the same videos; **explicitly declare the retrospective scope** and do not generalise to real-time pre-upload forecasting. |
| **Construct** | **Weekly subscriber timestamp offset in `df_timeseries_en.tsv.gz`** | Weekly timestamps fall at 23:00 Sunday or 00:00–01:00 Monday; it is not fully verified whether they represent the start or end of the week; if end-of-week, they may contain a few days after upload. | Normalise the week key to the nearest Monday without filling missing weeks; run a sensitivity check using the last fully completed week before upload (`t - 1 week`) when `subs` is used as a feature. |
| **Construct** | **Sensitivity to window length k and the binary label convention** | The choice of k = 10 and the strict `>` inequality may change label noise and the advantage of history-based rules. | Fix k = 10 for the main analysis before running and report a mandatory sensitivity analysis with k ∈ {5, 10, 20} on the same set of videos with sufficient history (§6.4). |
| **Internal** | **Future-information leakage through features, splitting or preprocessing** | Using the target video's likes/comments/views, `subscribers_cc` at crawl time, the same channel in training and the unseen test, or normalisation/tuning on the full data would artificially inflate ML accuracy. | Strict temporal split (`max_train < min_test`) for `seen` and `GroupKFold` by `channel_id` for `unseen`; preprocessing and hyper-parameter selection inside training folds; automated checks via `audit()` and unit tests (`scripts/tests/`). |
| **Internal** | **Ambiguous order when several videos are uploaded on the same day** | `yt_metadata_helper.feather` only has the upload date (`00:00:00`); sorting by `video_id` does not guarantee the real upload order of two same-day videos, which can bias `ref_median` and `h_last`. | Use `flag_same_day_uploads()` to detect and remove every 2k + 1 window containing duplicate upload dates within a channel; report the number of rows/channels removed. |
| **Internal** | **No text/image features in the light metadata file** | `yt_metadata_helper.feather` has no title, description, tags or thumbnail; the ML model may be weaker than optimal if it uses only structural and channel-history features. | State that the non-text feature set is a fair and reproducible baseline configuration; if title/description length or tag counts from `yt_metadata_en.jsonl.gz` (13.6 GB) are added, pre-register them as a separate comparison branch on the same channels. |
| **External** | **Language, period (2017–2019) and platform-format limits** | YouNiverse covers only English-language channels before late 2019 (before YouTube Shorts became widespread and recommendation changes after 2020) and is biased toward SocialBlade-ranked channels. | Limit conclusions to English-language 10k–100k channels in 2017–2019 (no generalisation to Shorts or today's ecosystem); report breakdowns by pre-defined `category_cc` subgroups. |
| **External** | **Survivorship and activity bias** | Requiring a clean sequence of ≥ 21 videos within 10k–100k subscribers (and enough videos in both periods for `seen`) excludes new, infrequently posting or deleted channels. | Publish the full filtering funnel of channels/videos at each step (136,470 → 110,999 → 73,041 → final N) and limit interpretation to steadily active channels. |
| **Conclusion** | **Multiple testing and post-hoc selection of results** | Testing many heuristic rules, secondary models, seeds and subgroups at once inflates Type I error. | Pre-register exactly **2 confirmatory tests** (LightGBM vs `H-maj` for `seen` and `unseen`) with **Holm** correction (α = 0.05); all other comparisons (`H-last`, `H-0`, RF/LR, `category_cc`) are descriptive/exploratory; run 5 fixed seeds and report the median across seeds, never pooling into 5N independent pairs. |
| **Conclusion** | **Low power, asymmetric differences dᵢ and the threshold δ** | A small sample (e.g. the 5-channel-per-group mini-pilot, minimum attainable p = 0.0625) lacks power to detect real differences; strongly skewed dᵢ weakens the interpretation of the Wilcoxon median. | Fix δ > 0 and simulate power (target ≥ 0.80, accounting for ties) before the main experiment (§6.4); cross-check with a sign test if dᵢ is clearly asymmetric; report sensitivity at δ ± ε and label the analysis exploratory if the sample is insufficient. |

## §8 Timeline, Responsibilities and Cost

| Stage | Tasks | Responsible | Milestone |
|---|---|---|---|
| 2 | Individual rq-checks, rq-validation, YouNiverse download, 10-channel mini-pilot | Whole team; Đơn downloaded data and ran the mini-pilot | Completed 29/12/2026 |
| 3 | Fix δ = 0.05, N = 200 channels/mode, H-0 always predicts 0 (done 29/12); proposal.md v1.0; proposal_en.docx (≤ 10 pages, supervisor template); 6 slides; AI commitment page; tag `proposal-v1` | PL assembles and submits; MS fixes δ, N; RW + PL prepare slides | 30/12/2026 (internal) · *[supervisor deadline]* |
| 4 | Build the full dataset and pre-upload features; run LightGBM/RF/LR and the 3 rules on seen and unseen channels | DG (data), LR (models) | *[supervisor milestone]* |
| 5 | Statistics (Wilcoxon, Holm, r), sensitivity analysis for k = 5, 20 | MS | *[supervisor milestone]* |
| 6 | Write the report and final defence slides | RW, PL | *[supervisor milestone]* |

**Roles:** PL Lê Tuấn Kiệt (coordination, §1, §4, §8, assembly); DG Đặng Hồng Phước (data, §5.3); LR Cao Trần Anh Khoa (models, §5, §7); MS Vũ Tiến Đơn (statistics, §6); RW Nguyễn Phan Huy Bách (§2–§3, report writing). Reassignments during absences are recorded in `notes.md`.

**Cost:** 0 USD in API fees. Resources: ≈ 3.4 GB YouNiverse download (13.6 GB more if text features are used), personal computers/Colab.
**Contingency:** if the full data cannot be downloaded → stratified sampling of channels (via amendment); fallback dataset: self-collected via YouTube Data API v3 (only via amendment).
