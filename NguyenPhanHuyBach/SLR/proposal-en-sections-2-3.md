# ContentPilot · Proposed English text for §§2–3

For integration into [proposal_en.md](../../team-synthesis/proposal_en.md) by Lê Tuấn Kiệt. Replace the text from §2 up to, but excluding, §4. This draft follows the [scope comparison](../../team-synthesis/scope-traceability.md) and the proposed evaluation in [Vietnamese §§6.1–6.3](../../team-synthesis/proposal.md). It awaits team and supervisor review. The English evaluation section still describes the earlier design.

## §2 Problem Statement

An agency managing several YouTube channels must choose a topic, a duration band and a weekday for each channel’s next video. For the same topic, the team might consider a shorter video on Tuesday or a longer one at the weekend. To score such options, ContentPilot needs to know whether learning across channels helps distinguish videos that outperform a channel’s usual level better than a rule based on that channel’s own history. This matters particularly when the agency takes on a channel with an upload history that contributed no training data.

The proposed population comprises English-language channels in YouNiverse with 10,000–100,000 subscribers in the last completed week before publication. Under the proposed return to the v2 registration, a video receives a positive label if its view count **exceeds** the median for the same channel’s 20 immediately preceding videos. Ties receive a negative label. Windows of 10 and 40 videos serve as sensitivity checks. Only the option actually published has an observed outcome. Even good historical predictions cannot tell us how many views a video would have received under a different topic, duration or weekday.

We propose to compare two approaches to scoring options. P1 is logistic regression and P2 uses gradient-boosted trees implemented in LightGBM. Both learn across channels. R1 favours a topic that performed well recently on the channel, while R2 favours familiar duration bands and posting days. Validation selects one model P and one rule R. We then fix the pair and compare them on the same test videos. H-maj, H-last, H-0 and the historical positive-label rate are supplementary baselines. A rule based solely on past labels assigns the same score to every option at a given decision time.

The proposed primary measure is macro ROC-AUC across channels. We calculate ROC-AUC for each channel with both classes and give these channels equal weight. This measures how well a method ranks positive videos above negative ones within a channel. If P meets the proposed adoption criteria in §6.2 on both seen and held-out channels, the result would support further evaluation of a shared model for the application. A gain confined to seen channels would not establish transfer to new ones. A small or uncertain gain would support retaining R or withholding suggestions. Retrospective results alone cannot justify deploying a pre-publication predictor.

## §3 Related Work

### 3.1. What counts as a successful video?

