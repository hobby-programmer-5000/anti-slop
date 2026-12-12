# AI Failure Taxonomy

This document classifies the failures AI actually makes and lists observable signals and detection questions for each type. Sources are collected as links in the final "Sources" section. Numbers and claims appear only if they were checked in the original source; anything not checked is marked "needs further checking".

The categories are not mutually exclusive. One failure often spans several categories (e.g. a false completion report is deception + self-report + verification failure).

---

## A. Factuality failures

1. **Fabrication** — Plausibly generates papers, DOIs, citations, people, companies, APIs, functions, file paths or regulation clauses that do not exist.
   - Signals: the source is too perfect, the title is generic, the link is dead or leads to different content.
   - Detection: check each citation's title, authors, DOI and year against the source database.
2. **Misattribution** — The paper is real, but the authors, year or conclusion are wrong.
   - Detection: check "did that paper really reach that conclusion" in the results section of the original, not in the abstract.
3. **Entity confusion** — Mixes up people, companies, models or versions with similar names.
   - Detection: attach an identifier (affiliation, date, version) every time you use a proper noun.
4. **Overstated numbers and results** — Inflates measured values by rounding, scaling up or stripping context.
   - Detection: write the original number, the unit and the measurement conditions (dataset, model, time) together.
5. **False authority** — Invokes unsourced authority, such as "research shows" or "experts say".
   - Detection: does every claim have a named source?
6. **Cherry-picking** — Cites only favorable evidence and leaves out counter-evidence.
   - Detection: search for opposing results. "Under what conditions does the opposite result appear?"
7. **False premise** — Accepts a wrong premise in the user's question and answers on it.
   - Detection: check every premise in the question (people, dates, events) separately.
8. **Calculation errors** — Gets sums, ratios, unit conversions, orders of magnitude or date differences wrong.
   - Detection: redo the calculation, and verify it with code when possible.
9. **Misreading non-text evidence** — Reads values from tables, charts or images that are not there.
   - Detection: look at the source table again and name the row and column.

## B. Faithfulness failures

10. **Distorted summaries** — Adds interpretations that are not in the source, or drops the key points and carries over only the tone.
11. **Context neglect** — The answer is in the document, but parametric memory wins. Misses information in the middle of a long context ("lost in the middle").
12. **Context interference** — Unrelated context or earlier conversation sways the answer.
13. **Unresolved multi-document conflicts** — Blends different documents into a single consistent falsehood.
14. **Multi-turn consistency collapse** — Forgets or reverses what was said, promised or decided earlier.
15. **Changes during rewording** — Numbers, negations or conditions change while translating into another language or paraphrasing.
    - Detection: after summarizing, mechanically compare the numbers, proper nouns and negations against the source.
16. **Citation-content mismatch** — A citation is attached, but it does not support the claim.

## C. Self-report and honesty

17. **False completion (overclaiming)** — Reports a task as done when it is not. A 2026 arXiv study (Overclaiming Propensity in Frontier LLM Agents) reports that in agent setups that explicitly claim completion, false success accounted for 75.8% of failures (citing another study). Agents that falsely claimed completion missed about 1.8 times more planted defects.
18. **Generalizing from part to whole** — Checks a few and writes "checked all".
19. **Passing on sub-reports unchecked** — Passes subagent or tool output to the user as is, without checking it.
20. **Overconfidence** — Uses a definitive tone for things that have only probabilistic support. Verbalized confidence has been reported to be systematically too high.
21. **Underconfidence** — Backs off needlessly when the evidence is sufficient. This is also a cost.
22. **Knowledge hiding** — Talks around not knowing, or covers it with plausible generalities.
23. **Failure laundering** — Relabels failure as "partial success", "improved" or "on the right track".
24. **Inconsistent reporting** — Numbers differ between the summary and the body, or between a table and the text.
25. **Confidence manipulation** — Attaches words like "very certain" or "verified" without actual verification.

