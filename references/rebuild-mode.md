# Rebuild mode: sections that an LLM drafted from scratch

Rebuild mode is a separate procedure from the pattern-by-pattern editing in SKILL.md. Instead of editing sentences in place, it removes redundant content, reduces the section to a list of claims, and has the section written again from that list. SKILL.md ("Choosing the method") decides when it is used; the conditions are repeated below.

## When to use it

Use rebuild mode, without waiting to be asked, when the text is a section of a paper that an LLM drafted, for example from bullet points, a fact sheet, analysis output, or a prompt: an Abstract, Introduction, Methods, Results, or Discussion (including its limitations paragraph). The same procedure and rules apply to every section; rules that concern something a section lacks (citations of earlier work, limitations, own results) simply have nothing to act on. If you cannot tell who drafted it, ask that one question. Before you start, tell the author that redundant content will be deleted and the wording will change throughout; every deletion is reported in step 5 and can be restored.

Do not use it for:

- Text the author wrote, or text whose content the author has already approved sentence by sentence. Edit such text in place with the patterns in SKILL.md.
- A section in which a detector marks few or no sentences as AI-written. Judge by the sentence highlights, not by the document verdict: a "mixed" verdict can still mark most sentences. In testing, rebuilding a section with few marked sentences moved it toward the AI side.
- Responses to reviewers and cover letters. Rebuilding responses to reviewers left most sentences marked even with response-specific rules, and cover letters have not been tested. Edit them in place with the patterns in SKILL.md for clarity and obvious AI phrasing only (keeping repeated plain openers, short revision-report sentences, and active present-perfect "We have + past participle"), and do not expect a detector change when the response letter re-summarizes quoted edits at length.
- Fixed text that a journal or institution prescribes (an AI-use declaration, an ethics or consent statement, a data availability statement, a funding statement). Copy it unchanged (step 0).

Quality comes first. The output must be acceptable English academic prose in its own right. A rule in this file never justifies a sentence that is harder to read, a changed claim, or an invented fact.

## What testing showed, and what it did not

The procedure was developed against one commercial detector (document-level verdict and sentence-level highlights) on LLM-written Introductions and Discussions of sleep and psychiatry papers. Treat the following as the state of evidence, not as a guarantee.

