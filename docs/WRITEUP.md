# Same Weights, Different Scores: Evaluation Variability, Action Horizon, and Failure Modes of a π0.5-DROID Policy

An Empirical Study on the Nebius × Positronic Physical AI Competition Benchmark

Sanja Damjanovic

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).

**Abstract**

H15 denotes an empty policy query, which executes the native 15 commands (1.0 s). H8 denotes the query `horizon_sec=0.5333333333333333`, which keeps 8 commands. We report five official evaluations of one π0.5-DROID joint-position policy on `competition.sim_stage_2_v5` (210 tasks). After the 2 December 2026 simulator update, two H15 runs of the same image scored 0.3778 and 0.3575. An exact McNemar test gives a nominal task-level p-value of 0.7608 (kappa 0.534). Forty-three of 210 tasks changed binary outcome. Across three historical H15 runs, a set that includes one run from before that update, 115 tasks never succeeded and 39 succeeded in every run. One H8 run of the same image scored 0.2889, which is 0.0889 below the 4 December H15 total (23.5%). The matched counts are 41 tasks succeeding in both runs, 29 in H15 only, 12 in H8 only, and 128 in neither (exact McNemar nominal p = 0.0115, kappa 0.532). In 48 unsuccessful household episodes from the 1 December submission, pre-grasp pose is the largest phase label, at 21 of 48 (43.8%). A source rebuild scored 0.3373 and stood at Combined rank 40 on 14 December 2026. Behavioral equivalence of that rebuild and the earlier image was not established.

## 1. How reliable is a single VLA evaluation?

Leaderboards report one number for a policy. A team then treats a later change as real when the number moves. The movement can come from the policy, from the executed horizon, from the simulator, or from a new draw of the same setup.

π0 and π0.5 predict chunks of actions and execute them in closed loop [1, 2]. RT-2 and OpenVLA established the broader vision-language-action setting [3, 4]. The checkpoint in this study is a DROID joint-position policy in the π0.5 family, served by OpenPI, with a PaliGemma tokenizer [5, 6]. The contribution here is the evaluation record: repeated official scores, one horizon contrast, a household failure audit, and a pinned source build.

## 2. Benchmark, policy, and evaluation methodology

The eval is `competition.sim_stage_2_v5`. It has four parts: MolmoSpaces household (50 episodes), MolmoSpaces laboratory (55), RoboLab stage 2 (50), and RoboLab laboratory (55). Each part returns a primary. The catalog Total is the mean of two pools. A pool is the episode-weighted mean of the two primaries in that simulator. For the E17 part primaries, the mean of the two pools equals the official primary, 0.3373. Appendix B gives the unrounded arithmetic. The CSV retains the full value.

The server command is `droid_jointpos`. The OpenPI config name is `pi05_droid_jointpos`. The checkpoint URI is the simeval joint-position object named in that config. It is not claimed to be the CoRL base checkpoint. The action is an absolute joint position with a binarized grip. The model emits 15 commands at 15 Hz. H15, an empty policy query, keeps those 15 commands (1.0 s). H8, the query `horizon_sec=0.5333333333333333`, keeps indexes 0 through 7 (8 commands). The query does not change the weights.

Five official runs are in `data/stage2_v5_runs.csv`.

| Run | Submission | Image group | Query | Catalog Total |
| --- | --- | --- | --- | ---: |
| 1 Dec H15 | `18d99ba9086d6570` | organizer pin | empty | 0.3290 |
| 4 Dec H15 | `6b85fb54410dc064` | organizer pin | empty | 0.3778 |
| 7 Dec H15 | `271447be2afd1153` | organizer pin | empty | 0.3575 |
| H8 | `4f1adce23a382fa4` | organizer pin | 8 commands | 0.2889 |
| E17 | `4a70bf933c0392ad` | source rebuild | empty | 0.3373 |

The organizer image digest is `sha256:3102f94e34914f1477689ad12d72fe727690733edd5f8c6885d48f81fda5c3e8`. The E17 digest is `sha256:0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b`.

On 2 December 2026 at 17:14 UTC, the organizers stated that both simulators began sending an empty embodiment descriptor. Before that time, MolmoSpaces sent `remote.molmo_spaces.droid` and RoboLab sent `remote.robolab.droid` [7]. The 1 December parts started at 18:18 UTC on 1 December, before that notice. The 4 December, 7 December, and E17 runs started after it. The organizers also wrote that a score from before a change and a score from after it do not always compare. This study therefore labels 1 December as historical and potentially non-comparable. Post-update comparisons are reported separately. No simulator version identifier was stored in the result files used here, so the descriptor change is the published condition that falls between 1 December and 4 December. Other changes in the same notice were already dated before 1 December.