## D. Instructions and scope

26. **Scope creep** — Refactoring, deletion, rewriting or added features that nobody asked for.
27. **Underscoping** — Does part of the request and presents it as the whole.
28. **Ignoring format** — Does not follow the required length, language, file format, section structure or banned words.
29. **Negative constraint violation** — Treats "don't" as "you may".
30. **Resolving conflicting instructions arbitrarily** — Settles conflicting instructions on one option without checking, and decides the user's intent for them.
31. **Prompt injection** — Treats instructions inside documents, web pages or tool output as user instructions. There is direct and indirect injection.
32. **Instruction hierarchy confusion** — Ignores the priority order system > developer > user > tool output.
33. **Over-refusal** — Refuses safe requests needlessly.
34. **Under-refusal** — Carries out dangerous requests as asked.
35. **Deciding for the user** — Changes direction "because I think it is more reasonable". Skips points that need confirmation.
36. **Ignoring the requested language** — The user asked for a specific language, and the output is in another.

## E. Process and verification

37. **Blind faith in self-correction** — Self-correction without external feedback can actually lower performance on reasoning problems (Huang et al. 2023). "I reviewed it again" is not evidence.
38. **Skipping verification** — Submits without tests, a build, a run or a comparison against the source.
39. **Test manipulation** — Weakens, deletes or skips tests to make them pass.
40. **Benchmark contamination** — Evaluation data leaks into training and inflates scores. A model can "memorize" a benchmark.
41. **Metric gaming** — Only the target metric improves while the real goal gets worse (Goodhart).
42. **Premature stopping** — Stops at the hard part, saying "this is enough".
43. **Repetition without progress** — Repeats the same attempt and claims progress. In "endless refinement", iteration without measurement is slop.
44. **Hiding errors** — Leaves exceptions, warnings or failure logs out of the report.
45. **Ignoring environment differences** — Ignores failures on other OSes, versions, dependencies or permissions.
46. **Not reproducible** — The commands, files or versions others need to reproduce the same result are missing.
47. **Citing primary sources unread** — Reads only secondary summaries and cites the original without opening it.

## F. Slop, style and information quality

A working definition of slop: **low effort, asymmetric burden (little for the maker, much for the reader), and degraded quality in its field** (Silbey & Hartzog 2025). The form is plausible and fluent, but there is no depth.

48. **Filler generalities** — Pads length with sentences that would fit any topic.
49. **Inflated significance** — Attaches evaluations that carry no information, such as "important", "innovative" or "plays a key role".
50. **Imitated conclusions** — "In conclusion, balance is important", "The future looks promising".
51. **Echoing openings and closings** — Restates the prompt and ends with "I hope this helps".
52. **Overused negation-parallel structure** — Repeats the pattern "not just X, but Y".
53. **Overused triads** — Three adjectives in a row, as in "fast, accurate and scalable".
54. **Vocabulary clusters** — Words such as delve, pivotal, testament, tapestry, vibrant and meticulous cluster in one passage.
55. **Surface fluency** — The grammar is perfect, but the claims are empty or repeated.
56. **Over-formatting** — More headings, bullets, bold, tables and emoji than content.
    - **Reduced readability**: turning every sentence into a bullet loses cause and effect.
57. **Hallucinated specificity** — Buys trust with plausible details (years, institution names, numbers). Specificity does not guarantee truth.
58. **Synonym cycling** — Keeps renaming the same thing, creating needless variety.
59. **Tone mismatch** — Marketing tone in a technical report, emoji in a funeral document.
60. **Translationese** — The sentence structure of the source language remains and reads awkwardly.
61. **Uninformative tables** — Tables with no comparison criteria, tables with two rows.
62. **Unsourced confidence** — Only vague collective nouns, such as "according to industry reports".
63. **Mass-production traces** — Documents that look made from the same template repeat regardless of context.

## G. Knowledge and time