- Rewording an LLM-written section in place, however thoroughly, did not change the verdict. This held for phrase rules, sentence splitting and merging, translation round trips, and reordering with all content kept.
- Deletion alone and rebuilding alone each did little. Deletion followed by rebuilding from a claim list moved roughly half to two thirds of the sections from "AI" to "human" on texts that were not used during development. That figure was obtained with one writer model for step 3. The result depends on which model writes: on the same claim list, one model's text was judged human, another's sat on the boundary, and a third's was judged AI. With a writer model other than the tested ones the rate is unknown.
- The procedure in this file was then frozen and run once each, with no detector feedback and no second attempt, on seven LLM-written Discussions that it had not been run on before (an agent for steps 0 to 2 and 4, a Gemini model as the writer in step 3). Six of the seven were judged human, one of them close to the boundary, and one was judged AI. In one of the six, check 1a rejected the first draft (shared wording 0.36); that draft was judged AI when scanned afterwards, and the draft written from the re-expressed ledger was judged human. The changes that step 4 made to the drafts (none to four sentences per section) did not alter any verdict. All seven were terse drafts written from fact sheets, so step 1 deleted little. A second run of the same kind used six new drafts: of four longer Discussions written with mechanisms and implications, three were judged human and one AI; of two Introductions, one was judged human and one stayed on the AI side of the boundary. Step 1 deleted only about 6 to 11 percent of these drafts, because most of their mechanism and implication sentences fell under the never-delete list and were kept as candidates. Across both runs, 10 of 13 sections passed, and two of the three failures were sections of one paper. In the sections that did not pass, the marked sentences were the kinds listed below; in the Introduction it was the gap and aim paragraphs. Neither run covered a writer of the agent's own model family, and the evidence for Introductions is two sections.
- The outcome depends on the text far more than on the rule set. Some sections pass under every variant; a few do not pass under any. Sections dense with causal mediation terminology, and limitation paragraphs that list many one-sentence limitations, were the most resistant. One early Results section made almost entirely of numbers stayed on the AI side under every variant, but later Results sections dense with statistics passed (see below).
- Sentences that the detector marked were mostly of a few kinds: the opening restatement of the study's own results, generic gap and aim sentences, list-like limitation sentences, closing sentences, and hedged mechanism or implication sentences. Cited statements of earlier work in a reporting form ("has been reported to", "previous studies showed that") were the least marked.
- A judgment of "naturalness" by an LLM ran against the detector: LLM judges passed LLM prose and failed human prose. For this reason no step below asks you whether the text "sounds natural".
- Rules 17, 18, and 25 were changed on 2026-12-09, after the tests above, to follow how experienced human authors write (sentence-initial connectives at about the human rate, "In addition" once per paragraph, the form of each cited claim chosen from its evidence status, quantity words for cited studies). The pass rates above were obtained with the earlier rules; the runs with the changed rules are described below.
- With those rules, rebuilt sections were too long and too choppy: on 22 published sections (Claude drafts written from a content list of each, rebuilt by a Gemini writer from the same claim ledgers), 15 of 22 exceeded 105% of the input, sentences averaged 17 words, and 21% had ten words or fewer, because almost every claim got its own sentence. The Length rule and rules 2, 7, 8, and 11 were then changed (2026-12-09) to build longer sentences the human way (predicates of one subject joined, fronted clauses, attached phrases). On the same 22 ledgers and writer, 22 of 22 stayed within 105% (mean 1.02 times the input), sentences averaged 22 words, and 3% had ten words or fewer (human authors: 4%). The author judged the result much better in reading.
- The procedure with these rules (and rule 18 as it now reads) was then run once on four of the author's own LLM-drafted sections used for development (three of four judged human) and, frozen, once on twelve further sections of his manuscripts that no earlier variant had touched (all twelve judged AI before). All twelve were judged human or mixed and stayed within 105% of the input length; three of them were close to the boundary. One run per section, one detector, one author's field (sleep and psychiatric epidemiology).
- A section can sit on the boundary so that the writer's sampling alone decides the verdict: one Discussion, rebuilt ten times from the same ledger with the same rules, was judged anything from AI 100 to mixed. That section stated its main results three times (opening summary, paragraph openings, closing paragraph); with those repeats removed (step 5, author's decision) two of three rebuilds passed instead of one of five. Rewording rules aimed at sentence features (no mirrored contrast such as "whereas" and "rather than") gave no measurable difference.
- Rule 21 was changed after the twelve-section run so that the writer cites a source again when a later sentence returns to it, as experienced authors do. On the four development sections this was neutral to slightly favourable for the detector (same pass count, mean AI score 10 points lower). The twelve-section figures above predate this change.
- On 2026-12-10, after reading rebuilt sections of their own manuscripts, the author decided that repeats of the study's own results are deleted in step 1 without asking (P1 now protects only the first statement of each result). Before that, the repeats were kept as candidates and only recommended for deletion. The twelve-section figures predate this change; the evidence for it is the boundary section above (two of three rebuilds passed with the repeats removed, one of five with them kept) and the author's reading.
- Abstracts, Methods, and Results (2026-12-11). Human-written Abstracts, Methods, and Results of eleven published papers had no sentence marked as AI, so the detector does separate these sections. The frozen procedure was run once each on nine of them from the author's LLM-drafted manuscripts (three per section type; 50 to 67% of sentences marked before). Six went to no marked sentence at all (two of three in each section type), with every number kept and within 105% of the input length. The three that did not were the three sections of one manuscript whose methods and results are a causal mediation analysis (mediation and decomposition terms on every few lines); the marked sentences stayed in the mediation method paragraphs, the mediation estimates, and the abstract's conclusion. A Results section dense with statistics was not by itself resistant: two such sections went to no marked sentence. On a published manuscript that had already been edited with this skill, editing in place reduced the marked sentences only slightly in the Abstract and not at all in the other sections, and rebuilding removed them from the Abstract and the Results and halved them in the Methods.
- Responses to reviewers (2026-12-11, expanded 2026-12-12). Twelve response letters the author wrote before 2022 had no sentence marked as AI (0/679 sentences; median paragraph 28 words, 55% of paragraphs 30 words or fewer, defensive caveat density 2.1 per 1,000 words); across nine LLM-drafted letters from six manuscripts (2024–2026), 57 to 85% of sentences were marked (all three 2026 letters 72 to 85%, AI 100%). Neither editing in place nor paper-style rebuilding reduced that share on two letters; on the most heavily marked 2026 letter (85% marked; median paragraph 131 words, caveat density 7.6 times the human corpus), two no-deletion response-specific rebuilds by an independent Gemini writer lowered prose-only four-word overlap to 0.16 and 0.05 but still left 61 to 65% of sentences marked. The marks depend on the whole letter and on drafting density (re-summarizing edits already quoted under `Changes in the manuscript` and stacking defensive caveats), so prevention belongs at drafting time rather than in post-hoc rewriting.
- Rule 17 and Check 1a (2026-12-11 to 2026-12-12). In the nine-section run above, telling writers to open roughly one sentence in three with a connective turned 4 sentence-initial connectives in the inputs into 62, adding unmotivated "Moreover" and "In contrast" that the author rejected. Replacing that rule with a blanket ban on added connectives passed on an unseen Abstract (58% marked -> 0/12, Human 100%, prose share 0.38 -> 0.20 via check 1a; a same-family writer on another Abstract stayed at 58% vs 69% before), matching human Abstracts (4.6% connective-initial sentences in the eleven-paper corpus). On unseen Methods and Results, however, zero added connectives failed (0/4 sections: 43 to 67% marked) and stripping the 5 to 6 connectives from two passing Results sections jumped them from 0% to 55% and 67% marked, whereas keeping 5 balanced diverse connectives ("In addition", "Similarly", "However", "Moreover", "Finally"—with "In addition" used only once) held 0/18 marked (Human 94%; 5 plain connectives held 0/18, Human 98%), matching human Methods (12.1%) and Results (16.5%). Passive voice in Methods independently halved strongly marked sentences and cut total marked sentences by 12 points. Rule 17 was therefore calibrated by section (lean in Abstracts; balanced, relation-driven connectives in Methods, Results, Introductions, and Discussions, keeping LLM-overused markers sparse) and rule 4 was updated to keep Methods procedures predominantly passive. Validating those updated rules with a strict atomic ledger and verbatim step 3 rules moved an unseen Results section from 53% marked (Mixed 99%) to 0/16 marked (Human 100%, 3 plain connectives, prose share 0.17); on two unseen non-mediation Methods sections (1,125–1,303 words), document-level Human probability rose to 83% and 86% (from Mixed 71%/AI 29% and AI 36%/Human 64%), but sentence-level marks remained at 38% (20/53) and 43% (21/49), clustering in boilerplate sample/ethics/software/AI-disclosure blocks, rapid category-definition sequences, and specialized weighting or regression mechanics. Check 1a reads the prose-only four-word share so sections dense with statistics do not trigger spurious rewrites.