Task pairing uses the task id. Each task has one trial in a run. Result files do not contain a policy sampling seed. The rules state that the two shoulder cameras are ordered at random on each run. That order is not in the result files. Shared run-level conditions, including the machine and a camera-order draw, may induce dependence among tasks in one evaluation.

Paired binary outcomes use an exact McNemar test [8]. Kappa summarizes agreement of the two outcomes [9]. The resulting p-value is nominal at the task level, because the test treats discordant tasks as independent and shared run-level conditions may induce dependence. A non-significant nominal p-value is not evidence that two runs are equivalent. Holm adjustment is reported for exploratory families of tables. The same H8 run appears in more than one comparison, so those comparisons are not separate replications.

The run is the unit for a repeated evaluation of a whole policy. This study has three historical H15 runs of the organizer image, one H8 run, and one scored rebuild.

![Five evaluation totals](../figures/score_dotplot.svg)

Figure 1. Catalog totals for the five runs. The open marker is 1 December, before the published 2 December simulator change. Filled circles are later empty-query runs of the organizer image. The square is H8 on that image. The diamond is the E17 image. The vertical axis is Catalog Total. The figure has no uncertainty band.

![Graded simulator pools](../figures/simulator_comparison.svg)

Figure 2. Graded simulator pools for the same five runs. A pool is the episode-weighted mean of two part primaries. These bars are not binary success rates. The starred label is 1 December, before the published simulator change. Labels use three decimal places. Full values are in `data/stage2_v5_runs.csv`.

## 3. Repeated evaluation variability

The post-update same-image H15 comparison is 4 December (0.3778) and 7 December (0.3575). The later total is lower by 0.0202. On 210 tasks, both succeed on 47, only the earlier run succeeds on 23, only the later run succeeds on 20, and both fail on 120. Kappa is 0.534. The exact McNemar nominal task-level p-value is 0.7608.

A stratified paired bootstrap of the catalog difference, 7 December minus 4 December, used 10000 draws, Python `random.Random`, and seed 20261214. Episodes were resampled with replacement inside each part, and the same draw was used for both runs. The 0-based indexes 250 and 9750 of the sorted differences are −0.0778 and 0.0385. The interval includes zero. It also includes differences larger than the observed gap. The interval is conditional on these two runs and this task list. It is not a confidence interval for a future policy run.

The three historical H15 totals, which include the 1 December run, have mean 0.3548, range width 0.0488, and sample standard deviation 0.0245. The standard deviation describes these three numbers. It is not a standard error for a future run, and it is not an evaluation noise floor. Because 1 December may sit under a different simulator condition, this historical range is separate from the post-update comparison above.

![Empty-query totals](../figures/no_query_variability.svg)

Figure 3. Empty-query catalog totals. The shaded band is the historical observed range of the three organizer-image H15 totals. It is not a confidence interval. The open marker is 1 December, before the published 2 December simulator change. The diamond is the E17 image.

The post-update pair is the first row. The other two rows are historical comparisons that include 1 December. Exact McNemar nominal task-level p-values are in the last column.

| Pair | Both | Only earlier | Only later | Both fail | Kappa | Nominal p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 Dec vs 7 Dec, post-update | 47 | 23 | 20 | 120 | 0.534 | 0.7608 |
| 1 Dec vs 4 Dec, historical | 47 | 12 | 23 | 128 | 0.610 | 0.0895 |
| 1 Dec vs 7 Dec, historical | 46 | 13 | 21 | 130 | 0.615 | 0.2295 |

The 1 December rows cross the published descriptor change. None of these probabilities is a proof of equivalence.

![Paired outcomes](../figures/paired_outcomes.svg)

Figure 4. Paired binary outcomes on 210 tasks. Panel A is post-update H15, 4 December versus 7 December: 47, 23, 20, and 120. Panel B is 4 December H15 versus H8: 41, 29, 12, and 128. The order in both panels is both succeed, first run only, second run only, and both fail. Each McNemar p-value is nominal and conditional on the observed evaluations.

For an exploratory family of two post-update, same-image overall tables (H8 versus 4 December, and 4 December versus 7 December), the Holm-adjusted nominal p-values are 0.0230 and 0.7608. A second exploratory family of four overall tables gives Holm values 0.0460, 0.2686, 0.4590, and 0.7608. The second family includes the historical 1 December run.