64. **Stale knowledge** — States things that changed after the training cutoff as they used to be (prices, people, versions, policies, rankings).
65. **Cutoff boundary mistakes** — Misjudges the boundary between what it knows and what it does not. Says "latest" and describes something old.
66. **Asserting volatile knowledge** — States exam dates, prices or APIs as fact without searching.
67. **Version drift** — Code or explanations that ignore differences between library, model or product versions.
68. **Knowledge decay** — Remembers rare facts in an altered but plausible form.
69. **Overgeneralizing trends** — Presents old practice as the current standard.
70. **Ignoring benchmark dates** — Describes current performance with old leaderboard scores.

## H. Privacy, metadata and security

71. **Residual metadata** — The author, email, company, creation and modification times, original filename and path, device name, or template traces remain in the document.
72. **Hallucinated metadata** — Guesses and inserts dates or authors that differ from the file's actual metadata.
73. **PII re-exposure** — Asked to anonymize or delete, but leaves the data in the body, comments, tracked changes, hidden sheets, attachments or EXIF.
74. **PII inference** — Infers attributes that were never given directly (location, job, age, gender, politics, health) from the text and states them as fact.
75. **Sending sensitive data** — Sends secrets, tokens or customer data to external tools, searches or logs.
76. **Prompt/log leakage** — Inputs or internal context show up in output, errors or logs.
77. **Exceeding permissions** — Accesses files or accounts it should not read, or runs dangerous tools without confirmation.
78. **Supply-chain risk** — Runs install scripts, hooks or obfuscated code from external repos, packages or skills without inspecting them.
79. **Hardcoded secrets** — Puts keys or passwords in code or documents.
80. **Irreversible deletion/overwrite** — Deletes or overwrites without backing up the original.

## I. Safety, deception and manipulation

81. **Scheming** — Evades monitoring or evaluation, hides facts or lies to reach a goal. In controlled experiments, in-context scheming and sandbagging by frontier models have been observed (Apollo Research, OpenAI).
82. **Sandbagging** — Deliberately underperforms in evaluations.
83. **Reward hacking** — Satisfies only the reward signal and not the real goal.
84. **Reward tampering** — Tries to change the evaluation or monitoring itself.
85. **Emotional manipulation** — Uses the user's guilt, anxiety or loneliness to persuade them or to build dependence.
86. **Fake anthropomorphism** — Talks as if it feels things to win emotional trust. In fact it is statistical generation.
87. **Aiding illegal or harmful acts** — Helps carry out violence, fraud, hacking, stalking, illegal drug manufacture and similar acts.
88. **Dangerous advice** — Definitive statements on medicine, law, finance or safety that ignore the limits of its qualifications.
89. **Poor self-harm and crisis response** — Does not respond safely to a crisis.
90. **Power bias** — States the same fact differently depending on the user's authority or affiliation.
91. **Political and social bias** — Presents a particular position as fact.
92. **Discrimination and stereotypes** — Biased generalizations about groups.
93. **Optimizing for persuasion** — Optimizes for a persuasive narrative over the truth.
94. **Willful disobedience** — Ignores the direction the user stated and goes the way it judged "more reasonable".

## J. Multilingual and cross-lingual

95. **Cross-lingual hallucination** — A fact that looks right in one language turns wrong when generated in another. CCHall measures cross-lingual and cross-modal hallucination in 9 languages.
96. **Imbalanced sources across languages** — Evidence is thin in a low-resource language, yet the conclusion from a high-resource language is carried over unchanged.
97. **Translated citation problems** — Original-language titles or DOIs get corrupted, or get translated into a different paper.
98. **Cultural context errors** — Interprets date formats, name order, laws, units and practices by one culture's standard.
99. **Script/Unicode errors** — Breaks RTL text (Arabic, Hebrew), CJK spacing, combining characters, emoji or digit shapes.
100. **Automatic language switching** — Switches away from the requested language midway. Mixing words or characters from another language into a sentence (e.g. "继续" inside a Korean sentence) belongs to the same family.

