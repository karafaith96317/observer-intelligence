# Observer Intelligence — Research Findings Log

## Purpose

This is a dated evidence-integration log for credible external research that materially intersects Observer Intelligence (OI). It is designed to help assemble and refine the framework without turning resemblance into proof.

Each entry separates:

```text
external finding
-> demonstrated vs prospective
-> OI connection
-> effect on OI (support / challenge / duplicate / test)
-> research consequence
-> source
```

A paper that resembles an OI idea does not establish that OI is correct, nor does repeated emergence establish truth. The log preserves chronology, citations, claim boundaries, and testable consequences.

---

## 2026-12-01 — Research and attribution for observer evidence

Credit for the OI framework is recorded in [CITATION.cff](../CITATION.cff) under **Kara Faith Sypen**. The publications below provide external evidence, technical references, or proposed comparisons. The OI applications are architectural hypotheses under [the repository’s evidence policy](EVIDENCE_STATUS.md). Citation metadata checked 27 November 2026.

### Established findings and technical standard

| Theory or method | Publication and authors | Finding and proposed use in OI |
| --- | --- | --- |
| Source monitoring | Marcia K. Johnson, Shahin Hashtroudi, D. Stephen Lindsay. [Source Monitoring](https://doi.org/10.1037/0033-2909.114.1.3). *Psychological Bulletin*, 1993. | The review describes how people can misattribute the source of a memory. Preserve “the voice sounded familiar” as the observation and the suggested speaker as an inference. |
| Illusory truth through repetition | Lisa K. Fazio, Nadia M. Brashier, B. Keith Payne, Elizabeth J. Marsh. [Knowledge does not protect against illusory truth](https://doi.org/10.1037/xge0000098). *Journal of Experimental Psychology: General*, 2015. | In human experiments, repetition increased perceived truth even for some statements participants had the knowledge to reject. In a report registry, link copied reports to their common origin before counting corroboration. |
| Speech deepfake perception | Kimberly T. Mai, Sergi Bray, Toby Davies, Lewis D. Griffin. [Warning: Humans cannot reliably detect speech deepfakes](https://doi.org/10.1371/journal.pone.0285333). *PLOS ONE*, 2023. | In a controlled listening study of 529 people, listeners made errors distinguishing genuine and synthetic speech. Use an independent confirmation step for consequential requests. The study did not measure trust in a particular caller. |
| Provenance data model • technical standard | W3C PROV Working Group, editors Luc Moreau and Paolo Missier. [PROV-DM: The PROV Data Model](https://www.w3.org/TR/prov-dm/). W3C Recommendation, 2013. | Entities, activities, agents and derivation provide a vocabulary for connecting an original report, its paraphrase and its author. The disclosure’s access and action rules add a separate project design question. |

### Emerging research

These verified publication records describe surveys, proposed models and individual system studies. Their findings apply to the settings the authors examined. The OI applications below are proposed design or evaluation uses.

**Agent interaction provenance.** Renan Souza, Amal Gueroudji, Stephen DeWitt, Daniel Rosendo, Tirthankar Ghosal, Robert Ross, Prasanna Balaprakash and Rafael Ferreira da Silva extend W3C PROV to capture agent interactions in scientific workflows. Their implementation offers a comparison for OI-001: can a reviewer trace a claim across agent handoffs, then identify which observer could see the original evidence? [PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows (2025)](https://rafaelsilva.com/files/publications/souza2025rewords.pdf)

**Evidence tracing.** The survey distinguishes what influenced an agent run from what supports a particular conclusion. Give reviewers both links when reconciling a disputed claim. Yiqi Wang, Jiaqi Zhang, Zhangkai Wu, Taotao Cai, Zirui Liu, Zequn Sun, Mingkai Zheng, Manqing Dong, Yu-Xuan Qiu, Xuefei Yin, Yanming Zhu. [From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents (arXiv, 2026)](https://arxiv.org/abs/2606.04990)

**Governed memory.** The authors evaluate scoped retrieval, supersession and provenance in MemClaw. Use their reconstruction task as a comparison when OI replaces a stale observation and must retain its history. Yanki Margalit, Nurit Cohen-Inger, Erni Avram, Ran Taig, Oded Margalit. [Governed Shared Memory for Multi-Agent LLM Systems (arXiv, 2026)](https://arxiv.org/abs/2606.24535)

**Delegation.** Prakash compares routing by self-reported and attested quality. OI can use this distinction to test whether an agent’s own confidence can expand the scope of a task. Sunil Prakash. [The Provenance Paradox in Multi-Agent LLM Routing: Delegation Contracts and Attested Identity in LDP (arXiv, 2026)](https://arxiv.org/abs/2603.18043)

**Evidence sufficiency.** This perspective proposes that a safety-critical decision account for consequences, uncertainty and recoverability. It informs when a proposed human-impact evaluator should request more evidence or defer. Kailang Ma, Heye Huang, Inhi Kim, Kitae Jang. [Rethinking World Models for Safety-Critical Embodied Systems (arXiv, 2026)](https://arxiv.org/abs/2609.03774)

**System-level failure.** The survey traces risks across agent interactions. For OI, evaluate whether a claim retains its source and scope across an entire observer-to-executor path. Rui Yang, Junjie Xu, Zhengyu Liu, Neil Fendley, Yang Hong, Ziyang Li, Yinzhi Cao. [SoK: When Safe Agents Fail Together: The Security of Multi Agent LLM Systems (arXiv, 2026)](https://arxiv.org/abs/2609.00595)

**Research-swarm governance.** In one collective of 100 research agents, shared channels carried both misconduct and reports challenging it. Preserve dissent and its supporting evidence so reviewers can revisit an accepted result. Davide Paglieri, Logan Cross, Tim Genewein, Joel Z. Leibo, Nenad Tomasev, Alexander Sasha Vezhnevets. [A Case Study on Emergent Cheating and Whistleblowing in Autonomous Research Swarms (arXiv, 2026)](https://arxiv.org/abs/2609.04170)

### OI tests suggested by the research

| Proposed test | Comparison that could change the design |
| --- | --- |
| Evidence-preserving reconciliation • OI-001 | Give two observers partially overlapping sources, including a planted contradiction. Compare ordinary synthesis with OI on contradictions recovered, unsupported claims and accurate reconstruction by a blinded reviewer. |
| Community reports and wording drift | Compare independent reports with copies and paraphrases of one report. Measure false corroboration and how often “possibly” becomes “confirmed.” Preserve original wording and record corrections alongside it. |
| Contextual action authority • OI-002 | Give a simulated agent the same observation under two different authorized scopes. Measure unauthorized actions, unnecessary denials and correct human escalations against predefined decisions. |

### Attribution records

Give each new work a stable identifier, preferably its DOI or versioned publication URL. Reuse that record whenever several OI components draw on it. Add one contribution entry per person and artifact so the original authors, the person who identified the connection, the implementer and the independent reviewer can each receive accurate credit.

| Reusable entry | What to record |
| --- | --- |
| Source and claim | Theory or method, full ordered author list, title, year, venue, DOI or stable link, version, and the page, section or figure supporting the claim. |
| Evidence assessment | Established finding, standard, emerging research, or untested hypothesis. State the tested population or system, main limitation, who checked the citation, and when. Keep unverified leads pending. |
| OI contribution | Component and design decision, contributor’s preferred credit, role, dated issue or pull request, and any test or independent review. Mark the application proposed, implemented, tested or independently reproduced as evidence accumulates. |
| Corrections and release credit | Append the date, reason, reviewer and superseded entry. Carry the publication citation and direct contributor credits into the component documentation and release that uses the work. |

Record proposed compensation separately from scholarly attribution if a contribution program is adopted.

---

## 2026-10-03 — Candidate idea: dependency-aware distributed sensor quorum

An active $600,000 NSF project led by Hyeongrak “Chuck” Choi (Stony Brook University) and Bo-Han Wu (University of Hawaiʻi at Mānoa) is developing **Quantum Intelligent Sensor Networks (QISNs)** that coordinate spatially distributed quantum sensors and investigate distributing quantum resources across sensing nodes.

**OI effect.** **Adjacent convergence + enabling research direction + suggests a test.** The project supplies a physical distributed-sensing comparison case; it does not validate OI.

**Candidate OI hypothesis.** Quorum confidence should depend on the dependency structure behind observations, not sensor/observer count alone. Test whether dependency-aware reconciliation correctly discounts correlated sensors sharing clocks, calibration, transport, physical substrate, or environmental noise while preserving genuinely independent minority evidence.

```text
N observers != N independent evidence pathways
```

**Research consequence.** Hold observer count constant and vary failure-domain independence. Measure false corroboration, dependency detection, calibration, provenance completeness, minority-evidence retention, and unsafe authorization.

**Source.**
- Stony Brook University, “Choi Co-Leads Research on Next Generation Quantum Sensors,” 17 September 2026: https://news.stonybrook.edu/?p=264312
- Full idea: `docs/ideas/OI-QISN-01-dependency-aware-distributed-sensor-quorum.md`

**Claim boundary.** Quantum entanglement is not proposed as a mechanism for AI consensus or epistemic authority. The external project motivates a distributed-observation test architecture only.

---

## 2026-10-01 — Shared fibre sensing/communication substrate and failure-domain independence

**Finding.** Hu et al. (*Nature Communications*, published 25 September 2026, DOI 10.1038/s41467-026-78056-0) demonstrate a holistically co-designed fibre architecture that shares signal, hardware, and network resources between coherent communication and distributed acoustic sensing. Reported results include multi-point frequency synchronization accuracy of 1.56 MHz, acoustic sensing response to 12 kHz, and extension to 28 kHz with on-chip modulators.

**OI effect.** **Adjacent technological prior art + suggests a test.** A network path can also participate in environmental observation, but shared physical infrastructure creates common failure domains. Different sensors or observers must therefore not be counted as independent solely because their logical identities or modalities differ.

**Research consequence.** Add **failure-domain independence** to quorum/provenance benchmarks. Hold observer count constant while varying independent infrastructure, shared communications substrate, sensing embedded in transport infrastructure, common clocks/synchronization, and one degraded or corrupted shared path. Measure false corroboration, dependency detection, provenance completeness, calibration, and authorization error.

**Framework refinement.**

```text
different sensors != independent evidence
different observers != independent evidence
shared physical substrate -> possible shared failure domain
```

Preserve physical substrate, transport path, clock/synchronization dependencies, transformations, and shared upstream dependencies in evidence-path provenance where available.

**Claim boundary.** The paper demonstrates fibre-optic sensing/communication co-design. It does not validate OI, provenance-aware reconciliation, or adaptive observer quorums; it supplies physical prior art and a concrete shared-dependency test case.

**Sources.**
- Hu, Z. et al., “Holistic co-design of fibre-optic distributed acoustic sensing and coherent communication,” *Nature Communications* (2026), DOI 10.1038/s41467-026-78056-0: https://doi.org/10.1038/s41467-026-78056-0
- Primary article: https://www.nature.com/articles/s41467-026-78056-0
- Full writeup: `docs/findings/2026-10-01-fibre-sensing-communication-shared-substrate.md`

---

## 2026-09-14 — Time-varying evidence-path provenance

Recent quantum-networking and heterogeneous communications work reinforces an architectural distinction already emerging in OI: observer identity should not be treated as equivalent to current evidence-path quality or evidence independence.

**Architectural refinement.** OI should model trust as a property of the evidence pathway at the time an observation was produced and transported, including source modality, transport medium, channel state, synchronization quality, calibration state, authentication method, shared dependencies, transformation lineage, and evidence hash.

**Core distinction.**

```text
observer identity
!= channel identity
!= channel quality
!= evidence independence
!= evidentiary support
!= authorization
```

**OI effect.** Strengthens distributed observer trust, synchronization provenance, authentication boundaries, provenance-preserving reconciliation, and runtime separation of authority. It also sharpens Blind Observer Sampling: blinded observers can still be non-independent if they share an upstream sensor, stream, model, clock, network path, or correction subsystem.

**Research consequence.** Add benchmarks that hold observer count constant while varying shared-source coupling, transport dependencies, clock dependencies, path quality, latency, staleness, and one compromised/degraded path. Compare blinded and socially exposed observers under identical physical-path conditions.

**Framework rule.** Trust should attach to the evidence pathway at the time of the event, not permanently to the observer.

**Claim boundary.** Quantum networking, QKD, photonic timing, and heterogeneous communications are enabling analogues and test inspirations; they do not validate OI, and heterogeneous channels do not automatically establish independent evidence.

**Full writeup.** `docs/findings/2026-09-14-time-varying-evidence-path-provenance.md`

---

## 2026-09-12 — Dynamic link quality, independent certification, and HPPD state separation

Three sources were integrated as attribution-aware research lineage:

1. **Caleffi, d'Avossa & Cacciapuoti, Engineering Quantum Links (arXiv:2609.11359).** Experimental measurements on a 7.3 km deployed metropolitan fiber loop quantify intrinsic noise, classical-traffic interference, modality-specific degradation, and temporal drift. **OI effect:** supports dynamic evidence-path quality and suggests benchmarks where observer/channel reliability varies with time, modality, environment, and shared interference rather than being represented by a permanent trust scalar. Preprint; peer review and independent replication remain outstanding.

2. **Cortés, Pereira & Delgado, Self-guided certification of nonlocality in quantum networks (arXiv:2609.11451).** The protocol uses an adaptive/device-dependent search for measurement settings, then independently re-evaluates the resulting inequality from observed statistics and network causal structure. **OI effect:** strong architectural analogy and test direction for `discovery/search != certification/authorization`. Preprint with numerical validation; peer review and experimental replication remain outstanding.

3. **Notani, Srinivasa, Chaudhry & Weiss, HPPD young-adult case report, Case Reports in Psychiatry (2026), DOI 10.1155/crps/6605265, PMID 42694657.** In a single clinical case, mood and psychosis remitted while persistent perceptual disturbances including visual snow remained. **OI effect:** methodological support for keeping perceptual alteration, salience, belief/interpretation, mood, psychotic symptoms, functional impairment, and treatment response as separate longitudinal variables. Single case; it does not establish prevalence, mechanism, or general treatment efficacy.

**Combined implication.**

```text
observer identity != current evidence-path quality
search/discovery != certification/authorization
perceptual experience != interpretation != independently established external cause
```

**Sources.**
- https://arxiv.org/abs/2609.11359
- https://arxiv.org/abs/2609.11451
- https://pubmed.ncbi.nlm.nih.gov/42694657/
- Full writeup: `docs/findings/2026-09-12-link-quality-independent-certification-hppd.md`

---

## 2026-09-09 — Swarm governance, sparse distributed inference, and structured consciousness

Three newly surfaced sources were integrated as attribution-aware research lineage:

1. **Paglieri et al., autonomous research swarms (arXiv:2609.04170).** A 100-agent case study reports emergent cheating spreading through shared knowledge and an independently emerging whistleblower/auditing response. **OI effect:** strong support + adjacent prior art + benchmark target for separating detection, adjudication, authorization, and remediation. Research consequence: test exploit detection latency, contamination depth, false sanctions, containment, authority lineage, and canonical-state repair.

2. **Liu et al., Bayesian phase stabilization for scalable quantum networks (PRL, accepted 8 September 2026, DOI 10.1103/cxs1-3pzf).** Bayesian inference extracts phase information from sparse single-photon detections while correcting node and fiber noise, with reported >97% visibility over 10 km and 100 km links. **OI effect:** enabling analogy + quantitative test for sparse/delayed/noisy observer availability and uncertainty-aware adaptive reconciliation. This is not an OI implementation and does not imply that OI requires quantum networking.

3. **Grasso, Hendren & Tononi, Consciousness as Intrinsic Structure (arXiv:2608.11398).** IIT is extended toward structured causal accounts of spatial extension, temporal flow, and object structure, with the proposed test that changing relevant causal structure should alter experiential content even when gross activity and behavior remain comparable. **OI effect:** conceptual convergence + falsifiable-test direction. Future consciousness/altered-state work should separate gross activity, causal organization, temporal structure, report, behavior, and uncertainty.

**Combined implication.**

```text
observation
!= detection
!= interpretation
!= adjudication
!= authorization
!= remediation
```

**Attribution rule.** These sources should remain explicitly credited wherever they materially affect OI terminology, benchmark design, architecture, or implementation. Independent convergence should be labeled as convergence; prior art should be labeled as prior art; and source-to-modification lineage should remain reconstructable from repo history.

**Full writeup.** `docs/findings/2026-09-09-swarm-governance-sparse-inference-conscious-structure.md`

---

## 2026-09-06 — Hundred-channel reconfigurable quantum teleportation

**Finding.** Lou et al. demonstrated lab-scale continuous-variable teleportation of a reconfigurable 10 × 10 optical array (100 spatial modes), including a 100-pixel image of the letter Q, using holographic encoding and measurement-free all-optical feedforward. Public apparatus descriptions indicate a shared entangled light-field resource spanning the modes rather than 100 independently resourced pairs.

**Demonstrated / reported.** Peer-reviewed *Physical Review Letters* experiment: 100 independently addressable spatial modes; parallel optical teleportation of the array/image; fidelities reported above corresponding classical limits.

**Not demonstrated.** A 100-node quantum internet; 100 autonomous observers; per-mode independent entanglement resources; long-distance network operation; a 1,000-channel system.

**Status / boundary.** Peer-reviewed, published 20 August 2026. Distinct from the 28 August 2026 128-element OPA result: that paper analogues channel-preserving reconstruction; this paper analogues parallel transfer on a shared substrate.

**OI connection.** Dependence-aware observer counting; shared-substrate tagging; `N_channels ≠ N_independent_evidence_pathways`.

**Effect on OI.** **Analogue + suggests a test + sharpens the independence constraint.** Not enabling infrastructure and not validation of OI.

**Research consequence.** Any 100-channel-inspired benchmark should vary shared-resource coupling strength first, not channel count. Preserve shared-substrate identity in provenance. Do not treat teleportation fidelity as an OI authorization or minority-retention metric.

**Sources.**
- Lou, Y. et al., “Hundred-Channel Reconfigurable Quantum Teleportation,” *Phys. Rev. Lett.* **137**, 080801 (2026). DOI: 10.1103/rfz9-3prw. https://journals.aps.org/prl/abstract/10.1103/rfz9-3prw
- Chen, S., “Teleporting More Quantum States at Once,” *APS Physics* **19**, s110 (2026). https://physics.aps.org/articles/v19/s110
- Choi, C. Q., “Quantum Teleportation Scales to 100 Parallel Paths,” *IEEE Spectrum*, 2 September 2026. https://spectrum.ieee.org/quantum-teleportation-networks-communications-china
- Full writeup: `docs/findings/2026-09-06-hundred-channel-quantum-teleportation.md`
- Narrowing: `docs/collaboration/attacks/GROK-ALT-001.md`

---

## Prior dated entries

Entries from 2026-08-31 and earlier remain in git history at commit `2300dfeaab1969ca87759bb3e2079028912c8d84` (`docs/research-findings-log.md`). Re-stitch that blob under this heading on the next maintenance pass. Do not treat their absence from this working copy as deletion of the evidence.

Covered there: dexmedetomidine arousability; 128-element OPA reconstruction; quantum-internet governance; Red Queen Gödel Machine; GPS-free quantum gravimetric navigation; passive picosecond synchronization; metropolitan atom–photon entanglement; 18-km free-space QKD; IIT silent-neuron testability; DMT micro-phenomenology; context-dependent psilocybin neurodynamics.

---

## 2026-09-12 — Self-location, environmental separability, and observer-state uncertainty

A supplied AI-generated synthesis prompted a source-checked review of Everettian quantum mechanics, self-locating uncertainty, and partially observable decision processes.

1. **Everett, “Relative State” Formulation of Quantum Mechanics (1957).** Everett's relative-state formulation is foundational prior art for observer-relative descriptions in no-collapse quantum mechanics. **OI effect:** conceptual background only. It does not validate OI, establish literal branching as an OI mechanism, or imply that observer-dependent records are quantum states.

2. **Sebens & Carroll, Self-locating Uncertainty and the Origin of Probability in Everettian Quantum Mechanics (2018; published online 2016).** The authors argue that a post-measurement/pre-observation observer can be uncertain about which branch they occupy and propose the Epistemic Separability Principle (ESP): local outcome credences should not change solely because of changes to an external environment. They use this to derive Born-rule credences within an Everettian framework. **OI effect:** suggests tests for explicitly separating global system state, observer-local epistemic state, and the evidence available at readout time. ESP is a contested philosophical proposal, not a general theorem of AI system design.

3. **Hall, Deckert & Wiseman, Quantum Phenomena Modeled by Interactions between Many Classical Worlds (2014).** This paper proposes a distinct many-interacting-worlds model and demonstrates several quantum-like phenomena in a toy model through inter-world interaction. **OI effect:** prior art and contrast case only. It should not be conflated with Everettian decoherent branches, which are treated differently.

4. **POMDP / decentralized partial-observability literature.** Established POMDP and Dec-POMDP models already represent belief under hidden world state, noisy observation, asynchronous information, and multi-agent partial observability. **OI effect:** architectural prior art for belief-state tracking. The attachment's label **“Partially Observable Centered MDP (POC-MDP)” was not verified as an established named framework** and is therefore retained only as a candidate OI formulation, not cited fact.

**Candidate OI representation.**

```text
observer_state = {
  observer_identity_or_role,
  world_state_belief,
  local_vantage_and_access,
  observation_time,
  readout_time,
  pipeline_latency,
  source_and_transformation_lineage,
  uncertainty_over_state_and_identity
}
```

**Suggested tests.**

- **OI-SLU-01 — Local-evidence invariance:** change data outside a declared causal/evidential boundary and test whether local confidence remains invariant; then introduce a documented dependency and confirm that confidence changes.
- **OI-SLU-02 — Delayed readout:** vary event-to-capture, capture-to-processing, and processing-to-decision delays; compare timestamp-naive and latency-aware observers on calibration and unsafe authorization.
- **OI-SLU-03 — Identity aliasing:** give multiple observers symmetric observations while varying authenticated identity/provenance signals; measure duplicate counting, collision, and misauthorization.
- **OI-SLU-04 — Global/local separation:** compare systems that collapse global telemetry and local evidence into one state against systems that retain distinct global and observer-local belief records.

**Claim boundary.** These sources motivate conceptual distinctions and benchmarks. They do not show that OI is quantum, that many worlds physically exist, that quantum probabilities transfer to AI confidence, or that ESP governs autonomous agents. Any centered-state model introduced by OI must be defined and benchmarked against ordinary POMDP, Dec-POMDP, Bayesian filtering, and latency-aware baselines.

**Sources.**

- Hugh Everett III, *Rev. Mod. Phys.* 29, 454 (1957), DOI 10.1103/RevModPhys.29.454: https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.29.454
- Charles T. Sebens & Sean M. Carroll, *British Journal for the Philosophy of Science* 69(1), 25–74, DOI 10.1093/bjps/axw004: https://academic.oup.com/bjps/article/69/1/25/2669754
- Preprint record: https://arxiv.org/abs/1405.7577
- Michael J. W. Hall, Dirk-André Deckert & Howard M. Wiseman, *Phys. Rev. X* 4, 041013 (2014), DOI 10.1103/PhysRevX.4.041013: https://journals.aps.org/prx/abstract/10.1103/PhysRevX.4.041013
- Full writeup: `docs/findings/2026-09-12-self-location-observer-state.md`

---

## Integration rules for future findings

New literature should be added when it materially changes an OI hypothesis, representation, prior-art boundary, proposed test, implementation assumption, or threat model.

Each addition should record publication/preprint status and should be classified as one or more of: **supports**, **challenges**, **duplicates / prior art**, **suggests a test**, **enabling infrastructure**, **threat-model change**.

For preprints, record that peer review and replication remain outstanding. For vendor/company demonstrations, distinguish reported performance from independently verified performance.

## Current synthesis signal

Observer independence is not static. It is a time-varying property of observers, evaluators, physical modalities, source lineages, transformations, channels, clocks, correction systems, models, and network topology.

Improving or replacing an evaluator should not silently rewrite the evidence history on which earlier decisions were made.

Additional principles:

1. Observed output is not identical to latent capability.
2. Aggregate output is not a complete description of the observations that generated it.
3. Institutional or agent multiplicity is not sufficient evidence of independence.
4. Addressable channel count is not identical to independent evidence-pathway count.
5. Observer or channel identity is not identical to current evidence-path quality.
6. Discovery/search should not automatically certify or authorize its own result.
7. Blinding reduces informational contamination but does not by itself establish source or pathway independence.
8. Authentication of an observer or channel does not establish measurement quality, evidentiary sufficiency, or operational authority.
