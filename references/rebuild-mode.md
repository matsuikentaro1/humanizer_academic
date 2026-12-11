# Rebuild mode: sections that an LLM drafted from scratch

Rebuild mode is a separate procedure from the pattern-by-pattern editing in SKILL.md. Instead of editing sentences in place, it removes redundant content, reduces the section to a list of claims, and has the section written again from that list. SKILL.md ("Choosing the method") decides when it is used; the conditions are repeated below.

## When to use it

Use rebuild mode, without waiting to be asked, when the text is a section of a paper that an LLM drafted, for example from bullet points, a fact sheet, analysis output, or a prompt: an Abstract, Introduction, Methods, Results, or Discussion (including its limitations paragraph). The same procedure and rules apply to every section; rules that concern something a section lacks (citations of earlier work, limitations, own results) simply have nothing to act on. If you cannot tell who drafted it, ask that one question. Before you start, tell the author that redundant content will be deleted and the wording will change throughout; every deletion is reported in step 5 and can be restored.

Do not use it for:

- Text the author wrote, or text whose content the author has already approved sentence by sentence. Edit such text in place with the patterns in SKILL.md.
- A section in which a detector marks few or no sentences as AI-written. Judge by the sentence highlights, not by the document verdict: a "mixed" verdict can still mark most sentences. In testing, rebuilding a section with few marked sentences moved it toward the AI side.
- Responses to reviewers and cover letters. Rebuilding responses to reviewers did not reduce the marked sentences, and cover letters have not been tested. Edit them in place with the patterns in SKILL.md.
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
- Responses to reviewers (2026-12-11). Twelve response letters the author wrote before 2022 had no sentence marked as AI; in two LLM-drafted letters 56 to 66% of sentences were marked, and neither editing in place nor rebuilding reduced that share. The marks depend on the whole letter: the same courtesy sentence was marked in an LLM-drafted letter and not in a human one.
- Rule 17 was changed again on 2026-12-11: writers told to open about one sentence in three with a connective turned 4 sentence-initial connectives in nine inputs into 62, and the author rejected the added ones. The connectives did not affect the detector (16% of connective-initial sentences marked, 18% of the others). Check 1a was changed on the same day to read the prose share: in sections dense with statistics and fixed labels the share of all four-word sequences stayed above 0.35 after regeneration although the text went to no marked sentence, while the re-expressed ledger produced non-standard terms ("working rule", "slope") that step 4 had to repair.

Report these limits to the author when you deliver the output. Do not promise a detector result.

## Procedure

Run the steps in order. Keep the outputs of steps 1, 2, and 5; they form the change report.

### Step 0. Fix what must not change

Before deleting anything, list:

- every number written in digits, with its unit and decimals, including the numbers inside statistics (`chi-square(45) = 179.226`). Number words ("two waves"), labels such as T1 and T2, and digits that belong to a name (COVID-19) are terms, not numbers;
- every citation token (for example `[3]`, `[4,5]`, `(Kim et al., 2013)`);
- every abbreviation, whether or not the section expands it, and every proper name of an instrument, scale, statistical model, or diagnostic category, and any label the input puts in quotation marks. Ordinary clinical and descriptive words (insomnia, burnout, commuting time, sleep opportunity) are not terms: the writer may phrase them freely, and listing them makes the output repeat the input;
- notation as written: symbols and their spelled-out forms ("beta" stays "beta"), abbreviated months, signs, and brackets;
- the study's own labels for groups, exposures, outcomes, and analyses ("three or more nights per week", "clinically important worsening", "Part 2"), each with the gloss the input gives it at first mention;
- fixed text: the sub-labels of a structured abstract, an abbreviation list, and any statement a journal or institution prescribes (AI-use declaration, ethics or consent statement, data availability, funding). Fixed text is copied unchanged and is not rebuilt.

Write these items, one per line, to a file for the checker's --keep option (check 1a). These are checked mechanically at the end. All of them must survive, except those inside sentences that step 1 deletes and reports.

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
| Admonition | A clause that only instructs the reader about a result ("and should be interpreted with caution"). The result stays. |
| Uncited speculation | A may/might/could sentence or clause that proposes a mechanism, consequence, or explanation and carries no citation of its own. A cited premise before it does not make the speculation cited: in "Nurses more often work nights [11], and this may therefore have affected them", the first clause is protected and the second is speculation. Keep the single most direct explanation of each own result (P4); delete the other explanations and every further step of a speculative chain. |
| Summary one-liner | A sentence that sums up, restates, or generalizes what the paragraph already said, including a closing sentence that wraps up and a sentence that announces what follows. |
| Narrated arithmetic | A sentence that re-expresses numbers already given, or tells the reader what a number already shown means. |