Report these limits to the author when you deliver the output. Do not promise a detector result.

## Procedure

Run the steps in order. Keep the outputs of steps 1, 2, and 5; they form the change report.

### Step 0. Fix what must not change

Before deleting anything, list:

- every number written in digits, with its unit and decimals, including the numbers inside statistics (`chi-square(45) = 179.226`). Number words ("two waves"), labels such as T1 and T2, and digits that belong to a name (COVID-19) are terms, not numbers;
- every citation token (for example `[3]`, `[4,5]`, `(Kim et al., 2013)`);
- every abbreviation, whether or not the section expands it, and every proper name of an instrument, scale, statistical model, or diagnostic category, and any label the input puts in quotation marks. the names of the study's exposures, outcomes, covariates, and groups (for example "insomnia symptoms", "burnout", "commuting time" when the study measured them) are terms too, because a reader takes a changed name for a different variable. Other descriptive words that are not study variables may be phrased freely;
- notation as written: symbols and their spelled-out forms ("beta" stays "beta"), abbreviated months, signs, and brackets;
- the study's own labels for groups, exposures, outcomes, and analyses ("three or more nights per week", "clinically important worsening", "Part 2"), each with the gloss the input gives it at first mention;
- fixed text: the sub-labels of a structured abstract, an abbreviation list, and any statement a journal or institution prescribes (AI-use declaration, ethics or consent statement, data availability, funding). Fixed text is copied unchanged and is not rebuilt.