Channel scale and the performance of a video relative to expectations address different questions. [Tyulemissova et al. (2026)](https://doi.org/10.3390/make8090272) used YouNiverse to predict channel growth and identify the top channels in each category. Their sample had a lower bound of over 10,000 subscribers, but the study did not isolate the 10,000–100,000 range for next-video prediction. A subscriber-only baseline shows what channel size can explain (Tables 9–10). It does not tell us whether a particular option fits a channel’s history.

Even at video level, views, average percentage watched and responses per view capture different phenomena. [Wu et al. (2018)](https://arxiv.org/abs/1709.02541) predicted average percentage watched in the first 30 days and a duration-adjusted engagement measure (§4.1). A video can retain its viewers yet reach fewer people than usual. In ContentPilot the reference is the median **view count** of preceding videos.

### 3.2. Is channel history an input, a reference level or a baseline?

| Role | Evidence and limits of the comparison |
|---|---|
| Model input | [Huang et al. (2025)](https://www.joebm.com/vol13/JOEBM-V13N4-896.pdf) used the mean views of the previous three videos to predict one of three view-count classes. Tables 2–3 evaluate the model and feature ablations. Using history as input does not measure the gain over a standalone history rule. |
| Reference level | [Ebbing et al. (2026)](https://doi.org/10.3390/info17090907) compared age-adjusted view rank with the mean rank of up to five preceding videos. The deviation helped explain the interval until the next upload (§3). ContentPilot uses history to define the target video’s own label. |
| Direct comparator | [Sargsyan et al. (2025 author manuscript)](https://arxiv.org/abs/2507.21187) used a channel’s average time to reach half of its videos’ first 24 hours of views to classify videos as early or late. On Dataset A, the rule achieved 71.35% accuracy and XGBoost achieved 82.51% (Table 1, §6.1, Table 4). This comparison concerns how quickly views accumulate. |

History can play several roles in one study. Wu et al. used engagement statistics from earlier videos as features and compared a shared model with channel-specific models (Table 3, Figure 7). To measure the gain from a shared model over a history rule, R must also score each option under the same information constraints. H-last repeats the previous label and cannot distinguish between two plans for the same video.

### 3.3. When are inputs and outcomes observed?

Having a video edit available differs from choosing a topic. [Le et al. (2025)](https://doi.org/10.1016/j.entcom.2025.100934) describe EnTube, which uses titles, tags, thumbnails, audio and video content to classify engagement. Some inputs are available only after production. We could verify only the abstract and preview, leaving the split and outcome measurement time uncertain.

After publication, even one day of observation changes the task. [Xu et al. (2025)](https://openaccess.thecvf.com/content/CVPR2025/papers/Xu_SMTPD_A_New_Benchmark_for_Temporal_Prediction_of_Social_Media_CVPR_2025_paper.pdf) tracked daily observations in SMTPD and transformed cumulative views into the score log₂(1 + views / days). At day 30, the same model achieved an MAE on this scale of 0.732 with the first-day signal and 1.563 without it (Equation 1, Table 4). Removing that signal does not establish that every other field was available before publication.

In YouNiverse, an earlier video’s view count at collection can include views accumulated after the target video appeared. Sorting by publication date preserves this future information. The taxonomy of [Kapoor and Narayanan (2023)](https://doi.org/10.1016/j.patter.2023.100804) distinguishes feature availability from the temporal ordering of data splits (L2, L3.1–3.2).

- **Branch A** compares methods retrospectively using a snapshot taken at collection. Videos differ in age.
- **Branch B** retains snapshot labels but restricts both models and rules to information available before the publication date. Titles and tags may have been edited, so their versions need verification before use.
- **Branch C** is conditional on measuring views at a common video age. At prediction time, every video in the history window must have reached that age and its measurement must already be available. The target video’s outcome is measured later.

### 3.4. Does the model transfer to new channels in a future period?

Temporal splits and channel holdouts address different sources of error. In Wu et al. (2018), 66% of test channels appeared in training (§4.1). This quantifies overlap without measuring performance separately for each group. [Muttakee (2026)](https://doi.org/10.65136/ejbm.v11i4.296) held out each of 11 English-teaching channels in turn. For a label based on total likes and comments, logistic regression achieved an AUC of 0.804 under stratified cross-validation and 0.685 under leave-one-channel-out evaluation (Table 7). These two cross-sectional splits do not compare both groups in the same future period.

Two additional studies illustrate why identifiers and splits matter. The preprint by [Malegaonkar et al. (2026)](https://www.preprints.org/manuscript/202612.1090) reports separate results for previously observed and new channel names in a temporal test set. Names may coincide or change, and the target is the like-to-view ratio of videos that reached the trending list (§2, Table 10). On TikTok, [Hosain et al. (2026)](https://doi.org/10.51542/ijscia.v7i6.12) analysed 112 **posts** from previously unseen creators within the chronological test set. Creator-disjoint cross-validation was a separate experiment (§8.7). ContentPilot must verify both chronological ordering and exclusion of held-out channels from training. GroupKFold alone does not establish that training data precede the test period.

### 3.5. Research gap

We reviewed the 34 studies in the main synthesis and examined supplementary sources separately through 1 January 2027. For YouTube channels with 10,000–100,000 subscribers, the open question is whether a shared model outperforms a strong history rule when predicting whether the next video will exceed that channel’s recent median view count. We could not verify a study that made this comparison and reported separate results for seen and held-out channels in the same test period after the training cutoff. Search coverage is limited and we lack the full text of EnTube.

The proposed contribution is to test how much a shared model adds over a rule selected on validation data. Each branch supports conclusions only for the measurement times and information actually observed in that branch.