When the span to delete is a clause or a tail and the rest of the sentence would not be grammatical, delete the whole sentence if it carries no citation, no number, and no own result. Otherwise keep it and list it as a candidate.

"It is uncited" or "the text would still be understandable" is not by itself a reason to delete. Delete only for the classes above, and do not aim for a deletion rate. In testing, LLM drafts written with free elaboration lost about 20 to 30 percent of their words in this step, and terse drafts written from a fact sheet lost almost nothing. Both are normal. For a freely elaborated draft, always read twice: after the first pass, go once more through every sentence that has no citation and no number, and check it against Unanchored elaboration, Uncited speculation, and Summary one-liner. This is a second look for missed spans, not a quota. A terse draft needs one reading.

Deletion must be uneven. Whatever carries the paper (the main finding with its comparison and its explanation; in an Introduction, the earlier findings on the variables of the aim, the closest earlier study, the gap, and the aim) keeps all of its detail. Do not thin every paragraph by the same amount. If you are unsure whether a claim is core, keep it and list it as a candidate for the author.

Record every deletion with its class and, where the class requires one, the kept sentence that still states the content.

### Step 2. Claim ledger

Convert what remains into a list of claims. The writer in step 3 works from this list and not from the sentences, so the list must carry every claim, relation, condition, comparison, hedge, citation, and number, and must not carry the original wording or sentence structure.