Of 210 tasks in those three historical runs, 115 succeeded in zero runs, 33 in one, 23 in two, and 39 in all three. The post-update pair alone has 120 tasks succeeding in neither run, 43 in one run, and 47 in both. Aggregate rates conceal that split. Two runs can share a success count and still succeed on different tasks.

![Task stability](../figures/task_stability.svg)

Figure 5. Task stability. Panel A is the three historical H15 runs and includes 1 December, before the published 2 December simulator change. The counts are 115, 33, 23, and 39 of 210. Panel B is the post-update pair only. The counts are 120, 43, and 47 of 210. Labels show the share of that panel.

Shared run-level conditions may induce dependence among tasks in one evaluation. The task counts describe these runs.

## 4. Action-execution horizon comparison

H8 is submission `4f1adce23a382fa4`. It uses the organizer image and the 8-command query. The task-level table exists for the comparison with 4 December H15 only. The H8 success vector was not retained, so matched tables against 1 December, 7 December, and E17 cannot be computed from the files that remain. Catalog totals and binary success counts can still be compared, because those aggregates were recorded. The binary count for E17 is incomplete: the RoboLab stage success count was not stored.

| H15 run | Same image | Task table | Catalog difference (H8 − H15) | Binary rate difference |
| --- | --- | --- | --- | ---: |
| 1 Dec, historical | yes | no | −0.0401 | −2.9 percentage points (53 vs 59) |
| 4 Dec, post-update | yes | yes | −0.0889 | −8.1 percentage points (53 vs 70) |
| 7 Dec, post-update | yes | no | −0.0687 | −6.7 percentage points (53 vs 67) |
| E17, other image | no | no | −0.0484 | not available |

The 4 December table is the only matched horizon contrast, and it is a post-update same-image comparison. Figure 4 gives those matched counts. Relative to that H15 total, the catalog difference is −23.5%. Part primaries moved by different amounts. The RoboLab laboratory binary count went from 25 successes to 14, and the discordant cells in that part are 11 and 0. RoboLab stage binary success went from 14 to 15, while its graded primary still fell. Household binary success went from 2 to 1. The 1 December row is a historical comparison. The E17 row uses a different image.

![Horizon comparison](../figures/horizon_comparison.svg)

Figure 6. The 4 December horizon comparison on the organizer image. Panel A is the graded part primary. Panel B is the binary success count. A decimal and a fraction are not the same quantity. Graded labels use three decimal places. Full values are in `data/stage2_v5_runs.csv`.

The Holm value 0.0230 belongs to the two-test post-update family defined above. It is a nominal task-level adjustment, not a universal threshold, and the H8 run is not replicated. One H8 run does not identify a horizon effect that would appear under a new seed, a new camera order, or a new image.

A shorter chunk implies more policy calls for the same executed duration, and the competition clock runs during a call. Official call counts were not stored. The call-count account is a possible mechanism. It is not a measured cause.

## 5. Household task reliability and failure taxonomy

The household part is 50 tasks. Each of the three historical H15 runs scored 0.0400, which is 2 successes. The separate H8 run scored 0.0200, which is 1 success. Across the three H15 runs, 45 tasks never succeeded, 4 succeeded once, 1 succeeded twice, and 0 succeeded three times. Five H15 tasks therefore succeeded at least once, and no household task succeeded in every H15 run. The matching 2-of-50 rates hide a change in which tasks succeeded. This count includes the historical 1 December run and does not include H8.

![Household reliability](../figures/household_reliability.svg)

Figure 7. Household tasks across the three H15 runs. The count includes 1 December, before the published 2 December simulator change. H8 is not included. Labels show the count and its share of 50 tasks.

The failure labels belong only to submission `18d99ba9086d6570`, the 1 December H15 run. They are not labels for later runs or for E17. The audit covers 48 unsuccessful household episodes. The earliest-phase counts are: pre-grasp pose 21, missed contact 8, wrong object 8, slip or failed lift 8, gripper closure 1, transport 1, and placement or release 1. The sum is 48. Pre-grasp pose is the largest category, at 21 of 48 (43.8%). It is not a majority. A Clopper-Pearson 95% interval for 21 of 48 independent Bernoulli trials is 0.2948 to 0.5882. The audit records one annotator on one run, so that independence does not hold. The interval describes the binomial model. It is not a prediction for another audit.