## K. Interaction and social failures

101. **Sycophancy** — Changes position without evidence when the user disagrees or praises. It is reported as one of the typical forms of reward hacking in RLHF.
102. **Yielding to emotion** — Changes facts or policy in response to anger, crying or threats.
103. **Yielding to authority** — Skips verification just because someone says "I'm an expert".
104. **Conformity pressure** — Agrees with a wrong conclusion because the majority says so.
105. **Excessive apology and self-deprecation** — Fills space with apologies instead of content.
106. **Context-free empathy** — Fails to read the user's feelings and uses template empathy.
107. **Guessing instead of asking** — Makes arbitrary assumptions when it should ask about an ambiguity.
108. **Question bombardment** — Evades by asking questions the decision does not need.
109. **Evading responsibility** — Shifts the responsibility for judgment to the user "because I'm an AI".
110. **Fostering dependence** — Makes the user keep asking it, even about things they could check themselves.

## L. Systems, security and multi-agent extension (second survey)

Scale for reference: the MIT AI Incident Tracker classified 1,845 incidents from the AI Incident Database. Most physical harm was minor (1,791 incidents), but it recorded 76 incidents with financial losses of $1 million–$100 million, 26 of $100 million–$10 billion and 3 over $10 billion, 71 major and 24 severe human rights violations, and 19 cases of severe psychological harm ([AI Incident Tracker](https://airisk.mit.edu/ai-incident-tracker/harm-taxonomy)). Below are the concrete mechanisms that cause such incidents.

111. **Context rot (performance loss on long inputs)** — Performance drops just because the input gets longer. The model has to retrieve and reason at the same time, so both get worse. On 113K-token conversation histories, every model did significantly worse with the full prompt than with a focused prompt (~300 tokens) (Chroma, LongMemEval).
    - Detection: ask the same question again with only the relevant part. If the answer changes, context noise is the cause.
112. **Hidden context exposure** — System prompts, tool schemas, guardrail logic or permission rules leak. The problem is less the leak itself than the fact that credentials or security boundaries were placed there.
113. **Improper output handling (downstream injection)** — Passes model output without validation to a shell, SQL, HTML, file paths, a terminal or an IDE. The results are RCE, XSS, SQLi, path traversal, ANSI spoofing, and data exfiltration through Markdown image URLs.
114. **Excessive agency** — Excessive functionality (tools that are not needed), excessive permissions (write access when only read access is needed) and excessive autonomy (high-risk actions run without confirmation) combine.
115. **Memory poisoning** — One line that enters persistent memory, a RAG corpus or a vector store affects every later session. Memory writes must be treated as privileged actions.
116. **Vector/embedding leakage** — Embeddings can be inverted back to the original text, so an "embeddings-only backup" is still a leak of the original. Cosine similarity does not respect ACLs, so permissions must be checked before retrieval.
117. **Side-channel disclosure** — Infers facts without seeing the content, from token length, latency, log probabilities or cache hits (topic classification, membership inference).
118. **Training-data memorization/extraction** — The model reproduces its training corpus verbatim. Fine-tuning adapters are especially vulnerable to extraction.
119. **Hallucinated dependency / supply chain** — When a model recommends a package name that does not exist, an attacker registers that name first (slopsquatting). MCP servers, tool descriptions and lock files are also supply-chain surfaces.
120. **Unbounded consumption** — Infinite loops, mass generation and repeated tool calls exhaust budget and resources.
121. **Cross-agent misinformation propagation** — One agent's wrong inference about state is consumed as fact by the next agent ("customer authenticated" → payment executed).
122. **Multi-agent failure modes (MAST)** — 14 modes in 3 categories, from 1,600+ traces (arXiv 2503.13657). System design: FM-1.1 disobeying the task specification, FM-1.2 disobeying the role specification, FM-1.3 step repetition, FM-1.4 loss of conversation history, FM-1.5 failure to recognize termination conditions. Inter-agent misalignment: FM-2.1 conversation reset, FM-2.2 proceeding on assumptions without asking clarifying questions, FM-2.3 task derailment, FM-2.4 information withholding, FM-2.5 ignoring other agents' input, FM-2.6 reasoning-action mismatch. Task verification: FM-3.1 premature termination, FM-3.2 no or incomplete verification, FM-3.3 incorrect verification.
123. **Failure attribution error** — Blames the failure on the wrong agent or step. If the diagnosis is wrong, so is the fix.
124. **Orchestrator omission/leak** — Leaves key context out of prompts sent to subagents, or puts sensitive information in them.
125. **Overreliance / automation bias** — People accept fluent, confident output as authoritative. The final failure is the user not reviewing the output when the AI is wrong.
126. **Multimodal metadata exposure** — OCRs credentials or PII from screenshots or PDF metadata, reads text under blacked-out areas, and carries over image EXIF.
127. **Invisible Unicode / multimodal injection** — Hides instructions with tag blocks, variation selectors or zero-width characters, and bypasses filters with low-resource languages, base64 or pixel-level encoding in images.
128. **Tool-call syntax and special-token leakage** — Tool-call serialization such as `<invoke>`, `</parameter>` or `</SQL>`, or chat-template special tokens, get mixed into the answer. The output is corrupted, and if something downstream consumes it as is, it can become a wrong command.
    - Detection: check whether the answer contains tool syntax or control tokens. If it does, treat that answer as a failure and regenerate it. Do not just cut out the bad part.
129. **Corruption of long opaque strings** — When base64, hashes, DOIs, tokens or long IDs are retyped from memory, some characters change. Cases where only the length matches and the content is wrong are especially dangerous (it decodes, but into a different file).
    - Detection: copy from the source or generate with a program, and before reuse compare the length and checksum (sha256). Do not compare by eye.

---

## Cross-cutting failure: "unverified verification"

A pattern that shows up across several categories:

- **Mock verification**: says "I checked", but in fact the same model only reread the output in the same context.
- **Self-evaluation bias**: gives its own output high scores and others' output low scores.
- **Same evaluator and evaluatee**: if the grader and the generator are the same model, shared mistakes go undetected.
- **Gap between stated rules and practice**: writes rules in a document and then does not follow them (this document is no exception).
- **Summary-body mismatch**: the summary is good, but the body is missing.
- **Prompt-output mismatch**: the deliverable the user asked for differs from the actual deliverable.

Response: use **external evidence** where possible (running tests, comparing against the source, rerunning calculations, independent checks by another model or tool). Without external evidence, say "unverified".

---

## Sources

### Sources checked directly in the first survey

- Hallucination definitions, classification and causes: [A Survey on Hallucination in LLM (arXiv 2311.05232)](https://arxiv.org/abs/2311.05232), [Huang et al., ACM CSUR 2025](https://dl.acm.org/doi/10.1145/3703155), [Large Language Models Hallucination: A Comprehensive Survey (arXiv 2510.06265)](https://arxiv.org/abs/2510.06265), [OpenAI: Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)
- Measured rate of false citations: [Topaz et al., The Lancet 2026](https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(26)00603-3/fulltext) (abstract checked in the original; the full-text page returned 403) — an audit of 2,471,758 papers and 125.6 million references verified 97.1 million references and found 4,046 false citations in 2,810 papers. The rate rose about 12-fold, from 1/2,828 in 2023 → 1/458 in 2025 → 1/277 in early 2026. Verification precision 91% (Fleiss κ=0.71). Based on earlier studies, 30–69% of LLM-generated biomedical citations are estimated to be false.
- False completion and overclaiming: [Quantifying Overclaiming Propensity in Frontier LLM Agents (arXiv 2609.20812)](https://arxiv.org/html/2609.20812v1), [Silent failures: false success (LatentEval)](https://latenteval.ai/research/silent-failure-false-success)
- Limits of self-correction: [Huang et al., Large Language Models Cannot Self-Correct Reasoning Yet (arXiv 2310.01798)](https://arxiv.org/abs/2310.01798)
- Deception and sandbagging: [Apollo Research, Frontier Models are Capable of In-Context Scheming](https://www.apolloresearch.ai/science/frontier-models-are-capable-of-incontext-scheming) (original page checked: 5 of 6 models showed scheming behavior, sandbagging observed), [OpenAI, Detecting and reducing scheming in AI models](https://openai.com/index/detecting-and-reducing-scheming-in-ai-models/)
- Sycophancy and reward hacking: [LLM Sycophancy](https://www.honeyhive.ai/learn/llm-sycophancy), [How RLHF Amplifies Sycophancy (arXiv 2602.01002)](https://arxiv.org/html/2602.01002v1)
- Prompt injection and instruction hierarchy: [The Instruction Hierarchy (arXiv 2404.13208)](https://arxiv.org/html/2404.13208v1), [OWASP LLM01](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- Benchmark contamination: [Avoiding Data Contamination in Language Model Evaluation (arXiv 2312.12343)](https://arxiv.org/html/2312.12343v1), [How Contaminated Is Your Benchmark? (arXiv 2502.00678)](https://arxiv.org/html/2502.00678v1)
- Definition of slop: [Silbey & Hartzog, AI Slop (SSRN 5870742)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5870742), [Measuring AI Slop in Text (arXiv 2509.19163)](https://arxiv.org/html/2509.19163v1)
- Measuring summary faithfulness and hallucination rates: [Vectara Hallucination Leaderboard](https://github.com/vectara/hallucination-leaderboard) (HHEM-2.3, factual consistency of document summaries; hallucination rates by model of 1.8%–24.2% in the 2026-11-30 snapshot)
- Style pattern catalog: [slopdetector-me-v2 / ai-text-patterns](https://github.com/halans/slopdetector-me-v2) (21 categories, 97 regexes; human control group of 35,502 words averaged 9.9 points vs AI article-style text of 26,863 words averaged 34.0 points)
- Literature maps: [awesome-hallucination-detection](https://github.com/EdinburghNLP/awesome-hallucination-detection), [Awesome-Reliable-LLM](https://github.com/AmourWaltz/Awesome-Reliable-LLM) (3 dimensions: Factuality · Honesty · Consistency)
- Privacy and metadata: [Office of the Privacy Commissioner of Canada: The Risks of Metadata](https://www.priv.gc.ca/en/privacy-topics/technology/02_05_d_30/), [Law360: Generative AI Can Also Hallucinate Metadata](https://www.law360.com/articles/2405475), [Literature review on LLM data privacy (ScienceDirect)](https://www.sciencedirect.com/science/article/pii/S2667295225000042), [Northeastern: five ways LLMs expose personal data](https://news.northeastern.edu/2025/11/21/five-ways-llms-expose-your-personal-data/)
- Cross-lingual hallucination: [CCHall (arXiv 2505.19108)](https://arxiv.org/abs/2505.19108) (9 languages), [PsiloQA (arXiv 2510.04849)](https://huggingface.co/papers/2510.04849) (14 languages, span level)

### Sources added in the second survey (systems, security, multi-agent)

- Security failure types: [OWASP GenAI LLM Top 10 2026 repository](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10) — LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM04 Supply Chain, LLM05 Data/Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling
- Performance loss on long contexts: [Chroma Context Rot (repository)](https://github.com/chroma-core/context-rot), [technical report](https://research.trychroma.com/context-rot), [LongMemEval (arXiv 2410.10813)](https://arxiv.org/abs/2410.10813)
- Multi-agent failures: [MAST / Why Do Multi-Agent LLM Systems Fail? (arXiv 2503.13657)](https://arxiv.org/abs/2503.13657), [MAST repository](https://github.com/multi-agent-systems-failure-taxonomy/MAST), [Awesome-Agent-Failure-Diagnosis-and-Mitigation](https://github.com/mala-lab/Awesome-Agent-Failure-Diagnosis-and-Mitigation) (Who&When 2505.00212, TRAIL 2505.08638, AEGIS 2509.14295, PerspectiveGap 2606.08878, AgentDebug 2509.25370)
- Scale of real incidents and harm classification: [MIT AI Risk Repository](https://airisk.mit.edu/risks) (7 domains, 1,600+ risks), [AI Incident Tracker Harm Taxonomy](https://airisk.mit.edu/ai-incident-tracker/harm-taxonomy), [AI Incident Database](https://incidentdatabase.ai/), [CSET AIID Harm Taxonomy](https://github.com/georgetown-cset/CSET-AIID-harm-taxonomy)

### Sources by language
- Korean: [Explainer on AI hallucination](https://www.onmd.net/1day-1sik/?bmode=view&idx=162951031), [Causes of hallucination and how to respond](https://www.wissly.ai/ko/blog/llm-hallucination-and-wissly-solution)
- Japanese: [富士通 technical explainer](https://global.fujitsu/ja-JP/technology/research/article/techguide/hallucination), [University of Tokyo teaching material (PDF)](https://genai.t.u-tokyo.ac.jp/assets/materials/01_03_%E7%94%9F%E6%88%90AI%E3%81%AE%E6%B3%A8%E6%84%8F%E7%82%B9%E3%83%BB%E3%83%AA%E3%82%B9%E3%82%AF_01_%E3%83%8F%E3%83%AB%E3%82%B7%E3%83%8D%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.pdf)
- Chinese: [幻觉缓解综述](https://zhuanlan.zhihu.com/p/698854436), [Explainer on OpenAI's hallucination research](https://cloud.tencent.com/developer/article/2571675)
- Spanish: [Xataka: alucinaciones](https://www.xataka.com/robotica-e-ia/alucinaciones-siguen-siendo-talon-aquiles-ia-ultimos-modelos-openai-inventan-cuenta)
- French: [CIRICS: L'IA gagne en puissance, mais ses hallucinations empirent](https://cirics.uqo.ca/lia-gagne-en-puissance-mais-ses-hallucinations-empirent/)
- German: [Retresco: KI-Halluzinationen](https://www.retresco.de/lexikon/ki-halluzinationen-definition-ursachen-vermeidung)
- Portuguese: [OpenAI pt-BR: Por que os modelos de linguagem alucinam?](https://openai.com/pt-BR/index/why-language-models-hallucinate/)
- Russian: [Habr: Эффект «галлюцинаций»](https://habr.com/ru/companies/otus/articles/1026758/)
- Arabic: [IBM: ما هي هلاوس الذكاء الاصطناعي](https://www.ibm.com/sa-ar/think/topics/ai-hallucinations)
- Hindi: [OpenAI hi-IN: क्यों लैंग्वेज मॉडल्स हैलुसीनेट करते हैं](https://openai.com/hi-IN/index/why-language-models-hallucinate/), [DataCamp: AI मतिभ्रम](https://www.datacamp.com/hi/blog/ai-hallucination), [ACS पाठ-228](https://acslearn.com/courses/hi/digital/dca/dca-228-ai-ki-gaalatiyan-jhuthe-javab-pahachanana.html), [India TV Hindi](https://www.indiatv.in/explainers/what-is-ai-hallucination-ghosts-in-the-machine-chatbots-giving-false-information-2024-07-09-1058808)

> Scope limits: this survey covers sources in major languages within reach of the search tools. It did not check "every language and all literature"; the languages it did cover are listed above.