- One line per claim (a single proposition). Split compound sentences.
- Fields are short keyword phrases in your own words, not sentences and not phrases lifted from the input. Only the step 0 items are copied exactly: numbers, citation tokens, abbreviations, proper names, quoted labels, and notation. Everything else is re-expressed ("had greater difficulty in organizing tasks and adapting to frequent changes in protocols" becomes "task organization harder; protocol changes frequent"). This matters: in testing, a ledger that kept the input's phrases produced text that shared far more wording with the input and was judged AI, while a keyword ledger of the same section produced text judged human.
- For each claim record: paragraph number; type (study design or sample, procedure, measure, analysis, own result, prior finding, interpretation, mechanism step, limitation, implication, aim, definition); subject; predicate; object or condition; comparison; population and time; hedge; relations to other claims (explains, consequence of, supports, detail of, addition to, contrasts with, concession to, consistent with, mediates, caveat of); citation tokens; numbers.
- Evidence status of each cited claim (SKILL.md Pattern 37: E established, B body of studies, S one or a few reports, C conflicting, M mechanism), taken from what the input, the author's notes, or a CEC sheet show. Explicit wording in the input counts ("a recent study", "several cohort studies", "remains controversial"); the number of citations alone does not. If nothing shows it, write "not recorded"; do not guess. Rule 18 uses this field.
- Hedge: every word that sets the strength of the claim, exactly as written, including quantifiers (largely, usually, only) and the tense of a modal ("may have"). If the input puts two such words on one claim ("suggest ... may"), record both.
- Emphasis: when a kept sentence opens with "Of note," or "Notably,", write "emphasis: Of note" (or "Notably") on its claim.
- Connective: when a kept sentence opens with a connective that links it to the sentence before (However, In contrast, Therefore, Thus, Similarly, For example, In addition, Moreover, Furthermore, Finally, Next), write "connective: However" (or the word used) on its first claim. Record only connectives the input actually has; a relation you infer goes in the relations field, not here. Emphasis and connective markers are the only wording besides the step 0 items that the ledger carries over.
- A negative or non-significant result is a claim; write "no significant association" (or the input's wording of it) in the predicate.
- Granularity: items of a list become separate claims when each has its own number, citation, or hedge; otherwise the list is one claim. Note the order of items when the input reports them as a fixed set (fit indices, for example).
- When one citation or one hedge covers several claims, mark it as shared on each of them.
- A claim made of statistics will look like the input because its numbers and notation are copied. That is expected; the words around them are still yours.
- Do not add a list of "terms to use exactly" beyond the step 0 items, and do not split a sentence into more claims than it has propositions.
- Do not resolve what the input leaves open (an unnamed comparison group, an unstated time point, a "this" with two possible referents). Record it as "not specified" and list it for the author in the change report.
- Relations come from the text that remains after step 1. Do not carry over a relation that only a deleted sentence stated.
- Keep the original order of paragraphs and claims.

### Step 3. Writing from the ledger

The writer must not see the original sentences, and which model writes matters (see "What testing showed"). Choose the writer in this order and tell the author which one you used:

1. A model of a different family, when the author has one available from the command line. This is the tested arrangement: the reported figures were obtained with a Gemini model as the writer. Ask the author before sending anything to another service. Send only the section name, the ledger, and the writing rules below; never the input text. Take the returned text as the draft.
2. A subagent of your own model family, given only the section name, the ledger, and the writing rules. In testing this passed on some sections and failed on others where the Gemini writer passed. Say so in the change report.
3. If you can start neither, write from the ledger yourself without looking back at the input, and tell the author that this variant was not tested.

Content is fixed: every claim with its exact hedge, comparison, condition, and relations; no new claim, interpretation, evaluation, summary, or preview; paragraphs and claims in ledger order; numbers and defined terms exactly as in the ledger.

Give the writer the number of words of the input section (N in the Length rule). The author's standard is that a rebuilt section is never longer than 105% of the input.

### Step 4. Checks on the draft

1. Numbers, citations, and defined terms: every item from step 0 that was not deleted in step 1 is in the draft, and nothing new was added. Run the bundled checker with the input as the original (see SKILL.md, Mandatory final checks) and read the added-numbers list.
1a. Shared wording: run the checker with --original and with --keep set to the step 0 list, and read the "prose only" share (the share of the draft's four-word sequences that also occur in the input, leaving out citations and every sequence that touches a number, an abbreviation, or a step 0 item, which are shared by necessity). In testing, rebuilt sections that were judged human mostly shared about 0.15 to 0.30 of their prose. If the prose share is above 0.35, the ledger or the writer carried the input's wording: re-express those ledger fields in plainer keywords (step 2) and have the section written again, once. Re-express only the words around the step 0 items, never a step 0 item, a standard statistical or methodological term, or a study label (a re-expressed ledger produced "working rule" for "operational criterion" and "slope" for "coefficient"). Do not lower the number by swapping synonyms in the draft. If you cannot run the checker, compare the draft with the input sentence by sentence and look for clauses that survived whole.
2. Coverage: go through the ledger claim by claim. Each claim is in the draft with the same subject, predicate, condition, comparison, hedge strength, relations, and citations. List anything in the draft that is not in the ledger and remove it.
3. Writing rules: read the draft against the rules below. Fix a sentence that breaks a rule; repair at most twice, then report what remains instead of rewriting further.
4. Reader clarity: apply the audit in [reader clarity](reader-clarity.md) and final check 12 in SKILL.md (subject–verb distance, topic and stress, hidden actions, separated pairs).
5. Length: the draft has at most 1.05 times the words of the input section. If it is longer, have the section written again once with the Length rule restated. Never meet the limit by compressing sentences by hand; if the second draft is still too long, report it.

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

### Length

The input section has N words (step 3 gives the writer this number). Aim at about that length and never write more than 1.05 N words; count before you return the text. A rebuilt text grows when every claim gets its own sentence, because each new sentence needs a new subject ("These schools ...", "This finding ..."). Keep the length by building sentences as rule 7 describes. Never shorten in these ways: dropping articles or verbs, putting a claim or a condition in parentheses, noun stacks, leaving out a reporting form that rule 18 asks for, or dropping a claim, a number, a citation, or a hedge. Every sentence is a complete, ordinary English sentence.

### Sentences

1. Old before new. Start each sentence with something the reader already knows and put the new number, group, or finding at the end. The new information of one sentence opens the next.
2. Short subject, with the verb right after it. In the main clause the verb comes within about twelve words of the start of the subject. A fronted clause or phrase before the subject (rule 7b) is not counted, but keep it under about fifteen words.
3. Keep related items together: each number right after its group ("18.1% among patients with A and 32.4% among patients with B"). Never "respectively".
4. The actor is the subject and the action is a verb. Use the passive when the actor is unknown or obvious. Measures and populations keep their noun form, spelled out with prepositions ("the prevalence of X in patients with Y"), not compressed into noun stacks.
5. Subject, verb, and complement stay next to each other. "In this study", "in the present study", and "in our sample" go at the start of the sentence, right after an opening connective, right after the subject noun, or at the very end. Never between a verb and its complement ("was associated in the present study with"). At most two sentences in the text start with such a phrase and at most two end with it; never two consecutive sentences.
6. Standard statistical and methodological terms ("the multivariable model", "after adjustment for ..."). Do not build a term from the ledger's wording.

### Joining

7. Sentence length. Experienced authors in this field write about 23 to 32 words per sentence on average, and only 2 to 4% of their sentences have ten words or fewer; a rebuild that gave each claim its own sentence averaged 17 words with 21% of ten words or fewer. Aim at an average of about 22 to 28 words, and write a sentence of ten words or fewer only when the claim itself is that short. A sentence carries one or two claims; three only as predicates of one subject (7a). Build the longer sentences the way human authors do:
   a. Consecutive claims about the same subject become one sentence with that subject once and two or three predicates joined by "and" ("Night-shift nurses sleep less on workdays, report more daytime sleepiness, and use hypnotics more often than day-shift nurses [6, 7]."). Do not open a new sentence with "This/These + noun" or with the same subject only to say more about that subject.
   b. A condition, concession, reason, time, or background claim goes in a fronted subordinate clause or phrase before the main clause: "Although ..., ...", "While ..., ...", "Because ..., ...", "Given that ..., ...", "In 2016, ...", "According to ..., ...", "Among ..., ...". Use the relation words only for relations the ledger has (rule 8).
   c. A claim that only adds the degree, the place, the group, or an example of the claim before it is a phrase attached to that claim ("..., most clearly among older workers"), not a new sentence.
   d. Two closely related statements with different subjects may share a sentence across a semicolon (rule 9).
   Do not make sentences long by chaining main clauses with ", and", ", so", or ", but" (rule 8), and do not stack nouns.
8. Never join two clauses that have different subjects with "and" (", and" followed by a new subject). Predicates that share one subject may be joined by "and" (rule 7a). Otherwise, with no special relation, write two sentences or use rule 7b-d. Use "but" for a real contrast, "although" or "while" for a concession (at most once per paragraph), and ", which" when the second claim only adds detail about a noun of the first. Use "because" or "therefore" only when the ledger states that relation. A list of nouns ("A, B, and C"), two objects of one verb, and one measure reported for two groups or time points ("was 6.27 h at T1 and 6.25 h at T2") are not joined claims.
9. A semicolon or a colon may join two closely related statements, at most one such mark in every two paragraphs (one in the whole text if it has one or two paragraphs). Never a dash.
10. End the sentence on the claim. No tails such as ", suggesting ...", ", indicating ...", ", reflecting ...", ", which may ...", ", thereby ...". Put a reason first or in its own sentence.

### Reference and repetition

11. Repeat a key term when it links two sentences. Do not repeat a full noun phrase in three sentences in a row: join the sentences (rule 7a) or, from the second mention, use "this" or "these" with a noun. Leave some repetition in; do not vary words for variety.
12. Pronouns are the exception. No "it", "they", or bare "This"/"These" as the subject of a sentence; at most two of "it / they / them" in the text, each with its referent in the same sentence. No "the former", "the latter", or shortened group labels.
13. No two paragraphs start with the same words, and no two consecutive sentences start with the same two words.

### Paragraphs and connectives

14. One idea per paragraph; the first sentence shows what the paragraph is about. Paragraphs keep the length their content gives them; do not even them out and do not pad.
15. In a Discussion, a later paragraph that opens with another finding of this study marks it with "also" inside the sentence ("The present study also showed that ..."). At a paragraph opening, use "also" only with a verb that reports a finding, and only when the finding is of the same kind as the one before; in a Results section, where each paragraph reports a different outcome or analysis, a paragraph opens without "also". Elsewhere "also" may mark an addition that the ledger records.
16. No closing summary sentence: a paragraph ends on its last claim.
16a. A limitations paragraph numbers its limitations in ledger order ("First, ... Second, ... Lastly, ...") and may open with one signpost sentence ("This study has several limitations."). These markers and this sentence are the only wording you may add without a ledger claim. Each numbered limitation keeps together what the ledger relates to it (the limitation and its consequence), as rule 8 allows.
17. Open a sentence with a connective only where the ledger marks that claim "connective: ..." (the input had one there), and use that connective or one of the same relation. Do not add a sentence-initial connective for a relation that the ledger records only in its relations field, and do not aim at any rate of connectives: in testing, writers told to match the human rate turned 4 connectives in nine inputs into 62, and the author rejected the added ones ("Moreover" where nothing needed emphasis, "In contrast" in a Results section). Link sentences by old-before-new order (rule 1), echoed key terms (rule 11), "also" (rule 15), and fronted clauses (rule 7b), not through summary-noun subjects ("This finding", "These results"). The same connective does not open two consecutive sentences, and "In addition", "Moreover", and "Furthermore" together open at most one sentence per paragraph (the numbering of rule 16a is not counted). In an Introduction, "However" opens at most one sentence: the turn that the section is built on, usually the gap. Mark every other opposition another way: a fronted "Although ..." clause, "whereas" or "but" inside the sentence, a mid-sentence "however", or "In contrast" when two named things are compared. Experienced authors used sentence-initial "However" at most once in 10 of 11 Introductions (none in three); rebuilt Introductions used it about twice as often. Open a sentence with "Of note," or "Notably," only where the ledger records that emphasis, at most once per section.

### Own findings and earlier work

18. Report a cited finding of earlier studies (an association, a risk relation, an effect, an outcome) as earlier work, not as a bare present-tense fact: "has been reported to be associated with", "has been shown to", "is known to", "Previous studies showed that ...", "One study reported that ...". Do not use the same form in two consecutive sentences. Definitions, classifications, and textbook mechanisms need no reporting form. The reporting form is not a hedge and does not change the claim's strength. Choose the form from the evidence status the ledger records (SKILL.md Pattern 37): established knowledge in the plain present tense; a body of studies in the present perfect with a quantity word that matches the citations ("Several studies have reported that ..."); one study in the past tense with a subject that shows it is one study ("One study of ... found that ..."); conflicting reports set against each other; mechanisms with "may". The association the manuscript tests is always reported, never stated as fact. When the ledger records the status as "not recorded", do not infer it from the number of citations: report a cited finding in a form that does not say how many studies there are ("has been reported to", "has been shown to", "Previous research has shown that ..."), never "One study ..." or "Several studies ...", and leave definitions and statistics plain.
19. The earlier study comes first and the agreement or disagreement with this study's finding comes after it: in a short second sentence ("Previous studies showed that ... [4,5]. These studies are only partly consistent with our findings."), at the end of the same sentence ("..., which is consistent with our finding on X."), or with this study's finding as the subject ("This finding is consistent with a report showing that ... [1]."). One agreement sentence may cover two earlier findings that stand next to each other. Never open a sentence with the agreement ("Consistent with our finding, previous studies ...").
20. If the ledger says what this study adds to the earlier work, or why the two differ, keep that statement right after the agreement.
21. Adjacent sentences: the same citation does not end two consecutive sentences. When consecutive claims carry the same citation, write them as one sentence if rule 8 allows the join, or cite the first and open the next with a noun that points back to it. Non-adjacent sentences: when a claim's relations field names an EARLIER claim that carries a citation (for example "consistent with C8", "contrasts with C12", "extends C3", "explains C20") and that earlier claim is not in the previous sentence, put that earlier claim's citation token in this sentence too, next to the words that refer to the earlier work. This is required even though the ledger lists the token only on the earlier claim; it is not a new citation. Never point back to cited work from a distance with "this study", "that report", "these findings", or "earlier work" without its token. Experienced authors cite a source again later in the same paragraph about 2 times per 100 sentences in a Discussion and 15 in an Introduction; LLM drafts do it about once.

### Claim strength and words

22. Exactly the ledger's hedge for each claim, no more and no less, written in ordinary English ("may explain part of the lower QOL", not "partly lower").
23. A causal claim stays causal and an association stays an association. When you avoid a word in rule 25, choose a plain verb of the same strength.
24. Do not add instructions to the reader (should, need to, warrant, it is important) or frequency and emphasis words (often, sometimes, several, particularly, notably) that the ledger does not contain. If the ledger has a number for a frequency, give the number.
25. Avoid (except "several", "some", and "a few" as the number of cited studies when the citations match it, as rule 18 requires): lead to, contribute to, carry, established, often, several, overall, particularly, commonly, frequently, tend to, considerably, notably, play a role, underscore, highlight, amplify, impact as a verb, linked to, linked with, limit as a verb (the noun "limitation" and the adjective "limited" are fine), "Both X and Y", "not only ... but also". Do not replace an avoided word with a longer phrase that means the same ("have a tendency", "at a higher frequency"). When the ledger itself carries an avoided word as part of a claim, keep the claim's strength and change only the word: a vague frequency ("tend to", "often") becomes "usually" or is left out, a comparison stays a comparison ("more often than"), a degree word becomes a plain one ("considerably higher" becomes "much higher"), and "established" becomes "known". Report these substitutions in the change report.
26. Simple English. Use the verb, not a noun built from it. General words at about the level a competent non-native researcher uses every day (show, use, find, because, about, more, less). No constructed abstractions as subjects ("a reverse pathway in which ...", "the pattern of symptoms we observed"); say what happened to what. Technical terms and the ledger's defined terms stay exactly as they are, even when a term is a noun stack, and so does notation: do not turn "beta" into a symbol, expand an abbreviated month, or change signs and brackets.

### Do not polish

Do not smooth the text toward what sounds fluent or elegant, and do not look for a more refined word or a more balanced phrase. The aim is the plain prose of a careful clinical researcher: clear, a little uneven, with some repetition left in.

## Where rebuild mode differs from the rest of SKILL.md

Inside rebuild mode the rules in this file take precedence. Outside it they do not apply.

| SKILL.md | Rebuild mode |
|---|---|
| Pattern 34: every paragraph must vary sentence length | Not applied. Sentence-length variation did not affect the detector tested, and paragraphs are not adjusted for rhythm. |
| Voice calibration: sentences mostly 20 to 40 words, semicolons used to join clauses | Sentences of about 22 to 28 words on average, built from predicates of one subject, fronted clauses, and attached phrases (rule 7); semicolons and colons are capped (rule 9). |
| Voice calibration: "In addition" once per paragraph, "Taken together" | "In addition" and its kin once per paragraph, as in Voice calibration (rule 17, changed 2026-12-09); no closing summary (rule 16). |
| Pattern 35: one ", and" clause join per paragraph for parallel facts | No ", and" between clauses with different subjects; predicates of one subject may be joined by "and" (rule 8). |
| Patterns 27, 30, 31: keep and restore connectives | Sentence-initial connectives only where the input had one (ledger marker "connective", rule 17); none added. Paragraph links by "also" and by echoed key terms still apply. |
| Deleting content is not editing | Step 1 deletes the listed classes and reports each deletion. |

Everything else in SKILL.md still applies: no invented facts, `[DATA NEEDED: ...]` placeholders, defined terms kept identical (Pattern 11), no em dashes, subject and verb compatibility, reader clarity, and the fidelity check.

## Optional rules for frame sentences (helped on development texts only)

The sentences below perform a standard move of a paper in a form that would fit any study. Making them specific moved the detector's verdict on the texts used during development, but gave no gain on texts that were held out. Apply them when the author asks, report them in the change report, and do not present them as validated.

- Opening of a Discussion: state the main findings once, one clause per finding. Do not describe the model or the paths again in a second sentence.
- Gap in an Introduction: write the gap as one sentence that names the variables of the aim, instead of a chain of general statements ("most evidence comes from ...", "few studies have ...", "data are scarce ...").
- First sentence of an Introduction: start from what the reader already knows and let new technical terms and abbreviations arrive at the end of the sentence. Definition sentences ("X is characterized by ...") are fine.
- Limitations: a limitation is stronger when it says why it matters for this study's findings and in which direction it would bias them. Add this only from facts in the text or from the author. If the facts are not available, keep the limitation as written and insert `[DATA NEEDED: direction of bias]` for the author; never invent a consequence. A long list of one-sentence limitations was the most resistant part of the held-out texts, and rewriting its form alone did not change the verdict.