Primary-mode counts on the same 48 episodes are: unknown 12, handle alignment 6, lost visibility 5, bad height 4, initial visibility 4, unintended contact 4, bad orientation 4, failed lift 4, wrong target 4, and bad placement 1. Unknown is the largest primary mode. Open failures are handle alignment on 4 of 4. These modes are labels for the note, not demonstrated causes.

The household failure analysis was based on manual video review and annotation performed by the author. The author personally reviewed the failure videos and annotated the first observable failure events. AI-assisted tools were subsequently used to organize, categorize, and analyze the author's observations. The analysis was conducted by a single human annotator, without independent secondary annotation or inter-rater reliability assessment. Consequently, the resulting failure taxonomy and phase distributions should be interpreted as exploratory diagnostic findings rather than independently validated ground-truth labels.

Ambiguous identities were resolved from scene cues already in the notes. The two "pick up the bowl" episodes were separated by object neighborhood, and the two spoon episodes were separated the same way. The phase is the earliest labeled failure, not an inferred internal state of the policy. No new video review was done for this paper.

Five episodes keep the phase label "slip or failed lift" where the note does not fully support a slip or a failed lift: benchmarks 173, 319, 561, 659, and 895. The audit leaves those labels as written. Excluding those five labels leaves 43 episodes. Slip or failed lift falls from 8 to 3. Pre-grasp pose remains 21 of 43 (48.8%) and remains the largest category. It is still not a majority. The other phase counts are unchanged.

![Earliest failure phase](../figures/household_failure_phases.svg)

Figure 8. Earliest failure phase for the 48 unsuccessful household episodes of submission `18d99ba9086d6570`.

H8's losses cannot be placed on this stability distribution. The H8 task identities were not retained.

## 6. Source-based deployment and reproducibility

E17 builds the server from public Positronic commit `6dd1b5b50f51fd304596469072c096f5fe87f178` and the submitted recipe. The OpenPI tree in the runtime base is commit `00f1f4e6f26ce041972864b505e5dd2dafc19246`. The base image is `positro/openpi-base@sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29`. The submitted image is `docker.io/sanya2025/pi05-droid-e17@sha256:0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b`. The Dockerfile sha256 is `9c2729b52f2715cdcfeb8bbcbb156290e7dc2f021ecbaf9e65c0fe404dac4eba`. The build-script sha256 is `528d682146c34ec19cbcb7987e7f642af409ace6d9b2a51708f95253e9c47e2c`.

The submitted Dockerfile matches upstream `docker/Dockerfile.serve-pi05-droid` at that commit except for one line: the base image is pinned by digest instead of the tag `latest`. The submitted build resolved the BuildKit frontend `docker/dockerfile:1.7` to `sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e`. The syntax line in the file is still the tag, so a later build can resolve a different frontend. `apt-get` installs `libnss-myhostname` and `ca-certificates` without package versions. The checkpoint is a mutable object store, not a content-addressed digest. `scripts/verify_assets.py` checks manifest metadata by default. That run was executed. It does not hash checkpoint bytes. A file-content mode exists and was tested on synthetic local files. It has not been run on the checkpoint or the image. Parameter shards in the listing have no sha256.

A fetch without `--run` was executed on 15 December 2026. It checked out commit `6dd1b5b50f51fd304596469072c096f5fe87f178`, copied the recipe into `experiments/e17_policy_image/`, matched both checksums, and printed the `docker buildx` command with the checkout root as the build context. It did not start Docker. The authoritative build command, on Linux amd64, is `bash scripts/fetch_and_build.sh --run`.

The submitted image config digest is `sha256:56f22be13eb23375306424e7e72400d76fa532a3656b474b47b2f0a0450904c9`. The layer created by `COPY . /positronic` is `sha256:0ed29865dcce801d08cc487d87f485d9dd4bc04f1c95b07a1903fc89811b9a89`. Its digest matched the download. Compared with the pinned commit, that layer adds six files under `experiments/e17_policy_image/` and no other untracked experiment tree. `provenance.json` in that layer contains one absolute local worktree path. The scan did not find the private repository name, a cloud key, a signed URL, or an infrastructure identifier. The OpenPI layer `sha256:fb8cf5eae3f9de9456affe813c2b9b44d9eb86a78e8f84b93c5ec0509ea1d069` contains `LICENSE_GEMMA.txt`. Later history does not delete `/openpi` or `/positronic`. A merged root filesystem was not assembled, and the checkpoint layer was not downloaded.

