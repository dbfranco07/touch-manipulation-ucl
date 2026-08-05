# Sources

Consolidated, deduplicated bibliography for `docs/hardware/`. Every source key used in
`hands.csv`, `hardware-comparison.md`, `learning-methods.md`, or `tasks.md` has an entry
below. Sources are grouped by type -- `individual-paper`, `survey`, `datasheet`,
`product-page` -- per the trust-weighting convention in `README.md`. Several keys were
used inconsistently across the per-hand research stubs (e.g. two different keys pointing
at the same competing-survey article); these have been merged into one entry, noted where
it happened.

## Unverified sources (28 of 189, 14.8%) -- check these first

These are the citations flagged `Verified: no` (dead link, HTTP 403/404, paywall,
WebSearch-snippet-only, or bot-walled). None of them anchors a load-bearing numeric claim
in `hands.csv` on its own -- but they were part of the source list and should be the first
thing re-checked before this bibliography is relied on for the survey paper.

The unverified rate is a finding in its own right. It was 9/100 (9.0%) for the original 15
hands and is 19/89 (21.3%) for the ten hands added in the expansion -- more than double.
The newest hands are documented on sites that are JS-rendered, bot-walled, or paywalled,
so the sourcing floor drops exactly where the hardware is most current.

### From the original 15-hand pass (9)

- `aimodels-2025-ruka-overview` (individual-paper) -- aimodels.fyi summary/details page for arXiv:2504.13165 (RUKA).
- `dataconomy-2025-ruka` (product-page) -- Dataconomy news article. "RUKA: Print A High-performance Robot Hand For Under $1300."
- `fabbaloo-2026-sharpawave` (product-page) -- Fabbaloo. "SharpaWave: The Robotic Hand that is the Wave of the Future for 3D Printing."
- `humanoidsdaily-2025-ruka` (product-page) -- Humanoids Daily article. "NYU's Open Source RUKA Hand Promises High Dexterity on a Budget."
- `interestingengineering-2026-aero-hand-soda-can` (product-page) -- Interesting Engineering. Video coverage of the Aero Hand Open opening a soda can.
- `openreview-2025-ruka-pdf` (individual-paper) -- OpenReview-hosted PDF of the RUKA paper.
- `roboticscenter-2026-leapv1kit` (product-page) -- SVRC/Robotics Center store listing for "LEAP Hand v1 Assembly Kit (XC330 Bundle)."
- `terryum-tactile-survey-DEAD` (survey) -- GitHub repo listed in task instructions as a tactile-sensor survey candidate.
- `therobotreport-2025-dexee` (product-page) -- "DEX-EE hand helps Google DeepMind advance robotic manipulation." The Robot Report, Jan 30 2025.

### From the 25-hand expansion (19)

Full entries with URLs and failure modes are at #101-189. Ordered by how much weight the
table currently rests on them, worst first:

- `optimusk-2026-hardware` (#139, product-page) -- lowest-trust source in the file, yet the sole origin of two Optimus task rows and of a torque-sensing claim that was consequently recorded as `unclear`.
- `robotera-2026-official-site-attempt` (#178, product-page) -- the *manufacturer's own* XHand1 pages returned only a banner; every XHand1 number in the table is reseller-sourced because of this.
- `robotshop-2024-xhand1-manual-pdf` (#126, datasheet) -- Robot Era's official manual, public and fetchable, but an unreadable image scan. No value could be extracted.
- `linkerbot-2026-l20-extendrobotics` (#164, product-page) -- HTTP 404; one of three disagreeing L20 prices.
- `robotshop-2026-l20-title` (#167, product-page) -- HTTP 403 on page, mirror, and PDF manual; origin of the unconfirmed "20-DOF" and "EtherCAT" L20 claims.
- `wuji-technology-2026-mjlab-github` (#119, datasheet) -- repo title asserts in-hand-reorientation RL sim2real; contents never fetched, so not coded.
- `pandaily-2026-agilink-launch` (#158, product-page) -- paywalled/JS-gated; only the headline returned.
- `robotsinternational-2026-omnihand-pro` (#160, product-page) -- snippet only; would have supplied the Ultra-T's `n_fingers`, which stays `unclear` without it.
- `aiwiki-2026-figure03` (#114, survey) -- HTTP 429; one origin of the uncorroborated "16 DoF per hand / 44 DoF total" Figure 03 claim.
- `robotics247-2026-figure03` (#144, product-page) -- HTTP 403.
- `robotics247-2025-dex5-1-release` (#173, product-page) -- HTTP 403.
- `originofbots-2026-v5-spec` (#184, product-page) -- HTTP 429.
- `therobotreport-2026-redwood` (#106, individual-paper) -- snippet only.
- `dronexl-2025-neo-price` (#148, product-page) -- snippet only; source of the earlier "22 DoF" NEO phrasing that conflicts with 1X's later "25 DoF."
- `unitree-x-2025-dex5-announcement` (#172, product-page) -- X/Twitter, not fetchable; fully corroborated elsewhere.
- `sawyermerritt-2026-xpost` (#138, product-page) -- X/Twitter, not fetchable; corroboration only.
- `tesery-2026-v3patents` (#137, product-page) -- snippet only; corroboration only.
- `zhihu-2026-linkerbot-tactile` (#115, survey) -- snippet only.
- `zhihu-2026-linkerbot-funding` (#116, survey) -- snippet only, and carries the **same URL** as #115; the two keys may be one document. Unresolved.

## Individual papers

1. `aimodels-2025-ruka-overview` -- aimodels.fyi summary/details page for arXiv:2504.13165 (RUKA). URL: https://www.aimodels.fyi/papers/arxiv/ruka-rethinking-design-humanoid-hands-learning. Verified: no.
   Not independently re-fetched; numeric claims attributed to it came via an aggregated WebSearch snippet only.
2. `alphaxiv-2025-ruka-overview` -- AlphaXiv community overview/summary of arXiv:2504.13165 (RUKA). URL: https://www.alphaxiv.org/overview/2504.13165v1. Verified: yes.
   Third-party AI-generated summary, not the primary paper text -- numeric claims sourced only from here (fingertip force, payload, control frequency) should be treated with caution.
3. `andrychowicz-2018-inhand` -- OpenAI (Andrychowicz, Baker, Chociej, et al.). "Learning Dexterous In-Hand Manipulation." arXiv:1808.00177, **2018**; published in *Int. J. Robotics Research* 39(1), 2020. URL: https://arxiv.org/abs/1808.00177 (https://ar5iv.labs.arxiv.org/html/1808.00177). Verified: yes. Note: this key was originally recorded as `andrychowicz-2019-hindsight`, which was wrong on both counts -- the arXiv year is 2018, and "hindsight" belongs to the unrelated Hindsight Experience Replay paper (arXiv:1707.01495). Renamed during verification.
4. `chen-2025-benchmarking-multiobject` -- Chen, T., Frumento, R., Pagnanelli, G., Cei, G., Keth, V., Gafarov, S., Gong, J., Ye, Z., Baracca, M., D'Avella, S., Bianchi, M., Sun, Y. (2025). "Benchmarking Multi-Object Grasping." arXiv:2503.20820. URL: https://arxiv.org/html/2503.20820v1. Verified: yes.
5. `christoph-2025-orca` -- Christoph, C.C., Eberlein, M., Katsimalis, F., Roberti, A., Sympetheros, A., Vogt, M.R., Liconti, D., Yang, C., Cangan, B.G., Hinchet, R.J., Katzschmann, R.K. "ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning." arXiv:2504.04259 (v1 Apr 2025, v2 Sep 2025), IEEE/RSJ IROS 2025. URL: https://arxiv.org/abs/2504.04259 (full text: https://arxiv.org/html/2504.04259v2). Verified: yes.
6. `cnx-2026-sharpawave` -- CNX Software. "Sharpa Wave is a high-end dexterous robotic hand with 22 DoF, high-sensitivity dynamic tactile array." 2026-06-02. URL: https://www.cnx-software.com/2026/06/02/sharpa-wave-high-end-dexterous-robotic-hand-with-22-dof-high-sensitivity-dynamic-tactile-array/. Verified: yes.
   Tech press, treated as secondary/product-adjacent despite the individual-paper type tag used by the originating stub.
7. `cryptobriefing-2026-tetheria-aero-hand` -- Crypto Briefing. "TetherIA launches $314 open-source Aero Hand Open for AI research." URL: https://cryptobriefing.com/tetheria-aero-hand-open-source-robotics/. Verified: yes.
   Press coverage, treated as secondary despite the individual-paper type tag used by the originating stub.
8. `deepmind-2024-demostart` -- Zhu, Frey, et al. (Google DeepMind). "DemoStart: Demonstration-led auto-curriculum applied to sim-to-real with multi-fingered robots." arXiv:2409.06613, 2024. URL: https://arxiv.org/abs/2409.06613 (https://ar5iv.labs.arxiv.org/html/2409.06613). Verified: yes.
9. `handa-2020-dexpilot` -- Handa et al. (NVIDIA). "DexPilot: Vision Based Teleoperation of Dexterous Robotic Hand-Arm System." arXiv:1910.03135, ICRA 2020. URL: https://arxiv.org/abs/1910.03135 (https://ar5iv.labs.arxiv.org/html/1910.03135). Verified: yes.
10. `liconti-2026-pomdar` -- Liconti, D., Zhou, Y., Toshimitsu, Y., Hinchet, R., Katzschmann, R.K. "A Benchmark of Dexterity for Anthropomorphic Robotic Hands." arXiv:2604.09294, April 2026. URL: https://arxiv.org/abs/2604.09294 (also https://arxiv.org/html/2604.09294). Verified: yes.
   Downstream benchmark using ORCA hand; authors overlap substantially with the ORCA paper's own lab.
11. `liu-2026-rukav2` -- Liu, Hu, Ojeda Olarte, Chen, Ma, Ji, Pinto, Bhirangi, Guzey (NYU). "Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning." arXiv:2603.26660. URL: https://arxiv.org/html/2603.26660v1. Verified: yes.
12. `openai-2019-rubiks` -- OpenAI et al. (Akkaya, Andrychowicz, ... Zaremba). "Solving Rubik's Cube with a Robot Hand." arXiv:1910.07113, 2019. URL: https://arxiv.org/abs/1910.07113 (https://ar5iv.labs.arxiv.org/html/1910.07113). Verified: yes.
13. `openai-2022-bimanual` -- "Towards Human-Level Bimanual Dexterous Manipulation with Reinforcement Learning." arXiv:2206.08686. URL: https://arxiv.org/abs/2206.08686. Verified: yes.
   Fetch did not confirm which physical hand (if any real hardware) was used -- appears to be an Isaac-Gym simulation-only benchmark (Bi-DexHands). NOT used to support any field in hands.csv; retained here for audit completeness only.
14. `openreview-2025-ruka-pdf` -- OpenReview-hosted PDF of the RUKA paper. URL: https://openreview.net/pdf/ef747dbdb5ff900621cc9faf408b40f5ae6ad69c.pdf. Verified: no.
   WebFetch returned only an OpenReview bot-verification/login page, not the PDF content.
15. `qi-2022-hora` -- Qi, Kumar, Malik, Pathak. "In-Hand Object Rotation via Rapid Motor Adaptation." CoRL 2022, arXiv:2210.04887. URL: https://arxiv.org/abs/2210.04887. Verified: yes.
16. `qin-2022-onehand` -- Qin, Su, et al. "From One Hand to Multiple Hands: Imitation Learning for Dexterous Manipulation from Single-Camera Teleoperation." arXiv:2204.12490, RA-L 2022. URL: https://arxiv.org/abs/2204.12490 (https://ar5iv.labs.arxiv.org/html/2204.12490). Verified: yes.
17. `ruehl-2014-svh` -- Ruehl, S.W., Parlitz, C., Heppner, G., Hermann, A., Roennau, A., Dillmann, R. "Experimental evaluation of the Schunk 5-Finger gripping hand for grasping tasks." IEEE ROBIO 2014, pp. 2465-2470. DOI: 10.1109/ROBIO.2014.7090710. URL: https://dblp.org/rec/conf/robio/RuehlPHHRD14.html (IEEE Xplore: https://ieeexplore.ieee.org/document/7090710/). Verified: yes.
   Citation metadata verified via dblp; IEEE Xplore abstract page did not render through fetch, so abstract content not independently confirmed.
18. `shaw-2023-leap` -- Shaw, K., Agarwal, A., Pathak, D. "LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning." RSS 2023 / arXiv:2309.06440. URL: https://arxiv.org/abs/2309.06440 (also https://www.roboticsproceedings.org/rss19/p089.pdf). Verified: yes.
19. `shi-2025-adaptive-grasp` -- Shi, Liu, Zeng, Ai, Hong, Su. "Learning Adaptive Dexterous Grasping from Single Demonstrations." arXiv:2503.20208, 2025. URL: https://arxiv.org/abs/2503.20208. Verified: yes.
20. `tan-2026-rh56dfx-characterization` -- Tan, X., Xie, W., Correll, N. (Univ. of Colorado Boulder). "Characterization, Analytical Planning, and Hybrid Force Control for the Inspire RH56DFX Hand." arXiv:2603.08988, March 2026. URL: https://arxiv.org/abs/2603.08988 (full text: https://arxiv.org/html/2603.08988v1). Verified: yes.
21. `townsend-2000-barretthand` -- Townsend, W.T. (2000). "The BarrettHand grasper -- programmably flexible part handling and assembly." Industrial Robot: An International Journal, 27(3), 181-188. DOI: 10.1108/01439910010371597. URL: https://emerald.com/insight/content/doi/10.1108/01439910010371597/full/html. Verified: yes.
   Describes sibling model BH8-250, not BH8-282 specifically; used for design lineage only.
22. `xu-2025-svh` -- Xu, W., Zhao, Y., Guo, W., Sheng, X. "Hierarchical Reinforcement Learning for Articulated Tool Manipulation with Multifingered Hand." IROS 2025 (accepted). URL: https://arxiv.org/html/2507.06822v1. Verified: yes.
23. `zorin-2025-ruka` -- Zorin, Guzey, Yan, Iyer, Kondrich, Bhattasali, Pinto (NYU). "RUKA: Rethinking the Design of Humanoid Hands with Learning." arXiv:2504.13165, RSS 2025. URL: https://arxiv.org/abs/2504.13165. Verified: yes.

## Surveys

24. `deng-2025-imitation-survey` -- "Dexterous Manipulation through Imitation Learning: A Survey." arXiv:2504.03515v5. URL: https://arxiv.org/html/2504.03515v5. Verified: yes.
   Cites INSPIRE-ROBOTS RH56 as a linkage-driven-approach design example (Sec. IV-B2), no specs given.
25. `emergentmind-2026-2f85-overview` -- EmergentMind. "Robotiq 2F-85 Gripper" topic overview (aggregates research usage). URL: https://www.emergentmind.com/topics/robotiq-2f-85-gripper. Verified: yes.
   Secondary aggregator, treated as weak/survey-tier; lists several papers using the 2F-85 that were not individually opened/verified.
26. `imitation-survey-2025-svh` -- "Interactive Imitation Learning for Dexterous Robotic Manipulation: Challenges and Perspectives -- A Survey." 2025, comparative hardware Table 1, row "Schunk SVH". URL: https://arxiv.org/html/2506.00098v2. Verified: yes.
27. `lin-2025-iopreview` -- Yu-Ying Lin, Ritik Raj, Jia-Yang Juang. "A comprehensive review of dexterous robotic hands: design, implementation, and evaluation." *Bioinspiration & Biomimetics* 20(4), published 7 July 2025. DOI 10.1088/1748-3190/ade7e1 (competing survey #2). URL: https://iopscience.iop.org/article/10.1088/1748-3190/ade7e1. Verified: yes (author list and date confirmed against the publisher page, 2026-08-06).
   Also cited under the alias key `iop-2025-dexterous-review` in the Barrett stub -- same article, merged here under one key. Table 5/7 comparison data used for Shadow Dexterous Hand and Wonik Allegro rows; searched but does not mention Barrett Hand / BH8-282.
28. `terryum-tactile-survey-DEAD` -- GitHub repo listed in task instructions as a tactile-sensor survey candidate. URL: https://github.com/terryum/survey-robot-hand-tactile-sensor. Verified: no.
   Returned HTTP 404 -- repository does not exist / was removed. Not usable, not cited for any field.
29. `wevolver-2026-allegrospec` -- Wevolver. "Allegro Hand" spec sheet. URL: https://www.wevolver.com/specs/allegro.hand. Verified: yes.
   Tertiary aggregator, independent cross-check, not one of the competing survey papers.
30. `wikipedia-2026-shadowhand` -- Wikipedia. "Shadow Hand." URL: https://en.wikipedia.org/wiki/Shadow_Hand. Verified: yes.
   Tertiary/independent cross-check, not one of the competing survey papers.

## Datasheets

31. `barrett-2013-bh8-282-datasheet` -- Barrett Technology, Inc. "BH8-282" datasheet (doc code Hand-10.2013, (c) 2013). URL: https://web.barrett.com/files/BH8-282_Datasheet.pdf. Verified: yes.
32. `franka-2022-hand-product-manual` -- Franka Emika / Franka Robotics. "Franka Hand Product Manual," rev 1.2, April 2022. URL: https://download.franka.de/documents/220010_Product%20Manual_Franka%20Hand_1.2_EN.pdf. Verified: yes.
   PDF resolved but could not be reliably text-extracted; not used as the source for any individual field value, listed for audit completeness.
33. `github-psyonicinc-ability-hand-api` -- PSYONIC. "ability-hand-api" GitHub repository README (developer documentation, links to ICD). URL: https://github.com/psyonicinc/ability-hand-api. Verified: yes.
34. `inspire-2024-rh56-manual` -- Beijing Inspire-Robots Technology Co., Ltd. "The Dexterous Hand RH56 Series User Manual," ID PRJ-02-TS-U-001, V1.0.9, January 2024. URL: https://en.inspire-robots.com/wp-content/uploads/2024/02/INSPIRE-ROBOTS-THE-DEXTEROUS-HAND-RH56-SERIES-USER-MANUAL.pdf. Verified: yes.
35. `menagerie-local` -- First-party MuJoCo model files vendored locally at `mujoco_menagerie/` in this repository, cross-checked against `docs/survey/sim_fidelity.csv`. URL: local repo: mujoco_menagerie/ (not a web source). Verified: yes.
   The sole source for `menagerie_dir` and `sim_model_mjcf` in hands.csv, per docs/hardware/_raw/_sim-models-local.md. Directly verifiable by running `uv run sample/audit_hand_models.py`.
36. `psyonic-2024-ability-icd` -- PSYONIC. "ABILITY HAND Interface Control Document," v1.8, dated 2024-11-08. URL: https://github.com/psyonicinc/ability-hand-api/raw/master/Documentation/ABILITY-HAND-ICD.pdf. Verified: yes.
37. `robotiq-2019-2f85-2f140-instruction-manual` -- Robotiq. "2F-85 / 2F-140 Instruction Manual," Section 6 "Specifications." URL: https://assets.robotiq.com/website-assets/support_documents/document/online/2F-85_2F-140_TM_InstructionManual_HTML5_20190503.zip/2F-85_2F-140_TM_InstructionManual_HTML5/Content/6.%20Specifications.htm. Verified: yes.
38. `robotis-2026-xc330-datasheet` -- ROBOTIS e-Manual. "XC330-M288-T" servo datasheet. URL: https://emanual.robotis.com/docs/en/dxl/x/xc330-m288/. Verified: yes.
39. `schunk-2026-svh-manual` -- SCHUNK. "SVH Assembly and Operating Manual" (mirrored/indexed by ManualsLib). URL: https://www.manualslib.com/manual/2058131/Schunk-Svh.html. Verified: yes.
40. `shadow-2021-datasheet` -- Shadow Robot Company. "Shadow Dexterous Hand Technical Specification," Release: February 2021 (PDF, (c) 2022). URL: https://www.shadowrobot.com/wp-content/uploads/2022/03/shadow_dexterous_hand_e_technical_specification.pdf. Verified: yes.
41. `shadow-2024-dexeedatasheet` -- Shadow Robot Company. "Shadow DEX-EE Series Specifications v1.0" (Release 08/05/2024). URL: https://shadowrobot.com/wp-content/uploads/2026/05/Shadow-DEX-EE-Series-Technical-Specifications.pdf. Verified: yes.
42. `sharpa-robotics-github-urdf-usd-xml` -- Sharpa Robotics. `sharpa-urdf-usd-xml` GitHub repository (source assets, not a prose spec sheet). URL: https://github.com/sharpa-robotics/sharpa-urdf-usd-xml. Verified: yes.
43. `tetheria-2025-docs-intro` -- TetherIA. "Aero Hand Open" documentation, intro page. URL: https://docs.tetheria.ai/docs/intro/. Verified: yes.
44. `tetheria-github-aero-hand-open` -- TetherIA. `aero-hand-open` GitHub repository (hardware CAD, BOM, firmware). URL: https://github.com/TetherIA/aero-hand-open. Verified: yes.

## Product pages

45. `barrett-2026-barretthand-product-page` -- Barrett Technology. "BarrettHand | Dexterous 3-Finger Robotic Gripper for Research." URL: https://barrett.com/barretthand. Verified: yes.
46. `cobotcost-2026-pricing` -- CobotCost. Verified 2026 cobot/EOAT pricing database. URL: https://cobotcost.com/. Verified: yes.
   Explicitly dated "LAST VERIFIED 2026-06-03."
47. `dataconomy-2025-ruka` -- Dataconomy news article. "RUKA: Print A High-performance Robot Hand For Under $1300." URL: https://dataconomy.com/2025/04/18/ruka-print-a-high-performance-robot-hand-for-under-1300-usd/. Verified: no.
   WebFetch returned HTTP 403 Forbidden; cited only via WebSearch snippet.
48. `deepmind-2024-blog` -- Google DeepMind. "Our latest advances in robot dexterity" (blog post linking to DemoStart). URL: https://deepmind.google/blog/advances-in-robot-dexterity/. Verified: yes.
   Company blog, not peer-reviewed. Reports real-hardware success rates for cube reorientation (97%), lift (97%), plug-socket insertion (64%), and simulation-only rates for bolt tightening (98%) and tool tidying (98%).
49. `dexhand-2024-about` -- DexHand "About" page. URL: https://www.dexhand.org/about/. Verified: yes.
50. `dexhand-2024-license` -- DexHand "License" page. URL: https://www.dexhand.org/license/. Verified: yes.
51. `dexhand-2024-website` -- DexHand project homepage. URL: https://www.dexhand.org/. Verified: yes.
   Bare domain https://dexhand.org (no www) failed to connect during research; only the www-prefixed URL confirmed live.
52. `eth-2025-orcahandsite` -- "The ORCA Hand: Open-Source Dexterity at Your Fingertips." Soft Robotics Lab, ETH Zurich project page. URL: https://srl.ethz.ch/orcahand.html. Verified: yes.
53. `fabbaloo-2026-sharpawave` -- Fabbaloo. "SharpaWave: The Robotic Hand that is the Wave of the Future for 3D Printing." URL: https://www.fabbaloo.com/news/sharpawave-the-robotic-hand-that-is-the-wave-of-the-future-for-3d-printing. Verified: no.
   WebFetch returned HTTP 403; URL appeared in search results but not confirmed resolvable. Not used for any field value.
54. `franka-2026-hand-product-page` -- Franka Robotics. "Franka Hand" product page. URL: https://franka.de/franka-hand. Verified: yes.
55. `generationrobots-2026-fe-gripper` -- Generation Robots. "FE Gripper for FRANKA ROBOTICS Robotic Arm" listing (EUR 11,135.90 incl. tax). URL: https://www.generationrobots.com/en/403318-fe-gripper-for-franka-emika-robotic-arm.html. Verified: yes.
   SKU identity relative to the standard Franka Hand unconfirmed (possibly a bundled/newer FR3-generation gripper); not used for price_usd.
56. `github-2025-orcacore` -- GitHub repository `orcahand/orca_core`, "Core Python Controller of the ORCA Hand." URL: https://github.com/orcahand/orca_core. Verified: yes.
57. `github-2025-orcadescription` -- GitHub repository `orcahand/orcahand_description` (URDF and MJCF description files). URL: https://github.com/orcahand/orcahand_description. Verified: yes.
58. `humanoidguide-2026-ability-product` -- Humanoid.guide. "Psyonic Ability Hand -- High-Strength Robotic Hand." URL: https://humanoid.guide/product/ability-hand/. Verified: yes.
   Third-party aggregator, not manufacturer.
59. `humanoidguide-2026-dexhandv23` -- Humanoid.guide. "Robot Studio DexHand V2.3 -- High-Performance Robotic Hand" product aggregator listing. URL: https://humanoid.guide/product/dexhand-v2-3/. Verified: yes.
   Third-party aggregator, not manufacturer-authored; uses hedged/inferred language.
60. `humanoidsdaily-2025-ruka` -- Humanoids Daily article. "NYU's Open Source RUKA Hand Promises High Dexterity on a Budget." URL: https://www.humanoidsdaily.com/news/nyus-open-source-ruka-hand-promises-high-dexterity-on-a-budget. Verified: no.
   Only surfaced in WebSearch result titles/snippets, not directly WebFetched.
61. `humanoidsdaily-2025-sharpawave-shipping` -- Humanoids Daily. "Sharpa Robotics Begins Shipping Its SharpaWave Hand, Targeting Human-Level Tactile Sensing." URL: https://www.humanoidsdaily.com/news/sharpa-robotics-begins-shipping-sharpawave-dexterous-hand. Verified: yes.
62. `inspire-2026-rh56bfx-productpage` -- Inspire Robots. "The Dexterous Hands RH56BFX series" product page. URL: https://en.inspire-robots.com/product/rh56bfx. Verified: yes.
   Same image-embedded-spec limitation as the DFX page.
63. `inspire-2026-rh56dfx-productpage` -- Inspire Robots. "The Dexterous Hands RH56DFX series" product page. URL: https://en.inspire-robots.com/product/rh56dfx. Verified: yes.
   Detailed specs on this page are embedded as images and were not machine-readable.
64. `interestingengineering-2026-aero-hand-soda-can` -- Interesting Engineering. Video coverage of the Aero Hand Open opening a soda can. URL: https://interestingengineering.com/innovation/video-robotic-hand-opens-soda-can. Verified: no.
   URL found in search results; not independently WebFetched/verified in the originating research pass. Cited as the source key for one task row in tasks.md despite being unverified.
65. `iotdesignshop-2024-ble` -- IoT Design Shop. "dexhand-ble" GitHub repo README (Arduino RP2040 firmware + Python MediaPipe demo). URL: https://github.com/iotdesignshop/dexhand-ble. Verified: yes.
66. `iotdesignshop-2024-mechbuild` -- IoT Design Shop. "dexhand-mechanical-build" GitHub repo (mechanical/BOM/instructional materials). URL: https://github.com/iotdesignshop/dexhand-mechanical-build. Verified: yes.
   Wiki sub-pages loaded but returned mostly TBD/placeholder content at fetch time.
67. `iotdesignshop-2024-ros2meta` -- IoT Design Shop. "dexhand_ros2_meta" GitHub repo README (ROS 2 Humble metapackage). URL: https://github.com/iotdesignshop/dexhand_ros2_meta. Verified: yes.
68. `iotdesignshop-2024-urdf` -- IoT Design Shop. "dexhand_description" GitHub repo, file `urdf/dexhand-right.urdf`. URL: https://raw.githubusercontent.com/iotdesignshop/dexhand_description/main/urdf/dexhand-right.urdf. Verified: yes.
   CAD/simulation artifact, not a written spec doc; parsed programmatically (24 revolute + 5 fixed joints).
69. `knoxlabs-2026-rh56bfx` -- Knox Labs. "Inspire Robots RH56BFX Dexterous Hand -- 570 deg/s High-Speed 5-Finger Robotic Hand" (reseller listing). URL: https://www.knoxlabs.com/products/inspire-robots-rh56bfx-dexterous-hand. Verified: yes.
70. `knoxlabs-2026-rh56dfx` -- Knox Labs. "Inspire Robots RH56DFX Dexterous Hand -- High-Force 5-Finger Robotic Hand" (reseller listing). URL: https://www.knoxlabs.com/products/inspire-robots-rh56dfx-dexterous-hand. Verified: yes.
71. `leaphand-2023-v1website` -- LEAP Hand v1 project/manufacturer page (Shaw, Agarwal, Pathak, CMU). URL: https://v1.leaphand.com/ (canonical https://leaphand.com/ redirects here). Verified: yes.
   https://leap-hand.github.io/ resolves but returns an empty/JS-rendered shell to the fetch tool -- not usable as a text source.
72. `prnewswire-2025-sharpa-mass-production` -- PR Newswire. "AI Robotmaker Sharpa Reaches Key Milestone With Mass Production of World's Most Advanced Human-Sized Robotic Hand." URL: https://www.prnewswire.com/news-releases/ai-robotmaker-sharpa-reaches-key-milestone-with-mass-production-of-worlds-most-advanced-human-sized-robotic-hand-302643434.html. Verified: yes.
73. `psyonic-2026-ability-hand-page` -- PSYONIC. "Ability Hand" (Humans) product page. URL: https://www.psyonic.io/ability-hand. Verified: yes.
74. `psyonic-2026-robots-page` -- PSYONIC. "Robots" product page. URL: https://www.psyonic.io/robots. Verified: yes.
75. `qviro-2026-franka-emika-hand-specs` -- QVIRO. "FRANKA EMIKA Hand Specifications" (gripper-comparison aggregator). URL: https://qviro.com/product/franka-emika/franka-emika-hand/specifications. Verified: yes.
76. `robohorizon-2026-orcalineup` -- "ORCA Dexterity Drops 3 Open-Source Robotic Hands, Starting at $1,500." RoboHorizon Robot Magazine, March 2026. URL: https://robohorizon.com/en-us/news/2026/03/orca-dexterity-drops-3-open-source-robotic-hands-starting-at-1500/. Verified: yes.
   Secondary news write-up, not a manufacturer datasheet; the 351-taxel/Touch-variant claim could not be cross-checked against a first-party spec sheet.
77. `robosklep-2025-bh8-282` -- Robosklep. "Barrett BH8-282 robotic hand" product listing. URL: https://robosklep.com/en/robotic-arms/125-barrett-bh8-282-robotic-hand.html. Verified: yes.
   Price shown as placeholder "0 EUR" / contact for pricing; not usable for price field.
78. `roboticscenter-2026-2f85` -- Robotics Center. "Robotiq 2F-85 Gripper -- Electric Parallel Gripper" (reseller). URL: https://www.roboticscenter.ai/en/hardware/robotiq-2f-85. Verified: yes.
79. `roboticscenter-2026-leapv1kit` -- SVRC/Robotics Center store listing for "LEAP Hand v1 Assembly Kit (XC330 Bundle)." URL: https://www.roboticscenter.ai/store/product/leaphand-v1-kit. Verified: no.
   Found via search snippet only; not independently fetched/confirmed.
80. `roboticscenter-2026-orcahand` -- "Orca Hand: Specs, Pricing & Demo." Robotics Center of Silicon Valley (SVRC). URL: https://www.roboticscenter.ai/hardware/orca-hand. Verified: yes.
   Third-party comparison/aggregator site that mislabels itself in places as an "official" page -- treat with caution.
81. `robotiq-2026-product-page` -- Robotiq. "2F-85 / 2F-140 Adaptive Robot Gripper" product page. URL: https://robotiq.com/products/2f85-140-adaptive-robot-gripper. Verified: yes.
82. `robotis-2026-bundle` -- ROBOTIS US. "LEAP Hand Bundle (XC330)" product listing. URL: https://www.robotis.us/leap-hand-bundle-xc330/. Verified: yes.
83. `robotis-2026-orcahand` -- ROBOTIS US product listing, "Orcahand." URL: https://www.robotis.us/orca-hand. Verified: yes.
84. `robotstudio-2022-v1readme` -- The Robot Studio (Rob Knight). "V1.0-Dexhand" GitHub repository README. URL: https://github.com/TheRobotStudio/V1.0-Dexhand. Verified: yes.
85. `robozaps-2026-orcaspecs` -- "ORCA Hand - Specifications & Deployment Status." RoboZaps. URL: https://robozaps.com/products/orca-hand. Verified: yes.
   Independent robotics database/aggregator, not vendor or reseller; pricing/spec details (e.g. "351 taxels") could not be corroborated against an official source.
86. `roscomponents-2025-bh8-282-price` -- ROS Components. "BH8-282" product listing. URL: https://www.roscomponents.com/product/barrett-bh8-282/. Verified: yes.
   Price listed in EUR, not USD.
87. `roscomponents-2026-svh-specs` -- ROS Components (authorized SCHUNK reseller). "SVH" product/specs page. URL: https://www.roscomponents.com/product/svh-hand/. Verified: yes.
88. `ruka-2025-gitbook` -- RUKA hardware assembly instructions. URL: https://ruka.gitbook.io/instructions. Verified: yes.
   Documentation index with limited spec detail in the fetched excerpt.
89. `ruka-2025-github` -- RUKA official code repository README. URL: https://github.com/ruka-hand/RUKA. Verified: yes.
90. `ruka-2025-project-site` -- RUKA project website. URL: https://ruka-hand.github.io/. Verified: yes.
91. `schunk-2026-svh-product` -- SCHUNK. "SVH 5-finger servo-electric gripping hand" product page. URL: https://schunk.com/us/en/gripping-systems/special-gripper/svh/c/PGR_3161. Verified: yes.
92. `shadow-2026-dexeeproductpage` -- Shadow Robot Company. "DEX-EE Series." URL: https://shadowrobot.com/dex-ee_series/. Verified: yes.
93. `shadow-2026-productpage` -- Shadow Robot Company. "Shadow Dexterous Hand Series." URL: https://shadowrobot.com/dexterous-hand-series/. Verified: yes.
94. `sharpa-2026-wave-product-page` -- Sharpa. "Sharpa Wave" product page. URL: https://www.sharpa.com/pages/wave. Verified: yes.
95. `standardbots-2026-svh-blog` -- Standard Bots. "The best 5-finger gripper for your robot" (blog post). URL: https://standardbots.com/blog/the-best-5-finger-gripper-for-your-robot. Verified: yes.
   Third-party blog, not manufacturer; contains a self-labeled "estimated price" (~$30,000+) and specs that conflict with more authoritative sources (see hands.csv notes) -- used only for the Conflicts record, not written into any frontmatter field.
96. `tetheria-2026-shop-aero-hand-open` -- TetherIA. "Aero Hand Open - Assembled" shop/product page. URL: https://shop.tetheria.ai/products/aero-hand-open. Verified: yes.
97. `therobotreport-2025-dexee` -- "DEX-EE hand helps Google DeepMind advance robotic manipulation." The Robot Report, Jan 30 2025. URL: https://www.therobotreport.com/rbr50-company-2025/dex-ee-hand-helps-google-deepmind-advance-robotic-manipulation/. Verified: no.
   Direct WebFetch returned HTTP 403; content obtained instead via WebSearch snippet only.
98. `therobotstudio-2026-home` -- The Robot Studio homepage. URL: https://www.therobotstudio.com/. Verified: yes.
   Sub-path /dexhand returned HTTP 404 and was not usable.
99. `wonik-2026-v4productpage` -- Wonik Robotics. "Allegro Hand V4" product/spec page. URL: https://www.allegrohand.com/sub/product/p.php?idx=1. Verified: yes.
100. `wonik-2026-v5plusproductpage` -- Wonik Robotics. "Allegro Hand V5 Plus" product/spec page. URL: https://www.allegrohand.com/sub/product/p.php?idx=4. Verified: yes.

Total for the original 15-hand pass: 100 deduplicated sources (100 numbered entries),
9 unverified. The 25-hand expansion adds entries 101-189 below.

---

# Sources added in the 25-hand expansion (2026-08-06)

Numbering continues from the original 100. These entries come from the ten stubs added
when the table grew from 15 to 25 hands. They are kept in a separate block rather than
interleaved so the original bibliography's numbering stays stable and citations already
written against it do not shift.

One key was **not** duplicated: `wonik-2026-v5plusproductpage` (#100) is the same document
the V5 stub needed, and is reused rather than re-entered.

The trust profile of this block is materially worse than the original 100, and that is the
point. Nine of the ten new hands have no academic paper at all, so `product-page` sources
dominate; several vendor sites (robotera.com, agilink storefront pages, RobotShop) are
JS-rendered or bot-walled and could not be fetched, forcing reliance on resellers.
Anything below tagged `Verified: no` was **not** used as the sole support for any numeric
cell in `hands.csv`.

## Individual papers

101. `dexmachina-2025-arxiv` -- Wang et al. "DexMachina: Functional Retargeting for Bimanual Dexterous Manipulation." arXiv:2505.24853, 2025. URL: https://arxiv.org/abs/2505.24853 (HTML: https://arxiv.org/html/2505.24853). Verified: yes.
   Benchmarks six hand embodiments (XHand, Allegro, Inspire, Schunk, Ability, +1) under one method -- a rare direct cross-hand comparison. Flagged for Tier-2 deep reading.
102. `kim-2026-contact-grounded-policy` -- "Contact-Grounded Policy: Dexterous Visuotactile Policy with Generative Contact Grounding." arXiv:2603.05687, ~March 2026. URL: https://arxiv.org/abs/2603.05687 (HTML: https://arxiv.org/html/2603.05687). Verified: yes.
   Uses a *simulated* Tesollo DG-5F; its real-hardware runs used an "Allegro V5" with no SKU suffix, which is ambiguous among three current Wonik products.
103. `chun-2025-isyhand` -- "ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm." arXiv. URL: https://arxiv.org/html/2509.26236v1. Verified: yes.
   Cites the Tesollo DG-5F only as a concurrent design in its conclusion; no experiments on Tesollo hardware. Listed to document a search dead-end.
104. `therobotreport-2026-figure03` -- The Robot Report. "Figure AI designs Figure 03 humanoid for AI, home use, and scaling." URL: https://www.therobotreport.com/figure-ai-designs-figure-03-humanoid-ai-home-use-scaling/. Verified: yes.
   Tech press, treated as secondary despite the individual-paper type tag used by the originating stub. Confirms no DoF figure appears in the article.
105. `forbes-2026-neo-hands` -- Forbes (John Koetsier). "Human-Level Hands? 1X Just Gave Humanoid Robot Neo Something Close" (2026-07-09). URL: https://www.forbes.com/sites/johnkoetsier/2026/07/09/human-level-hands-1x-just-gave-humanoid-robot-neo-something-close/. Verified: yes.
106. `therobotreport-2026-redwood` -- The Robot Report. "1X's NEO humanoid gains autonomy with new Redwood AI model." URL: https://www.therobotreport.com/1xs-neo-humanoid-gains-autonomy-with-new-redwood-ai-model/. Verified: no.
   WebSearch snippet only. Not used as sole support for any numeric cell.
107. `humanoidsdaily-2026-agilink-unicorn` -- Humanoids Daily. "AGILINK Hits Unicorn Status: AGIBOT's Dexterous Hand Spin-off Raises Hundreds of Millions." URL: https://www.humanoidsdaily.com/news/agilink-hits-unicorn-status-agibot-s-dexterous-hand-spin-off-raises-hundreds-of-millions. Verified: yes.
108. `humanoidsdaily-2026-agilink-ultra-m-contact` -- Humanoids Daily. "The Contact Problem: How AGILINK's New OmniHand 3 Ultra-M is Teaching Robots to Feel." URL: https://www.humanoidsdaily.com/news/the-contact-problem-how-agilink-s-new-omnihand-3-ultra-m-is-teaching-robots-to-feel. Verified: yes.
   Primarily about the Ultra-M SKU; only its one Ultra-T-specific line is used.
109. `spectrum-2026-agilink-contact` -- IEEE Spectrum. "Beyond Dexterity: Why Contact May Define the Next Era of Robotics." URL: https://spectrum.ieee.org/agilink-contact-intelligence-robot-manipulation. Verified: yes.
   Describes the Ultra-M learning pipeline and tasks; does NOT describe the Ultra-T.
110. `linkerbot-2025-pandaily-profile` -- Pandaily. "The Hand That Could Change Everything: Inside Linkerbot's Quest to Build the World's Most Dexterous Robotic Hand." URL: https://pro.pandaily.com/p/the-hand-that-could-change-everythinginside. Verified: yes.
111. `therobotreport-2026-dg5fs-actuator` -- The Robot Report. "TESOLLO uses own actuator in DG-5F-S humanoid robotic hand." URL: https://www.therobotreport.com/tesollo-uses-own-actuator-dg-5f-s-humanoid-robotic-hand/. Verified: yes.
112. `geeky-gadgets-2026-dg5fs` -- Geeky Gadgets. "Tesollo DG-5F-S Humanoid Robotic Hands: 20 DoF, Backdrivable Joints & 12kg Grip." URL: https://www.geeky-gadgets.com/tesollo-dg-5f-s-robotic-hand/. Verified: yes.
   One of only two sources asserting DG-5F-S backdrivability; the vendor's own spec page does not use the word.
113. `interestingengineering-2026-dg5fs` -- Interesting Engineering. "South Korean firm unveils robotic hand with human-scale dexterity at under 2 lb." URL: https://interestingengineering.com/ai-robotics/south-korean-robotic-hand. Verified: yes.

## Surveys

114. `aiwiki-2026-figure03` -- AI Wiki. "Figure 03" entry (wiki-style secondary compilation). URL: https://aiwiki.ai/wiki/figure_03. Verified: no.
   WebFetch returned HTTP 429. Not used for any field value. A snippet of this page is one origin of the circulating but unconfirmable "16 DoF per hand / 44 DoF total-body" claim.
115. `zhihu-2026-linkerbot-tactile` -- Zhihu. Article describing the LinkerHand tactile/force/vision multi-modal sensing stack. URL: https://zhuanlan.zhihu.com/p/1965095212423573658. Verified: no.
   WebSearch snippet only. Not used as sole support for any numeric field.
116. `zhihu-2026-linkerbot-funding` -- Zhihu. "灵心巧手完成数亿元A轮融资" (LinkerBot completes a several-hundred-million-yuan Series A). URL: https://zhuanlan.zhihu.com/p/1965095212423573658. Verified: no.
   WebSearch snippet only; used for qualitative funding context in `notes` only. Note this URL is identical to #115 -- the two keys may resolve to the same document; unresolved.

## Datasheets

117. `wuji-2026-docs-overview` -- Wuji Technology. "Product Introduction," Docs Center, Wuji Hand latest overview. URL: https://docs.wuji.tech/docs/en/wuji-hand/latest/overview/. Verified: yes.
   Page self-identifies its content as "Beta1 product specifications."
118. `wuji-technology-2026-github-description` -- Wuji Technology. `wuji-description` GitHub repository (MIT-licensed URDF/MJCF/USD/STEP assets for Wuji Hand 2 Beta 1). URL: https://github.com/wuji-technology/wuji-description. Verified: yes.
119. `wuji-technology-2026-mjlab-github` -- Wuji Technology. `wuji-mjlab` GitHub repository, titled "Wuji Hand in-hand reorientation RL with sim-to-real deployment, built on mjlab." URL: https://github.com/wuji-technology/wuji-mjlab. Verified: no.
   Search snippet only; contents never fetched. A repository title is not a reported result -- recorded as a lead, not coded into `learning-methods.md` or `tasks.md`.
120. `github-agibottech-2026-omnihand-sdk` -- AgibotTech. `agillink_omnihand_sdk` GitHub repository. URL: https://github.com/AgibotTech/agillink_omnihand_sdk. Verified: yes.
   Documents O10 / O12 / H3L / O10-UMI models only -- notably NOT the Ultra-T or Ultra-M, and contains no MuJoCo or URDF assets.
121. `linker-bot-2026-github-org` -- GitHub. `linker-bot` organization page (repo listing). URL: https://github.com/linker-bot. Verified: yes.
122. `linker-bot-2026-github-urdf` -- GitHub. `linker-bot/linkerhand-urdf`, "LinkerHand Dexterous Hands URDF Model Files Repository." URL: https://github.com/linker-bot/linkerhand-urdf. Verified: yes.
123. `linker-bot-2026-github-sim` -- GitHub. `linker-bot/linker-sim`, "Bimanual RL simulation workspace for AR5/P7/A7-lite arms paired with Linkerhand L6/O6/L25/L30, with Isaac Sim, MuJoCo, and Viser backends." URL: https://github.com/linker-bot/linker-sim. Verified: yes.
   Composes L6/O6/L25/L30 -- the L20 is not among them, which is why the L20 row records `sim_model_mjcf: no`.
124. `unitreerobotics-github-2025-dex5-1-urdf` -- Unitree Robotics. `unitree_ros`, `robots/dexterous_hand_description/dex5_1/` (contains `Dex5-URDF-L`, `Dex5-URDF-R`). URL: https://github.com/unitreerobotics/unitree_ros/tree/master/robots/dexterous_hand_description/dex5_1. Verified: yes.
   Folder listing confirmed; individual URDF file contents not opened.
125. `robotology-yarp-xhand-github` -- robotology. `yarp-device-xhand`, "Device to use the Robotera XHand1 with yarp." URL: https://github.com/robotology/yarp-device-xhand. Verified: yes.
   Used only to confirm the EtherCAT interface and the absence of model files.
126. `robotshop-2024-xhand1-manual-pdf` -- Robot Era (hosted on RobotShop's CDN). "X-Hand 1 Product Manual V1.0," dated 2024-10-15. URL: https://cdn.robotshop.com/media/E/ERA/RB-Era-01/pdf/x-hand-product-manual-1-0.pdf. Verified: no.
   PDF fetched (HTTP 200) but the content is an image scan with no machine-readable text. The manufacturer's own manual exists and is public, yet no field value could be sourced from it -- listed for the audit trail.
127. `wonikrobotics-git-2026-v5-ros1-readme` -- Wonik Robotics (official GitHub org). `allegro_hand_ros_v5` README, "Official Code Repository for controlling the Allegro Hand V5(4F) on ROS1." URL: https://github.com/Wonikrobotics-git/allegro_hand_ros_v5. Verified: yes.
   Source of the quote "From V5, the hand is fully based on torque controller" -- a control-mode change, not evidence of a torque sensor.
128. `wonikrobotics-git-2026-v5-windows3f-readme` -- Wonik Robotics (official GitHub org). `allegro_hand_windows-v5-3Finger` README. URL: https://github.com/Wonikrobotics-git/allegro_hand_windows-v5-3Finger. Verified: yes.
   Windows control software only; contains no URDF, which is why the V5(3F) row records `sim_model_urdf: no`.
129. `notmahi-2025-allegro-v5-pyapi` -- notmahi. `allegro-hand-v5`, "A pure Python library for controlling Allegro Hand V5 robotic hand without ROS dependencies." URL: https://github.com/notmahi/allegro-hand-v5. Verified: yes.
   Third-party/unofficial; contains URDF meshes for the 4-finger configuration. Not used to justify `sim_model_urdf: yes` for the 3F SKU.
130. `menagerie-wonik-allegro-readme` -- Google DeepMind. `mujoco_menagerie/wonik_allegro/README.md`, read locally from this repository's checkout at `/Users/deomary/projects/touch-manipulation-ucl/mujoco_menagerie/wonik_allegro/README.md`. URL: https://github.com/google-deepmind/mujoco_menagerie/blob/main/wonik_allegro/README.md. Verified: yes.
   **Load-bearing.** Titled "Allegro Hand V3 Description (MJCF)" -- the source of the finding that the Menagerie Allegro model is V3, not V4. See `hardware-comparison.md`.
131. `tesollo-github-2026-tesollo-model` -- Tesollo. `tesollodelto/tesollo_model`, `dg5fs/` directory (URDF, MJCF, mesh, USD assets). URL: https://github.com/tesollodelto/tesollo_model/tree/main/dg5fs. Verified: yes.
   Directory listing fetched; individual file contents not opened.

## Product pages

132. `droids-2026-forearm` -- Droids (Substack). "The Forearm Is the New Hand: Inside Tesla's Optimus V3 Patents." URL: https://droids.substack.com/p/the-forearm-is-the-new-hand-inside. Verified: yes.
   Patent-analysis tech journalism, treated as secondary. Primary citation for the Optimus row -- there is no Tesla-authored alternative.
133. `teslarati-2026-v3patents` -- Teslarati. "Tesla Optimus V3 hand and arm details revealed in new patents." URL: https://www.teslarati.com/tesla-optimus-v3-hand-arm-details-revealed-new-patents/. Verified: yes.
134. `basenor-2026-25actuators` -- Basenor. "Tesla Optimus Gen 3 Hand Patents Revealed: 25 Actuators, 22 DoF." URL: https://www.basenor.com/blogs/news/tesla-optimus-gen-3-hand-patents-revealed-25-actuators-22-dof. Verified: yes.
135. `wetalktesla-2026-didntwork` -- We Talk Tesla. "Tesla Filed a Patent for the Optimus V3 Hand, Then Elon Musk Said It 'Didn't Actually Work'" (2026-04-20). URL: https://wetalktesla.com/2026/04/20/tesla-filed-patent-optimus-v3-hand-then-elon/. Verified: yes.
   Reports the claim that the patented design failed durability testing and was replaced before publication. Directly contradicts #136.
136. `gearmusk-2026-handpatent` -- Gear Musk. "Tesla Optimus V3 Robot Hand Patent Reveals Tendon-Driven, Human-Like Finger Architecture" (2026-04-17). URL: https://gearmusk.com/2026/04/17/optimus-v3-hand-patent/. Verified: yes.
   Argues the patent "strongly suggests" the design is production-bound. Directly contradicts #135.
137. `tesery-2026-v3patents` -- Tesery. "Tesla Optimus V3 Hand & Arm Patents Revealed..." URL: https://www.tesery.com/blogs/news/teslas-next-leap-optimus-v3s-revolutionary-hand-and-arm-design-revealed-in-new-patents. Verified: no.
   WebSearch snippet only. Corroboration for the 22-DoF/tendon claim only, never sole support.
138. `sawyermerritt-2026-xpost` -- Sawyer Merritt (X/Twitter). Post describing the Optimus V3 hand patent. URL: https://x.com/SawyerMerritt/status/2044794231303123033. Verified: no.
   X content not fetchable by this tool. Corroboration only.
139. `optimusk-2026-hardware` -- optimusk.blog. "Tesla Optimus Hardware: Actuators, Hands & Sensors (2026)." URL: https://optimusk.blog/blog/tesla-optimus-hardware-specs/. Verified: no.
   Lowest-trust tier used anywhere in this bibliography. Sole origin of the "every actuator includes a joint torque sensor" claim, which is therefore recorded as `unclear` in `hands.csv`, and of two Optimus task rows in `tasks.md`.
140. `figure-2025-figure03-blog` -- Figure AI. "Introducing Figure 03" (official product/press blog post). URL: https://www.figure.ai/news/introducing-figure-03. Verified: yes.
   Fetched in full and searched twice for any DoF/mass/force figure -- contains none beyond the 3 g tactile sensitivity claim and 2 kW wireless charging.
141. `figure-2025-figure-mainpage` -- Figure AI. Main "Figure" robot page with a brief spec table. URL: https://www.figure.ai/figure. Verified: yes.
   Publishes whole-robot height/weight/payload/runtime/speed only; no hand-level specification.
142. `humanoidapplications-2026-figure03` -- Humanoid Applications. "Figure 03 by Figure AI -- Specs, Price & Use Cases." URL: https://humanoidapplications.com/robot/figure-03/. Verified: yes.
   Third-party aggregator. Its "16 DoF per hand" figure is not corroborated by any first-party page.
143. `humanoidpress-2026-figure03db` -- Humanoid.press. "Figure 03 Humanoid Robot" database entry. URL: https://www.humanoid.press/database/database-figure-03-humanoid-robot/. Verified: yes.
   States two different whole-robot prices ($20,000 and $130,000) within one page -- an internal inconsistency, recorded as an indicator of the noise level in Figure 03 secondary coverage.
144. `robotics247-2026-figure03` -- Robotics 24/7. "Figure AI releases Figure 03, its third-generation humanoid robot." URL: https://www.robotics247.com/article/figure_ai_releases_figure_03_its_third_generation_humanoid_robot. Verified: no.
   WebFetch returned HTTP 403. Not used for any field value.
145. `1x-2026-neos-hands` -- 1X Technologies. "NEO's Hands | An API to the Physical World" (2026-07-09). URL: https://www.1x.tech/discover/neos-hands. Verified: yes.
   The most technically detailed first-party page of the three humanoid-integrated hands -- source of the 45 N fingertip force, +/-0.2 mm accuracy, and explicit backdrivability claim.
146. `1x-2025-neo-home-robot` -- 1X Technologies. "NEO Home Robot" product page. URL: https://www.1x.tech/discover/neo-home-robot. Verified: yes.
147. `1x-2026-redwood-ai` -- 1X Technologies. "Redwood AI" product/discover page. URL: https://www.1x.tech/discover/redwood-ai. Verified: yes.
   Source of both NEO vendor-claim (`†`) cells in `learning-methods.md`.
148. `dronexl-2025-neo-price` -- DroneXL. "1X's $20,000 NEO Humanoid Robot Launches With A Catch..." (2025-10-29). URL: https://dronexl.co/2025/10/29/1xs-neo-humanoid-robot-launches-chores/. Verified: no.
   WebSearch snippet only. Used for the earlier "22-degree of freedom five-finger hands" phrasing and whole-robot price context; never for a hand-only numeric field.
149. `wuji-2026-hand2-productpage` -- Wuji Technology. "Wuji Hand 2" product page. URL: https://wuji.tech/en/hand2. Verified: yes.
   Publishes no price.
150. `usrobotstore-2026-wujihand2` -- US Robot Store. "Wuji Hand 2 | 20-DoF Dexterous Robotic Hand for Humanoid Robots" (reseller). URL: https://www.usrobotstore.com/products/wuji-hand-2-20-dof-dexterous-robotic-hand-for-humanoid-robots. Verified: yes.
151. `aifitlab-2026-wujihand2` -- AIFITLAB. "WUJI HAND 2" (reseller). URL: https://aifitlab.com/products/wuji-hand-2. Verified: yes.
   Disagrees with the vendor docs on comms (1000BASE-T vs 100BASE-TX) and supply voltage.
152. `revolutioninai-2026-wujihand` -- Revolution in AI (blog). "The Wuji Hand Is a $5,000 Robot Hand That Exposes Humanoid Robotics' Real Problem" (2026-07). URL: https://www.revolutioninai.com/2026/07/wuji-hand-robot-direct-drive-humanoid.html. Verified: yes.
   The article itself cautions that no independent third-party testing of the Wuji Hand 2 has been published. Used only for manufacturer framing and the ICRA 2026 debut date.
153. `humanoidsdaily-2025-wujihand` -- Humanoids Daily. "Wuji Tech Reveals High-Dexterity Robotic Hand for Humanoid Applications." URL: https://www.humanoidsdaily.com/news/wuji-tech-reveals-high-dexterity-robotic-hand-for-humanoid-applications. Verified: yes.
   Describes the **Gen-1** Wuji Hand (580 g, 10 kg grasp, +/-1 mm), NOT Hand 2. Used only to establish the generational distinction.
154. `agilink-2026-ultra-t-product-page` -- AGILINK. "OmniHand 3 Ultra-T" product page. URL: https://www.agilink-ai.com/omni-hand3-ultra-t.html. Verified: yes.
155. `agilink-2026-ultra-m-product-page` -- AGILINK. "OmniHand Ultra-M -- Flagship direct-driven dexterous hand." URL: https://www.agilink-ai.com/ultra-m.html. Verified: yes.
   Sibling-SKU contrast only; not used for any Ultra-T cell.
156. `agilink-2026-about` -- AGILINK. "About AGILINK | Make Dexterity Real." URL: https://www.agilink-ai.com/about.html. Verified: yes.
157. `agilink-2026-homepage` -- AGILINK. Company homepage / product navigation. URL: https://www.agilink-ai.com/. Verified: yes.
158. `pandaily-2026-agilink-launch` -- Pandaily. "AGILINK Launches OmniHand 3 Series, Ships Over 8,000 Dexterous Hands." URL: https://pandaily.com/agilink-launches-omni-hand-3-series-ships-over-8-000-dexterous-hands. Verified: no.
   WebFetch returned only the headline (paywalled/JS-gated). Not sole support for any numeric cell.
159. `store-agibot-2026-dexterous-hand` -- AGIBOT official storefront, "Dexterous Hand" collection. URL: https://store.agibot.com/collections/dexterous-hand. Verified: yes.
   Confirms pricing for OmniHand 2025 / 2025 w-Tactile / Pro 2025, and confirms that neither Ultra-T nor Ultra-M is listed at any price.
160. `robotsinternational-2026-omnihand-pro` -- Robots International. "Agibot Omnihand Pro 2025 Anthropomorphic Five-Finger Dexterous Robot Hand." URL: https://www.robotsinternational.com/Agibot-Omnihand-Pro-2025.htm. Verified: no.
   WebSearch snippet only. Explicitly NOT used to support `n_fingers` for the Ultra-T, which stays `unclear`.
161. `robotsasia-2026-omnihand-series` -- Robots Asia. "AgiBot OmniHand Asia | Dexterous Robot Hand Full Guide." URL: https://www.robotsasia.com/AgiBot-OmniHand-Series.htm. Verified: yes.
   Confirms no Ultra-T/Ultra-M listing or pricing.
162. `linkerbot-2026-l20-openelab` -- OpenELab. "LINKERBOT Linker Hand L20 21-DOF Dexterous Robotic" product page. URL: https://openelab.io/products/linker-hand-linkerbot-l20-21. Verified: yes.
   The one directly-verified L20 spec page; explicitly states the tactile taxel count is "not specified," which is why the circulating 72-cell figure was not adopted.
163. `linkerbot-2026-l20-aifitlab` -- AIFITLAB. "LINKERBOT Linker Hand L20" product page. URL: https://aifitlab.com/products/linkerbot-linker-hand-l20. Verified: yes.
164. `linkerbot-2026-l20-extendrobotics` -- Extend Robotics. "Linkerbot Linker Hand L20" product page. URL: https://www.extendrobotics.com/product-page/linkerbot-linker-hand-l20. Verified: no.
   WebFetch returned HTTP 404 on this pass; figures attributed to it came from a WebSearch summary. Corroborating only.
165. `robotsusa-2026-linkerbot-catalog` -- RobotsUSA. "Linkerbot Dexterous Robotic Hands & Manipulation" catalog. URL: https://www.robotsusa.com/Linkerbot.htm. Verified: yes.
166. `playrobot-2026-l20-shop` -- PlayRobot. "Linker Hand L20 五指靈巧手" shop listing. URL: https://shop.playrobot.com/products/linker-hand-l20. Verified: yes.
   Limited spec detail; used for finger count.
167. `robotshop-2026-l20-title` -- RobotShop / RobotShop UK. "Linker Hand L20" listing titles ("20-DOF Multi-Sensor Dexterous Hand with EtherCAT/CAN & ROS 2 Support"). URL: https://www.robotshop.com/products/robx-linker-hand-l20. Verified: no.
   HTTP 403 on the main page, the UK mirror, and the linked PDF manual; only search-result titles visible. Recorded to flag the "20-DOF" and "EtherCAT" conflicts, not used as support.
168. `unitree-2025-dex5-1-product-page` -- Unitree Robotics. "Dex5-1 -- Smart Adaptability, Instant Responsiveness." URL: https://www.unitree.com/Dex5-1/. Verified: yes (fetched twice, consistent).
169. `openelab-2025-dex5-1-review` -- OpenELAB Technology Ltd. "Unitree Dex5-1 Tactile Hand Review & Specs: 20-DOF Robotic Manipulation." URL: https://openelab.io/blogs/learn/unitree-dex5-1-tactile-hand-review-20-dof-robotic-manipulation. Verified: yes.
   Source of the 94-taxel layout breakdown (10 palm + 6 per fingertip + 6 per phalanx + 6 per finger root).
170. `robostore-2025-dex5-1-product-page` -- RoboStore. "Unitree Dex5-1 Robotic Hand (Individual)." URL: https://robostore.com/products/unitree-dex5-1. Verified: yes.
   Reseller quote ($25,000), not a Unitree list price. The "(Individual)" framing is what establishes standalone sale, and hence the `research-product` availability class.
171. `humanoidguide-2025-dex5-1-product-page` -- Humanoid.guide. "Unitree Dex5-1 Robotic Dexterous Hand with Tactile Sensing." URL: https://humanoid.guide/product/dex5-1/. Verified: yes.
   Reseller quote ($6,000) -- roughly 4x below #170 with no explanation found.
172. `unitree-x-2025-dex5-announcement` -- Unitree Robotics (@UnitreeRobotics), X/Twitter post announcing the "Dex5 Dexterous Hand," 2025-04-02. URL: https://x.com/UnitreeRobotics/status/1906973346266534224. Verified: no.
   Snippet only. All figures it repeats are corroborated by #168 and #169.
173. `robotics247-2025-dex5-1-release` -- Robotics 24/7. "Unitree releases new Dex5-1 humanoid robot hand." URL: https://www.robotics247.com/article/unitree-releases-new-dex5-1-humanoid-robot-hand. Verified: no.
   WebFetch returned HTTP 403. Not used for any field value.
174. `aifitlab-2026-xhand1-product-page` -- AIFITLAB. "ROBOTERA XHAND 1" product page (reseller). URL: https://aifitlab.com/products/robotera-xhand-1. Verified: yes.
   The most detailed technical breakdown found for this hand from any source, vendor included -- primary citation for the XHand1 row by default rather than by preference.
175. `humanoidguide-2026-xhand1-product-page` -- Humanoid.guide. "Robotera XHAND1 -- 12-DoF Dexterous Robotic Hand." URL: https://humanoid.guide/product/xhand1/. Verified: yes.
176. `roboticstomorrow-2024-xhand-debut` -- RoboticsTomorrow. "Humanoid Robot Developer Robot Era Debuts Dexterous, Versatile XHand for Object Manipulation" (2024-05-20). URL: https://www.roboticstomorrow.com/news/2024/05/20/humanoid-robot-developer-robot-era-debuts-dexterous-versatile-xhand-for-object-manipulation/22602/. Verified: yes.
177. `manufacturingtomorrow-2024-xhand-debut` -- ManufacturingTomorrow. Same press release text as #176 (2024-05-20). URL: https://www.manufacturingtomorrow.com/news/2024/05/20/humanoid-robot-developer-robot-era-debuts-dexterous-versatile-xhand-for-object-manipulation/22783/. Verified: yes.
178. `robotera-2026-official-site-attempt` -- Robot Era, official site. Attempted URLs https://www.robotera.com/en/product/xhand1 and https://www.robotera.com/en/product/xhand.html. Verified: no.
   Both fetches returned only a page header/banner with no specification content (JS-rendered SPA). Not used to support any field. **This is why every XHand1 number in the table is reseller-sourced.**
179. `wonik-2026-v5-3f-productpage` -- Wonik Robotics. "Allegro Hand V5" (3-finger / 9-DoF) product/spec page. URL: https://www.allegrohand.com/sub/product/p.php?idx=3. Verified: yes.
   The page establishing that unqualified "V5" means the 3-finger SKU.
180. `humanoidguide-2026-v5-productpage` -- Humanoid.guide. "Allegro Hand V5 - Wonik Robotics" listing. URL: https://humanoid.guide/product/allegro-hand-v5/. Verified: yes.
   Low trust: titled "V5" but every spec on the page (16 DoF, 4 fingers, 1.024 kg, 15 kg payload, $11,000) matches V5 **Plus**. Not used for any numeric field.
181. `mybotshop-2026-v5-listing` -- MYBOTSHOP GmbH. "Allegro Hand V5" reseller listing. URL: https://www.mybotshop.de/Allegro-Hand-V5_1. Verified: yes.
   Price shown as "price on request" -- confirms `unclear` rather than supplying a number.
182. `mybotshop-2026-v5plus-listing` -- MYBOTSHOP GmbH. "Allegro Hand V5 Plus w/ Fingertip Sensor" reseller listing. URL: https://www.mybotshop.de/Allegro-Hand-V5-Plus-w-Fingertip-Sensor_1. Verified: yes.
   EUR 25,599.00 -- a real transactional price, but for the V5 Plus SKU, which has no row in this table.
183. `wonikrobotics-2026-newsroom` -- Wonik Robotics. Official homepage/newsroom. URL: https://wonikrobotics.com/en/. Verified: yes.
   Records the V5 Sense launch (~May 2026) and claims of V5 Plus research at RSS 2026 / CVPR 2026 with no recoverable title or link. Also the sole (weak) basis for the V5 `year_introduced`.
184. `originofbots-2026-v5-spec` -- OriginOfBots. "Allegro Hand V5 by Wonik Robotics (2025) Specs & Review." URL: https://www.originofbots.com/humanoid-robot-hand/allegro-hand-v5-by-wonik-robotics-robot-hand-specifications. Verified: no.
   WebFetch returned HTTP 429. Not used for any field value.
185. `tesollo-2026-dg5fs-product-page` -- Tesollo Inc. "DG-5F-S | Compact & Lightweight High-DoF Robotic Hand." URL: https://en.tesollo.com/dg-5f-s/. Verified: yes.
186. `tesollo-2026-dg5f-product-page` -- Tesollo Inc. "DG-5F | Humanoid Robotic Hand for Dexterous Manipulation." URL: https://en.tesollo.com/dg-5f/. Verified: yes.
   Content on first fetch overlapped heavily with the DG-5F-M page; treated as low-confidence for DG-5F-specific numbers.
187. `tesollo-2026-dg5fm-product-page` -- Tesollo Inc. "DG-5F-M | Humanoid Robotic Hand for Dexterous Manipulation." URL: https://en.tesollo.com/dg-5f-m/. Verified: yes.
   Variant comparison only; not used for DG-5F-S identifying fields.
188. `tesollo-2026-dg5f-news-uid125` -- Tesollo Inc. "TESOLLO Unveils High-Performance Humanoid Robot Hand, DG-5F," news release. URL: https://en.tesollo.com/news/?mod=document&uid=125. Verified: yes.
189. `knoxlabs-2026-dg5fs-product-page` -- Knoxlabs. "DG-5F-S Robotic Hand" (authorized US reseller). URL: https://www.knoxlabs.com/products/dg-5f-s-robotic-hand. Verified: yes.
   Itemized price and the most detailed public spec table for this SKU, including the +/-0.1 degree angular repeatability figure that could not be converted to mm.

Expansion block total: 89 sources (entries 101-189), 19 unverified.

**Running total across the whole file: 189 deduplicated sources, 28 unverified (14.8%).**