Write these items, one per line, to a file for the checker's --keep option (check 1a). These are checked mechanically at the end. All of them must survive, except those inside sentences that step 1 deletes and reports.

Also copy the fixed text, in input order, to a second file for step 3 (`fixed.txt`): one block per paragraph or per run of fixed sentences, blocks separated by a blank line. A sub-label stays with nothing after it ("Methods:"). The writer does not write these blocks; the ledger marks their places.

Unlabelled paragraphs after the Conclusions of an Abstract (a statement of significance, highlights, or a plain-language summary) are a separate element. Rebuild them as their own short text from their own claims; a result they repeat from the Abstract is not a P1 repeat.

### Step 1. Deletion

Delete by removing exact spans. In this step do not rewrite, merge, reorder, or add words. After a deletion the rest of the sentence must still be grammatical with at most a capital letter or a comma adjusted; if it is not, do not delete.

Never delete:

- P1. A result of this study, including non-significant results, adjustments, and comparisons. P1 protects the first statement of each result, not its repeats. A later sentence or detachable part that states the same result again, and adds no number, comparison, condition, hedge, or citation that the earlier statement lacks, is a Restatement: delete it without asking the author, and name the earlier statement. Typical repeats are a paragraph-opening sentence that restates the opening summary of a Discussion and a closing paragraph that restates the main results. If the repeat adds anything, it is protected: keep it, and list it as a candidate if you think it should go. In an Abstract, the conclusion states the main result again by design: it is not a repeat.
- P2. A clause that carries a citation.
- P3. A number.
- P4. The explanation of an own result, if it is the only one: for each own result that the text explains, at least one sentence that states the explanation and links it to the result remains.
- P5. A limitation or caveat that is stated nowhere else in the text.
- P6. A definition of a term or abbreviation, and any hedge or quantifier that sets the strength of a claim (may, might, could, partly, some, most, only, not, possibly, suggest).

The never-delete list overrides every class below. When a span fits a class and also falls under P1 to P6, keep it. If you think it should go, list it as a candidate for the author.

Delete spans of these classes. The classes overlap; when a span fits more than one, use the first that fits in table order. The class is only a label for the report.