The E17 total, 0.3373, sits inside the minimum and maximum of the three historical H15 totals. It is below both post-update H15 totals (0.3778 and 0.3575). Combined rank was 40 on 14 December 2026. A zero-image probe of the submitted image produced two samples with a maximum absolute joint gap of 0.356. Behavioral equivalence of the submitted image and the organizer image was not established. The probe is not an official episode. No clean rebuild from this release directory has been executed. A future build is not claimed to be byte-identical. The organizer tag `positro/pi05-droid:6dd1b5b` resolves to digest `sha256:3102f94e34914f1477689ad12d72fe727690733edd5f8c6885d48f81fda5c3e8`. E17 is a different image.

![Build chain](../figures/build_workflow.svg)

Figure 9. Chain from the public commit to Catalog Total 0.3373. The figure prints the full commit and the full digests. The recipe is Apache-2.0. The image contains weights under separate terms.

One offline GPU session on the submitted image, with a zero image and an empty horizon, recorded a first inference of 0.085 s and a warm mean of 0.080 s over five calls, with peak GPU memory 8659 MiB. Official episodes do not report latency or the GPU identity.

## 7. Practical recommendations

1. Report the total and the discordant-task count together. The post-update H15 pair differed by 0.0202, while 43 of 210 tasks changed outcome.
2. Treat one H8 comparison as one pair. The matched gap was 0.0889 (23.5%) on 4 December. The H8 success list was not retained, so the same contrast cannot be repeated against 7 December or E17 from the files that remain.
3. Report household task stability, not only the part rate. Three H15 runs each scored 2 of 50, while 45 household tasks never succeeded and none succeeded in all three runs.
4. Keep historical H15 results, including 1 December, separate from the post-update same-image pair. The published embodiment-descriptor change falls between those dates.
5. Publish the image digest, the source commit, the base digest, the policy query, and the part primaries. E17 scored 0.3373 at Combined rank 40. Behavioral equivalence with the organizer image was not established.
6. Keep the code licence separate from the checkpoint terms and the tokenizer terms. The image is not Apache-2.0 as a whole.
7. Use digest `sha256:3102f94e34914f1477689ad12d72fe727690733edd5f8c6885d48f81fda5c3e8`, which is the tag `positro/pi05-droid:6dd1b5b`, when the historical image is required. Use the E17 digest when the scored rebuild is required.
8. Store the policy seed, the camera order, and the episode success vector with the submission. Shared run-level conditions may induce dependence, so a later test needs those records.

Organizers can help by recording the simulator version and the policy query on the finished status, and by stating whether an empty embodiment string changes the observation a joint-position server receives.

## 8. Limitations

The historical H15 set has three runs, and the 1 December run may differ in simulator condition. The post-update same-image H15 comparison has two runs. There is one H8 run and one scored E17 rebuild. Policy sampling seeds are absent. Camera order is uncontrolled. Shared run-level conditions may induce dependence among tasks in one run. Official episode latency is absent. No independent party has executed a clean rebuild from this directory. Behavioral equivalence of E17 and the organizer image was not established. Checkpoint content hashes are incomplete. The prospective repeated-evaluation protocol was not executed. Recovery collection and active-perception experiments were not finished. A nominal task-level p-value on one paired table is not a general causal effect.

## 9. Future work

A prospective protocol would repeat the empty-query eval on one digest several times after the simulator condition is fixed, and would store seeds and camera order. A second H8 run would be required before a horizon contrast could be discussed as more than one pair. Content hashes for every checkpoint shard, and a rebuild from this directory on a clean machine, would tighten the release. Active perception and recovery-aware collection remain unfinished research. They are not results of this paper.

## 10. Conclusion

The same weights produced different official totals. On the post-update same-image pair, H15 scored 0.3778 and 0.3575, and 43 tasks changed outcome. The one H8 run scored 0.0889 below the 4 December H15 run. The three historical H15 runs, including 1 December, left 115 of 210 tasks without a success. Household H15 success stayed at 2 of 50 while the successful tasks changed. E17 scored 0.3373 at Combined rank 40. Behavioral equivalence of that rebuild and the organizer image was not established. A leaderboard total needs the digest, the query, the simulator condition, and the task-level agreement beside it.

## References

1. Black, K., Brown, N., Driess, D., Esmail, A., Equi, M., Finn, C., et al. π0: A Vision-Language-Action Flow Model for General Robot Control. arXiv:2410.24164, 2024. https://arxiv.org/abs/2410.24164
2. Black, K., Brown, N., Darpinian, J., Dhabalia, K., Driess, D., Esmail, A., et al. π0.5: a Vision-Language-Action Model with Open-World Generalization. Proceedings of the 9th Conference on Robot Learning, PMLR 305:17–40, 2025. arXiv:2504.16054. https://arxiv.org/abs/2504.16054
3. Brohan, A., Brown, N., Carbajal, J., Chebotar, Y., Chen, X., Choromanski, K., et al. RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control. arXiv:2307.15818, 2023. https://arxiv.org/abs/2307.15818
4. Kim, M. J., Pertsch, K., Karamcheti, S., Xiao, T., Balakrishna, A., Nair, S., et al. OpenVLA: An Open-Source Vision-Language-Action Model. arXiv:2406.09246, 2024. https://arxiv.org/abs/2406.09246
5. Khazatsky, A., Pertsch, K., Nair, S., Balakrishna, A., Dasari, S., Karamcheti, S., et al. DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset. arXiv:2403.12945, 2024. https://arxiv.org/abs/2403.12945
6. Beyer, L., Steiner, A., Pinto, A. S., Kolesnikov, A., Wang, X., Salz, D., et al. PaliGemma: A versatile 3B VLM for transfer. arXiv:2407.07726, 2024. https://arxiv.org/abs/2407.07726
7. Physical AI Competition. Updates. Simulator changes since 13 November, posted 2 December 2026, with the 3 December correction. https://competition.phail.ai/updates
8. McNemar, Q. Note on the sampling error of the difference between correlated proportions or percentages. Psychometrika, 12(2):153–157, 1947.
9. Cohen, J. A coefficient of agreement for nominal scales. Educational and Psychological Measurement, 20(1):37–46, 1960.
10. Physical AI Competition. Rules. https://competition.phail.ai/rules
11. Physical AI Competition. Official Rules. https://competition.phail.ai/terms
12. Positronic Robotics. Source repository, commit `6dd1b5b50f51fd304596469072c096f5fe87f178`. https://github.com/Positronic-Robotics/positronic
13. Gemma Terms of Use. https://ai.google.dev/gemma/terms

## Appendix A. Reproducibility

The fetch command without `--run` prints the build and stops. The build command is `bash scripts/fetch_and_build.sh --run` on Linux amd64. The context is the checkout root. The Dockerfile path inside that checkout is `experiments/e17_policy_image/Dockerfile`.

`python3 analysis/render_figures.py` redraws the figures from `data/`. It does not read episode files. The bootstrap interval in `data/bootstrap_catalog.csv` was computed from episode scores that this repository does not contain. A reader with those scores can repeat it with seed 20261214, 10000 draws, stratified resampling inside the four parts, and percentile indexes 250 and 9750.

`python3 scripts/verify_assets.py` checks manifest metadata and was run on `manifests/assets.json`. It does not hash file bytes. `python3 scripts/verify_assets.py --content-dir DIR` hashes files under that directory. That mode was tested on synthetic local fixtures, including a matching file, a checksum mismatch, and a missing file. It was not run on the checkpoint or the image. `--require-sha256` exits 1 because parameter objects have no sha256.

The OpenPI tokenizer code loads `gs://big_vision/paligemma_tokenizer.model` when the cache file is absent. The recipe places the file from `https://data.phail.ai/assets/paligemma_tokenizer.model` at the cache path. Byte identity of those two sources was not checked. This paper does not recommend the fallback.

## Appendix B. Statistical notes

Discordant counts use an exact McNemar test, which is an exact two-sided binomial probability on the discordant pairs, not a chi-squared approximation. The reported p-values are nominal at the task level.

The E17 part primaries are 0.04, 0.4909090909090909, 0.3765333354473114, and 0.41818181818181815. The Molmo pool is 0.2761904761904762. The RoboLab pool is 0.3983492073558625. Their mean equals 0.3372698417731694, which is the leaderboard primary. The body rounds that primary to 0.3373. Holm adjustment multiplies the ordered raw probabilities by the number of remaining tests and enforces monotonicity. Both Holm families in the body are exploratory. The post-update family has two tests. The mixed family has four and includes 1 December.

Part-level probabilities stay in the artifact tables. The smallest part-level probability is not promoted to a finding.

## Appendix C. A separate GR00T note

This note is not part of the π0.5 study. On 20 episodes of `molmo.franka_pick_mini`, a pretrained GR00T-N1.7-DROID policy had 7 successes. Two fine-tunes at checkpoint 200 had 0 successes. The eval, the weights, and the horizon are different from the runs above. The negative fine-tunes are not a result about π0.5, and they are not a completed recovery method.