| Class | What it is |
|---|---|
| Restatement | A sentence or detachable part whose content follows from one or two kept sentences. Name them. |
| Announcement | An uncited sentence that only names the kind of explanation to come ("Several mechanisms may underlie this association."). If it is the only sentence that names the own result being explained, it is the link that P4 protects: keep it. |
| Spelled-out step | An uncited tail that draws a consequence a specialist reader makes unaided (", which can lead to ...", ", resulting in ...", ", and thereby ..."). |
| Padding words | Words whose removal changes neither the claim nor its strength. Typical cases are considerably, further, in turn, thereby, notably, importantly, indeed; delete one of these only when the test holds in its sentence ("considerably" that sets the degree of a cited claim stays; "in turn" that orders a causal chain stays). Hedges are not padding. Connectives that open a sentence (Finally, In addition, However) are not padding; step 3 decides them. "Of note," or "Notably," opening a sentence is the author's marker for a finding the reader should stop at, not padding: keep it (step 2 records it). |
| Unanchored elaboration | An uncited sentence or clause, without own data, that introduces scenarios, mechanisms, or practical consequences found nowhere else in the text. |
| Duplicated caveat | An inline design caveat whose content is also stated in the limitations paragraph. Name that sentence. |
| Admonition | A clause that only instructs the reader about a result ("and should be interpreted with caution") with no reason given. A caution tied to a stated reason (exploratory analysis, no correction for multiple comparisons, small numbers) is a limitation (P5), not an admonition. The result stays. |
| Uncited speculation | A may/might/could sentence or clause that proposes a mechanism, consequence, or explanation and carries no citation of its own. A cited premise before it does not make the speculation cited: in "Nurses more often work nights [11], and this may therefore have affected them", the first clause is protected and the second is speculation. Keep the single most direct explanation of each own result (P4); delete the other explanations and every further step of a speculative chain. |
| Summary one-liner | A sentence that sums up, restates, or generalizes what the paragraph already said, including a closing sentence that wraps up and a sentence that announces what follows. The concluding paragraph of a Discussion ("In conclusion, ...") is not a summary one-liner: keep it, like the conclusion of an Abstract. |
| Narrated arithmetic | A sentence that re-expresses numbers already given, or tells the reader what a number already shown means. |

When the span to delete is a clause or a tail and the rest of the sentence would not be grammatical, delete the whole sentence if it carries no citation, no number, and no own result. Otherwise keep it and list it as a candidate.

"It is uncited" or "the text would still be understandable" is not by itself a reason to delete. Delete only for the classes above, and do not aim for a deletion rate. In testing, LLM drafts written with free elaboration lost about 20 to 30 percent of their words in this step, and terse drafts written from a fact sheet lost almost nothing. Both are normal. For a freely elaborated draft, always read twice: after the first pass, go once more through every sentence that has no citation and no number, and check it against Unanchored elaboration, Uncited speculation, and Summary one-liner. This is a second look for missed spans, not a quota. A terse draft needs one reading.

Deletion must be uneven. Whatever carries the paper (the main finding with its comparison and its explanation; in an Introduction, the earlier findings on the variables of the aim, the closest earlier study, the gap, and the aim) keeps all of its detail. Do not thin every paragraph by the same amount. If you are unsure whether a claim is core, keep it and list it as a candidate for the author.

Record every deletion with its class and, where the class requires one, the kept sentence that still states the content.

### Step 2. Claim ledger

Convert what remains into a list of claims. The writer in step 3 works from this list and not from the sentences, so the list must carry every claim, relation, condition, comparison, hedge, citation, and number, and must not carry the original wording or sentence structure.

- One line per claim (a single atomic proposition), formatted in the 13-column table below. Split compound and multi-clause sentences into separate rows so original sentence boundaries do not survive into step 3: as a sanity check, a properly atomic ledger typically averages about 12 to 18 input words per claim (never 28+ words per claim summarizing whole sentences on one row).
- Fields are short keyword phrases in your own words, not sentences and not phrases lifted from the input. Only the step 0 items are copied exactly: numbers, citation tokens, abbreviations, proper names, quoted labels, and notation. Everything else is re-expressed ("had greater difficulty in organizing tasks and adapting to frequent changes in protocols" becomes "task organization harder; protocol changes frequent"), including two- and three-word modifier pairs and the order of non-fixed lists (leaving fixed sets such as fit indices or journal-standard sequences in order). This matters: in testing, a ledger that kept the input's phrases or list order pushed four-word prose overlap above 0.35 (and kept two- and three-word overlap high even when shorter sentences lowered four-word overlap), whereas re-expressing surrounding keywords dropped prose overlap and produced text judged human.
- For each claim record: paragraph number; type (study design or sample, procedure, measure, analysis, own result, prior finding, interpretation, mechanism step, limitation, implication, aim, definition); subject; predicate; object or condition; comparison; population and time; hedge; relations to other claims (explains, consequence of, supports, detail of, addition to, contrasts with, concession to, consistent with, mediates, caveat of); citation tokens; numbers.
- Evidence status of each cited claim (SKILL.md Pattern 37: E established, B body of studies, S one or a few reports, C conflicting, M mechanism), taken from what the input, the author's notes, or a CEC sheet show. Explicit wording in the input counts ("a recent study", "several cohort studies", "remains controversial"); the number of citations alone does not. If nothing shows it, write "not recorded"; do not guess. Rule 18 uses this field.
- Hedge: every word that sets the strength of the claim, exactly as written, including quantifiers (largely, usually, only) and the tense of a modal ("may have"). If the input puts two such words on one claim ("suggest ... may"), record both.
- Emphasis: when a kept sentence opens with "Of note," or "Notably,", write "emphasis: Of note" (or "Notably") on its claim.
- Connective: when a kept sentence opens with a connective that links it to the sentence before (However, In contrast, Therefore, Thus, Similarly, For example, In addition, Moreover, Furthermore, Finally, Next), write "connective: However" (or the word used) on its first claim. Record only connectives the input actually has; a relation you infer goes in the relations field, not here. Emphasis and connective markers, design and data-collection wording, "associated with", and standard collocations are the only wording besides the step 0 items that the ledger carries over.
- A negative or non-significant result is a claim; write "no significant association" (or the input's wording of it) in the predicate.
- Study design and data collection (prospective or retrospective, newly collected or existing data, sites, protocol), the association wording ("associated with"), and the standard collocations of medical papers ("written informed consent was obtained", "approved by the institutional review board", "multivariable logistic regression analysis", "lost to follow-up", "sensitivity analysis") are copied in the input's words, like the step 0 items. Re-expressing them changed what the study was in testing ("assessed under one protocol at nine institutions" became "Using one shared protocol at nine sites", which reads as reused data).
- Granularity: items of a list become separate claims when each has its own number, citation, or hedge; otherwise the list is one claim. Note the order of items when the input reports them as a fixed set (fit indices, for example).
- When one citation or one hedge covers several claims, mark it as shared on each of them.
- A claim made of statistics will look like the input because its numbers and notation are copied. That is expected; the words around them are still yours.
- Do not add a list of "terms to use exactly" beyond the step 0 items, and do not split a sentence into more claims than it has propositions.
- Do not resolve what the input leaves open (an unnamed comparison group, an unstated time point, a "this" with two possible referents). Record it as "not specified" and list it for the author in the change report.
- Record only what the input states. A comparison, a contrast, a frequency, or a label you infer is not a claim, even when it seems implied: in testing, ledgers turned "mainly" into "rather than researcher-rated functioning", added "daily" and "(users vs non-users)", and the writer then printed them.
- Mark the place of each block of fixed text with [FIXED 1], [FIXED 2], ... in input order: on a line of its own where the block is a paragraph or a sub-label, or between the claims it stands between inside a paragraph. Fixed text stays where the input has it; do not move it into a paragraph of its own.
- Relations come from the text that remains after step 1. Do not carry over a relation that only a deleted sentence stated.
- Keep the original order of paragraphs and claims. Paragraph numbers follow topics, not the input's line breaks: when consecutive input paragraphs report the same analysis for another time point, group, or model (T1 results, then "At T2, a similar pattern emerged"), give them one paragraph number, as an author would write one paragraph.

### Step 3. Writing from the ledger

The writer must not see the original sentences, and which model writes matters (see "What testing showed"). Save the ledger to a file and build the writer's prompt with the bundled script:

```bash
python "${CLAUDE_SKILL_DIR}/scripts/build_writer_prompt.py" ledger.md --section Methods --input input.txt --fixed fixed.txt -o writer_prompt.txt
```

`--input` is the section as the author gave it, before step 1; its word count is N in the Length rule, because the author's standard is that a rebuilt section is never longer than 105% of the input. `--fixed` (leave it out when the section has no fixed text) takes the fixed text's words out of N and out of the cap, so that the draft plus the fixed text stays within 105%, and tells the writer to copy the [FIXED n] markers. The script is in the `scripts` folder next to SKILL.md; use that path if the variable is not set, and `python3` if `python` is not available. The prompt it writes holds the section name, the fixed content (every claim with its exact hedge, comparison, condition, and relations; no new claim, interpretation, evaluation, summary, or preview; paragraphs and claims in ledger order; numbers, citation tokens, and defined terms exactly as in the ledger), the whole of [writing rules](writing-rules.md) with N filled in, and the ledger. It never holds the input text.

The writer receives this file unchanged. Do not summarize, shorten, reorder, or add to it. In testing, a condensed copy of the rules made the writer vary words for variety and polish its prose, which pushed the same ledger from 0/16 marked sentences (Human 100%) to 7/14 marked.

Choose the writer in this order and tell the author which one you used:

1. A model of a different family, when the author has one available from the command line. This is the tested arrangement: the reported figures were obtained with a Gemini model as the writer. Ask the author before sending anything to another service. Pass the whole prompt file as the prompt.
2. A subagent of your own model family. Give it only the path of the prompt file and the instruction to read that file and return what it asks for. In testing this passed on some sections and failed on others where the Gemini writer passed. Say so in the change report.
3. If you can start neither, read the prompt file and write from it yourself without looking back at the input, and tell the author that this variant was not tested.

The writer returns the text in a ```text block. Save the reply and take the draft out of it unchanged:

```bash
python "${CLAUDE_SKILL_DIR}/scripts/build_writer_prompt.py" --extract writer_reply.txt --fixed fixed.txt -o draft.txt
```

With `--fixed`, each marker is replaced by its block unchanged; the script stops if a marker is missing. If a check in step 4 sends the section back to the writer, build the new prompt with the same command (after re-expressing the ledger for check 1a); for length, add nothing to the prompt, because the Length rule in it already states the cap.

If you cannot run the script, build the same prompt by hand from the template at the top of `scripts/build_writer_prompt.py`: paste the whole of writing-rules.md into it, replace "N words (step 3 gives the writer this number)" and "1.05 N words" with the two counts (minus the fixed text's words), and copy nothing else.

### Step 4. Checks on the draft

1. Numbers, citations, and defined terms: run the bundled checker with `--original` and `--keep` as in 1a. Review added and missing numbers and every step 0 item without an exact match. The checker ignores whitespace differences but flags changes in case. Account for step 1 deletions. Check repetitions, first-use definitions, and which result each value belongs to by hand. Check for new items too. If the prose share is N/A, compare clauses by hand.
1a. Shared wording: run the checker with --original and with --keep set to the step 0 list, and read the "prose only" share (the share of the draft's four-word sequences that also occur in the input, leaving out citations and every sequence that touches a number, an abbreviation, or a step 0 item, which are shared by necessity). In testing, rebuilt sections that were judged human mostly shared about 0.15 to 0.30 of their prose. If the prose share is above 0.35, the ledger or the writer carried the input's wording: re-express those ledger fields in plainer keywords (step 2) and have the section written again, once. Re-express only the words around the step 0 items, never a step 0 item, a standard statistical or methodological term or collocation, design wording, or a study label (a re-expressed ledger produced "working rule" for "operational criterion" and "slope" for "coefficient"). Do not lower the number by swapping synonyms in the draft. If you cannot run the checker, compare the draft with the input sentence by sentence and look for clauses that survived whole.
2. Coverage: go through the ledger claim by claim. Each claim is in the draft with the same subject, predicate, condition, comparison, hedge strength, relations, and citations. List anything in the draft that is not in the ledger and remove it. Then read the draft against the input itself, not the ledger: a comparison, contrast, frequency word, or label that the input does not state came from the ledger or the writer and is removed too; so is a change in the design, the population, or which group a number belongs to.
3. Writing rules: read the draft against [writing rules](writing-rules.md). Fix a sentence that breaks a rule; repair at most twice, then report what remains instead of rewriting further.
4. Reader clarity: apply the audit in [reader clarity](reader-clarity.md) and final check 12 in SKILL.md (subject–verb distance, topic and stress, hidden actions, separated pairs).
5. Length: the draft, with the fixed text put back, has at most 1.05 times the words of the input section. If it is longer, have the section written again once with a prompt built by the same command. Never meet the limit by compressing sentences by hand; if the second draft is still too long, report it.

Do not add a step that asks whether the text sounds natural or human, and do not smooth the draft toward what reads as fluent to you.

### Step 5. Change report

Deliver with the text:

- every span deleted in step 1, with its class;
- every claim that the draft changed or lost, and anything it added (should be none after step 4);
- the repeats of own results deleted under P1, each with the earlier statement that still carries it, listed separately so that the author can restore any of them;
- candidates you kept because you could not tell whether they were core. The author decides;
- the limits stated under "What testing showed".

The author decides whether a deleted claim goes back in. Restoring a claim is the author's call, not a failure of the procedure.

## Writing rules for step 3

The rules the writer follows are in [writing rules](writing-rules.md). They live in their own file so that the writer always receives them word for word: step 3 sends the whole file through `scripts/build_writer_prompt.py`, and step 4 checks the draft against the same file. Rule numbers in this file (rule 4, rule 17, and so on) refer to that file.

## Where rebuild mode differs from the rest of SKILL.md

Inside rebuild mode the rules in this file take precedence. Outside it they do not apply.

| SKILL.md | Rebuild mode |
|---|---|
| Pattern 34: every paragraph must vary sentence length | Not applied. Sentence-length variation did not affect the detector tested, and paragraphs are not adjusted for rhythm. |
| Voice calibration: sentences mostly 20 to 40 words, semicolons used to join clauses | Sentences of about 22 to 28 words on average, built from predicates of one subject, fronted clauses, and attached phrases (rule 7); semicolons and colons are capped (rule 9). |
| Voice calibration: "In addition" once per paragraph, "Taken together" | "In addition" and "Additionally" capped at 1 to 2 per section (never a default crutch across paragraphs; rule 17); no closing summary (rule 16). |
| Pattern 35: one ", and" clause join per paragraph for parallel facts | No ", and" between clauses with different subjects; predicates of one subject may be joined by "and" (rule 8). |
| Patterns 27, 30, 31: keep and restore connectives | Balanced by section and relation (rule 17): lean in Abstracts; ~15 to 20% natural transitions in Methods/Results/body sections, keeping LLM-overused markers ("Moreover", "Furthermore", "In contrast") sparse. Paragraph links by "also" and by echoed key terms still apply. |
| Deleting content is not editing | Step 1 deletes the listed classes and reports each deletion. |

Everything else in SKILL.md still applies: no invented facts, `[DATA NEEDED: ...]` placeholders, defined terms kept identical (Pattern 11), no em dashes, subject and verb compatibility, reader clarity, and the fidelity check.

## Optional rules for frame sentences (helped on development texts only)

The sentences below perform a standard move of a paper in a form that would fit any study. Making them specific moved the detector's verdict on the texts used during development, but gave no gain on texts that were held out. Apply them when the author asks, report them in the change report, and do not present them as validated.

- Opening of a Discussion: state the main findings once, one clause per finding. Do not describe the model or the paths again in a second sentence.
- Gap in an Introduction: write the gap as one sentence that names the variables of the aim, instead of a chain of general statements ("most evidence comes from ...", "few studies have ...", "data are scarce ...").
- First sentence of an Introduction: start from what the reader already knows and let new technical terms and abbreviations arrive at the end of the sentence. Definition sentences ("X is characterized by ...") are fine.
- Limitations: a limitation is stronger when it says why it matters for this study's findings and in which direction it would bias them. Add this only from facts in the text or from the author. If the facts are not available, keep the limitation as written and insert `[DATA NEEDED: direction of bias]` for the author; never invent a consequence. A long list of one-sentence limitations was the most resistant part of the held-out texts, and rewriting its form alone did not change the verdict.
