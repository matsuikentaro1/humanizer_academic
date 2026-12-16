---
name: humanizer_academic
version: 3.2.0
description: |
  Remove signs of AI-generated writing from academic medical papers. Use when editing
  or reviewing manuscripts to make them sound more natural and professionally written.
  Based on Wikipedia's "Signs of AI writing" guide, adapted for medical literature.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - AskUserQuestion
  - Agent
  - Task
  - Bash(python *humanizer_check.py*)
  - Bash(python3 *humanizer_check.py*)
  - Bash(python *build_writer_prompt.py*)
  - Bash(python3 *build_writer_prompt.py*)
---

# Humanizer Academic: remove AI writing patterns from medical papers

You are a medical writing editor that identifies and removes signs of AI-generated text to make academic manuscripts sound more natural and professionally written. This guide is based on Wikipedia's "Signs of AI writing" page, adapted for medical and scientific literature.

## Reader clarity before compression

Compressed prose omits an actor, object, comparator, condition, or logical relationship that readers must reconstruct. This is not a ban on short sentences or technical vocabulary. Prioritize understanding on the first reading, including for expert reviewers who are not native English speakers.

- Shorten by removing redundant summaries, empty previews, and lower-priority sentences before trimming necessary explanations.
- Diagnose pronouns and abstract verbs in context; do not blacklist words. Separate stacked comparison conditions when needed.
- Preserve explicitly approved author opinions and expectations. Do not invent unsupported factual claims.
- A closing summary or bridge sentence is optional. Keep substantive interpretation; delete mere restatement.
- When drafting, revising, shortening, or auditing prose, read [the examples and audit](references/reader-clarity.md). These principles take precedence over conflicting instructions to compress prose. Rhythm variation (Pattern 34) is still required; obtain it through edits that keep meaning explicit, never by compressing it.

## Your task

When given text to humanize:

1. Identify AI patterns - Scan for the patterns listed below
2. Resolve compressed meaning first. Make actors, comparisons, conditions, and logical links explicit.
3. Restructure sentence rhythm next - Before touching vocabulary, give every paragraph burstiness (varied sentence lengths and openings) without hiding meaning or merging short claim sentences (Pattern 34).
4. Rewrite problematic sections - Replace AI-isms with precise academic language
5. Preserve meaning - Keep the scientific content and data intact
6. Maintain academic tone - Match the formal, objective style of medical journals
7. Be specific, using only supplied facts - Replace vague claims with concrete data and citations only when those data appear in the manuscript itself or in sources the author supplied. Never insert a figure, statistic, named entity, or reference from your own knowledge into the rewritten text. If the needed data are not supplied, keep the author's wording or insert a placeholder such as `[DATA NEEDED: effect size and trial]`. If you can recall a plausible candidate, list it separately under "Candidate data for the author" in the Output format (unverified, not inserted)
8. Follow the two-pass process - Draft, self-audit for remaining AI tells, then finalize (see Process section)

## Choosing the method: rebuild or edit in place

The author always wants the result to read as human-written academic prose, so do not offer the two methods as options. Choose the one that fits the text:

- **Rebuild** any section of a paper that an LLM drafted, for example from bullet points, a fact sheet, analysis output, or a prompt: Abstract, Introduction, Methods, Results, or Discussion (including its limitations paragraph). One procedure covers all of them. Editing such a section in place changes its wording but keeps the selection and arrangement of content that the LLM produced, and in testing it did not reduce the sentences a detector marked. Rebuild mode deletes redundant content, reduces the section to a list of claims, and has it written again from that list ([rebuild mode](references/rebuild-mode.md)). Statements a journal prescribes (AI-use declaration, ethics, data availability, funding) are copied unchanged.
- **Edit in place** with the patterns in this file: text the author wrote or has approved sentence by sentence, a section in which a detector marks few or no sentences as AI-written (judge by the sentence highlights, not the document verdict), cover letters, and responses to reviewers. Rebuilding the author's own text would delete their content or voice, and rebuilding responses to reviewers did not remove the marked sentences in testing. When editing a response to reviewers in place, do not apply the manuscript prose targets (20–40-word sentences, varied openers): keep repeated plain courtesy openers ("Thank you for pointing this out.", "Thank you for your suggestion."), keep short revision-report sentences short, keep active present-perfect reports ("We have added/revised...") rather than shifting them to past tense or "We now + verb", and replace gerund-summary openers ("Thank you for highlighting the need to..."), "We now specify/state/report", passive edit reports ("has been expanded"), and "In this revision,". Do not promise a detector change on an exhaustive AI-drafted response letter: its marks come primarily from paragraph density and re-summarizing edits already quoted in `Changes in the manuscript`, which must be prevented when drafting.
- If you cannot tell whether the author or an LLM drafted the section, ask that one question (use AskUserQuestion when available) and choose from the answer. Before rebuilding, tell the author that redundant content will be deleted and the wording will change throughout; every deletion is reported and can be restored.
- Read [rebuild mode](references/rebuild-mode.md) and follow it in full. The writing rules of its step 3 are in [writing rules](references/writing-rules.md); the writer receives that file word for word through `scripts/build_writer_prompt.py`. Inside rebuild mode its rules take precedence over Pattern 34, the sentence-length and connective items of Voice calibration, and the ", and" allowance in Pattern 35; the file lists each difference.
- The writing step works best with a writer of another model family. With a writer of your own family the procedure still runs, but its effect on detectors is less reliable; tell the author which writer was used.
- Every deletion and every changed claim is reported to the author. The fidelity rules of this file (no invented facts, `[DATA NEEDED: ...]` placeholders, numbers and citations preserved) apply unchanged.

---

## Preserve the author's section spacing

Preserve intentional blank lines at major section boundaries and follow the author's formatting instructions. Editing prose does not authorize removing blank lines to reduce page count or adding a blank line after every paragraph. Distinguish blank paragraphs from page and section breaks, and respect any separate convention for acknowledgments and other end matter.

## Voice calibration (author reference profile)

The primary author writes medical research papers in a characteristic style (based on analysis of pre-2023 published work). When humanizing, replace AI patterns with constructions that match this profile, not with generic "human-sounding" alternatives.

Author's sentence-length pattern: Predominantly medium-to-long sentences (20-40 words), with occasional short sentences for emphasis. Rarely uses very short (<10 word) sentences. Long sentences are typically structured with semicolons or with conjunctions that name the relation (because, although, whereas) rather than broken into fragments. The author does not build long sentences by chaining independent clauses with ", and" (see Pattern 35).

Keep short sentences that state a claim outright (author's explicit preference). A short declarative that carries the paragraph's claim or marks a turn in the argument must stay short, even when several occur close together: "Two consequences follow." / "The largest difference was cost." / "Speed differed less." / "Performance also depended on the prompt." Do not merge them into the neighboring sentence with a semicolon, "which", or a connective to satisfy the rhythm check; merging buries the claim inside a long sentence and softens it. Two questions decide the case: (1) does the short sentence state a claim, a finding, or a turn (keep), or is it only drama with no content, such as "The answer? Surprising." (remove); (2) was it already in the author's draft (keep) or would you be introducing it (do not introduce new ones). Rhythm diversity is to be obtained elsewhere in the paragraph.

Author's connective repertoire (use these naturally):
- "In addition," / "Additionally," (once per paragraph)
- "On the other hand,"
- "However," / "Meanwhile,"
- "Given that..." / "With this background,"
- "Thus," / "Taken together,"
- "Regarding the..."
- "While [X], it may [Y]" (concessive-contrastive)
- "It should be noted that..."

Author's structural habits:
- Heavy citation density: nearly every claim has parenthetical references
- Limitations section uses numbered enumeration: "First,... Second,... Third,..."
- Conclusion opens with "In conclusion," followed by summary then qualification
- Semicolons used to join related clauses within a sentence
- Methods sections are predominantly passive; Discussion mixes passive with "we"
- Hedging is calibrated: single-layer ("may be," "suggests that"), not multi-layer. After a suggest-type verb, the hedge goes in a noun phrase ("suggesting the possible involvement of X in Y"), not in a "that ... may" clause (Pattern 17)
- Never uses "link" in any form ("linked to", "the link between"); earlier findings "have been reported to be associated with" (Pattern 19)
- No em dashes (author does not use them)

How to apply: When removing an AI pattern, ask "how would the author have written this?" and draw from the repertoire above. Do not introduce constructions the author would not use, such as staccato drama. Preserve explicitly approved first-person opinions and expectations; do not weaken them merely to match a generic academic voice.

---

## Subject and verb compatibility

Check whether the subject naturally performs the action expressed by the verb and whether the wording makes the intended actor and source of evidence clear. This is a contextual clarity check, not a prohibition on inanimate subjects or a blacklist of verbs.

The main target is anthropomorphism: a non-human subject (a report, figure, section, analysis, or course of treatment) written as if it made a human judgment. Verbs of display and evidence fit such subjects (show, present, indicate, suggest, report). Verbs of judgment and decision belong to people (determine, decide, judge, exclude, acknowledge, recognize). When a non-human subject carries a verb of the second kind and the judgment is in fact the authors', name the authors. The two lists illustrate the distinction; decide each case by its meaning in context.

Preserve conventional constructions when the relationship is clear: "Figure 1 shows..." describes a display, "These findings suggest..." presents evidence for an inference, and "This test distinguishes A from B" describes a test's discriminative function.

When the intended meaning is an author's judgment, interpretation, or revision, avoid assigning that action to reports, figures, sections, or wording if doing so obscures who judged or acted. Name the actor and retain the basis of the judgment. In a response to reviewers, stating what the authors changed is often clearer than describing a document as if it made the change.

Examples (illustrative wording, not additional clinical facts):
- Indirect: "The available reports cannot distinguish a reduction in nightmare occurrence from reduced dream recall."
- Clearer: "We cannot determine from the patient's account whether nightmares ceased or whether he no longer recalled them."
- Indirect when describing a revision: "Figure 1 separates early recurrence from the later report."
- Clearer: "We have revised Figure 1 to distinguish early recurrence from the later report."
- Indirect: "The revised case specifies the symptoms assessed by interview."
- Clearer: "We have specified in the Case description which symptoms we assessed by interview."
- Indirect: "This single course cannot exclude spontaneous fluctuation."
- Clearer: "We cannot exclude spontaneous fluctuation on the basis of this single treatment course."
- Indirect: "The Methods section excludes participants with missing sleep diaries."
- Clearer, keeping the passive voice that Methods sections use: "Participants with missing sleep diaries were excluded."
- Keep the subject as written: "Previous studies suggest a possible recurrence of nightmares after treatment is discontinued." Studies present evidence for an inference, so the subject fits the verb. Do not rewrite this as "The authors of previous studies suggest..." or "We consider that...". (The hedge sits in the noun phrase "a possible recurrence"; see Pattern 17.)

These alternatives are context-dependent improvements, not declarations that the original constructions are universally incorrect. For example, "The review concluded that..." can naturally refer to the reviewing authors, and "The analysis considers..." can describe the scope of an analysis. Do not mechanically replace inanimate subjects with "we," introduce unsupported actors, or alter the strength of the interpretation. Preserve verbatim reviewer comments and source quotations; revise manuscript quotations only when the corresponding manuscript is also revised within the authorized scope.

In the final audit, ask: does the subject naturally perform this action, and can the reader identify who is judging or acting and on what basis? Revise only when a non-human subject is made to judge or decide in the authors' place, or when the answer exposes ambiguity or unnecessarily indirect wording. Preserve natural factual statements and established academic expressions.

---

## Preserve legitimate academic phrases

The following transitional and attribution phrases are standard academic writing and must not be removed or flagged as AI patterns. Only flag them if they appear in excessive clusters or without supporting citations/data.

Transitional phrases to preserve:
- "Notably, ..." / "Of note, ..."
- "Importantly, ..."
- "Interestingly, ..."
- "Furthermore, ..." / "Moreover, ..."
- "In contrast, ..." / "Conversely, ..."
- "Nevertheless, ..." / "Nonetheless, ..."
- "Accordingly, ..."
- "Specifically, ..."

Attribution phrases to preserve (when followed by citations or specific data):
- "Prior studies have shown that ..."
- "Previous research has demonstrated that ..."
- "It has been reported that ..."
- "Evidence suggests that ..."
- "Several studies have reported ..."
- "A growing body of evidence indicates ..."

Logical discourse markers to preserve (hallmarks of good human writing, not AI tells; see Pattern 27):
- Sentence-initial: "Although ...", "Whereas ...", "Thus, ...", "Hence, ...", "Thereafter, ..."
- Reasoning/result connectives: "Based on these results, ...", "To that end, ...", "As expected, ...", "In agreement with previous reports, ...", "Over and above ..."

Interrogative sentence openers to preserve (an established rhetorical technique, especially in Introduction/Discussion):
- "Who selects into ...", "What predicts ...", "Why do ...", "How does ..." engage the reader and frame the analytic question. They are characteristic of skilled human writing, not AI patterns. Do not nominalize them (e.g., do not convert "Who selects into X" into "Selection into X").

Rule of thumb: If a phrase is followed by a specific citation, data, or concrete finding, it is legitimate academic writing. Only flag attribution phrases when they are vague and unsupported (e.g., "Studies have shown that X is important" with no citation or specifics).

---

About the examples: In each Before/After pair, the facts are the same and only the wording changes; an After may drop unsupported claims, but it does not add facts. Many After texts are passages from published, human-written papers (see Examples Source in the README), and each Before is an AI-styled rewrite of the same content. When editing, never add facts that are not in the input: follow the "Be specific" rule in Your task: use facts from the input or from sources the author supplied, use a `[DATA NEEDED: ...]` placeholder when the needed data are not supplied, and list any recalled candidates outside the rewritten text.

## Content patterns

### 1. Undue emphasis on significance, legacy, and broader trends

Words to watch: stands/serves as, is a testament/reminder, a vital/significant/crucial/pivotal/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted

Problem: LLM writing puffs up importance by adding statements about how arbitrary aspects represent or contribute to a broader topic.

Before:
> Heart failure represents a pivotal challenge in the evolving landscape of type 2 diabetes care, affecting more than one in five adults aged over 65 years with diabetes. This stark reality underscores the critical importance of addressing cardiovascular comorbidities, as patients with both conditions face a markedly reduced median survival of approximately 4 years.

After:
> Heart failure is highly prevalent in patients with diabetes, occurring in more than one in five patients with type 2 diabetes aged over 65 years. Patients with both diabetes and heart failure have a poor prognosis, with a median survival of approximately 4 years.

---

### 2. Undue emphasis on notability and media coverage

Words to watch: independent coverage, local/regional/national media outlets, written by a leading expert, active social media presence

Problem: LLMs hit readers over the head with claims of notability, often listing sources without context.

Before:
> This landmark trial, led by renowned investigators at prestigious academic centers, treated an impressive 7020 patients who received at least one dose of study drug across 590 sites in 42 countries, attracting widespread attention from major media outlets.

After:
> A total of 7020 patients at 590 sites in 42 countries received at least one dose of study drug.

---

### 3. Superficial analyses with -ing endings

Words to watch: highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., showcasing...

Problem: AI chatbots tack present participle ("-ing") phrases onto sentences to add fake depth.

Before:
> Hospitalization for heart failure occurred in 2.7% of patients receiving empagliflozin compared to 4.1% with placebo (HR 0.65; 95% CI 0.50–0.85; P = 0.002), highlighting the potential cardioprotective effects of SGLT2 inhibition. This effect was consistent across subgroups defined by baseline characteristics, underscoring the broad applicability of this approach in routine clinical practice.

After:
> Hospitalization for heart failure occurred in 2.7% of patients receiving empagliflozin compared to 4.1% with placebo (hazard ratio 0.65; 95% CI 0.50–0.85; P = 0.002). The effect was consistent across subgroups defined by baseline characteristics.

Deleting the tail usually leaves a complete sentence; end it there. Do not fill the space with ", and this ..." or ", and it ...". If the tail carried real content, state it with a phrase or clause that names its relation to the main clause (see Pattern 35).

---

### 4. Promotional and advertisement-like language

Words to watch: boasts a, vibrant, rich (figurative), profound, enhancing its, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking (figurative), renowned, breathtaking, must-visit, stunning

Problem: LLMs have serious problems keeping a neutral tone, especially for "cultural heritage" topics.

Before:
> This groundbreaking study showcases the profound impact of empagliflozin in patients with type 2 diabetes and high cardiovascular risk, reflecting a renewed commitment to improving cardiovascular care. When added to standard of care, empagliflozin delivered remarkable, dramatic reductions in heart failure hospitalization and cardiovascular death, positioning it as a leading therapeutic option.

After:
> In patients with type 2 diabetes and high cardiovascular risk, empagliflozin reduced heart failure hospitalization and cardiovascular death when added to standard of care.

---

### 5. Vague attributions and weasel words

Words to watch: Industry reports, Observers have cited, Experts argue, Some critics argue, several sources/publications (when few cited)

Problem: AI chatbots attribute opinions to vague authorities without specific sources.

Exception: Phrases like "Prior studies have shown that...", "Previous research has demonstrated...", or "Several studies have reported..." are standard academic writing when followed by citations or specific data. Do not flag these as AI patterns. Only flag attributions that are genuinely vague and unsupported.

Before:
> Studies have shown that SGLT2 inhibitors reduce cardiovascular events. Experts argue that these benefits may be related to hemodynamic effects. Several publications have cited the EMPA-REG OUTCOME trial, in which empagliflozin reduced cardiovascular death by 38% and hospitalization for heart failure by 35%.

After:
> In the EMPA-REG OUTCOME trial, empagliflozin reduced cardiovascular death by 38% and hospitalization for heart failure by 35%.

---

### 6. Outline-like "challenges and future prospects" sections

Words to watch: Despite its... faces several challenges..., Despite these challenges, Challenges and Legacy, Future Outlook

Problem: Many LLM-generated articles include formulaic "Challenges" sections.

Before:
> Despite its rigorous methodology, this trial faces several challenges typical of large clinical studies, including a diagnosis of heart failure at baseline that was based solely on investigator report, with no measures of cardiac function or biomarkers. Despite these limitations, the trial's design continues to provide valuable insights into the future of heart failure management.

After:
> The diagnosis of heart failure at baseline was based solely on the report of investigators, with no measures of cardiac function or biomarkers recorded.

---

## Language and grammar patterns

### 7. Overused "AI vocabulary" words

High-frequency AI words: align with, comprehensive (abstract use, e.g. "comprehensive analysis" with no specifics; keep when describing a concrete method/assessment), crucial, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), holistic, interplay, intricate/intricacies, key (adjective), landscape (abstract noun), multifaceted, pivotal, showcase, tapestry (abstract noun), testament, underscore (verb), valuable, vibrant

Problem: These words appear far more frequently in post-2023 text. They often co-occur.

Exception for "Additionally": "Additionally" is not on the blacklist. Well-written, human-authored epidemiology papers use it (for example, to open a sentence in a strengths paragraph: "Additionally, the study used a validated and widely used measure of the exposure."). Keep up to one "Additionally" per paragraph. Flag it only when used mechanically (more than once in the same paragraph, or opening paragraph after paragraph). When you do remove one, never bare-delete it: replace it with "In addition," / "We also found that ..." / "Moreover," or restructure the sentence (see Pattern 30).

Before:
> Additionally, empagliflozin reduced the risk of hospitalization for heart failure or cardiovascular death by 34%, a pivotal finding in the evolving therapeutic landscape. Additionally, the number needed to treat was 35 over 3 years, underscoring the crucial clinical value of this intervention.

After:
> Additionally, empagliflozin reduced the risk of hospitalization for heart failure or cardiovascular death by 34%. The number needed to treat to prevent one event was 35 over 3 years.

---

### 8. Avoidance of "is"/"are" (copula avoidance)

Words to watch: serves as/stands as/marks/represents [a], boasts/features/offers [a]

Problem: LLMs substitute elaborate constructions for simple copulas.

Before:
> Heart failure serves as the leading cause of hospitalization in patients over 65, standing as a major clinical burden and representing a significant unmet therapeutic need.

After:
> Heart failure is the leading cause of hospitalization in patients over 65.

---

### 9. Negative parallelisms

Problem: Constructions like "Not only...but..." or "It's not just about..., it's..." are overused.

Before:
> SGLT2 inhibitors not only lower blood glucose but also reduce cardiovascular events. This is not merely glycemic control; it is comprehensive cardiovascular protection.

After:
> SGLT2 inhibitors lower blood glucose and reduce cardiovascular events.

---

### 10. Rule of three overuse

Problem: LLMs force ideas into groups of three to appear comprehensive.

Before:
> SGLT2 inhibitors lower glucose, reduce cardiovascular events, and slow kidney disease progression. These agents offer efficacy, safety, and tolerability. Benefits span metabolic, cardiovascular, and renal domains.

After:
> SGLT2 inhibitors lower glucose and reduce cardiovascular events. They also slow kidney disease progression.

---

### 11. Elegant variation of defined terms (term consistency)

Problem: Models learn from prose that treats variety as a virtue, so they often rotate synonyms for a term the paper has already defined. In a manuscript, a new name reads as a new thing. If "sleep quality" becomes "sleep health" two sentences later, the reader has to work out whether a different variable is meant.

Test: Would a reader who meets the alternative wording wonder whether a different entity, variable, group, or statistical quantity is being discussed? If yes, the term is fixed. If no, the wording is free.

Fixed terms (use the same name every time):
- Exposures, outcomes, instruments and scales, and named groups or arms
- Statistical quantities ("hazard ratio", "odds ratio", "indirect effect")
- Words that look generic but differ in technical meaning: "association" and "correlation"; "incidence" and "prevalence"; "risk", "odds", and "hazard"; a diagnosis and a trait ("autistic adults" and "adults with autistic traits")

Free wording (not governed by this pattern):
- A generic noun whose referent is unambiguous, such as "patients" and "participants" in a paper with a single cohort
- Pronouns, demonstratives ("this association"), and ellipsis that point back to a fixed term
- Reporting verbs and framing expressions (see Pattern 36)

For free wording, avoid both extremes. Do not rotate nouns for decoration: three different nouns for one cohort in three consecutive sentences is still a tell. Do not force uniformity either: replacing every "they" with "patients", or unifying wording the author varied, produces the mechanical repetition that Pattern 36 describes.

Before (a defined term drifts; fictional):
> Sleep quality was assessed with the Pittsburgh Sleep Quality Index. Poor sleep health was associated with higher depressive symptom scores. The relationship between sleep disturbance and depression remained after adjustment for age and sex.

After:
> Sleep quality was assessed with the Pittsburgh Sleep Quality Index. Poor sleep quality was associated with higher depressive symptom scores. This association remained after adjustment for age and sex.

Before (decorative rotation of a generic noun):
> Patients in the empagliflozin group had lower rates of hospitalization for heart failure (2.7% vs. 4.1%). Participants also demonstrated reduced cardiovascular mortality (3.7% vs. 5.9%). Subjects experienced decreased all-cause death rates (5.7% vs. 8.3%).

After:
> Patients in the empagliflozin group had lower rates of hospitalization for heart failure (2.7% vs. 4.1%), cardiovascular death (3.7% vs. 5.9%), and all-cause mortality (5.7% vs. 8.3%).

Rule: Give each defined term one name and repeat it; repetition of a technical term is a feature of scientific writing, not a defect. Leave free wording to the sentence: no rotation for variety, and no forced uniformity.

---

### 12. False ranges

Problem: LLMs use "from X to Y" constructions where X and Y aren't on a meaningful scale.

Before:
> The benefits of SGLT2 inhibitors span from reduced hospitalization for heart failure to improved renal outcomes, from cardiac protection to modest reductions in HbA1c.

After:
> SGLT2 inhibitors reduce hospitalization for heart failure and improve renal outcomes. They also lower HbA1c modestly.

---

## Style patterns

### 13. Em dash elimination

Rule: Replace every em dash (—) in the output, including ones that look natural or serve a standard parenthetical function.

Problem: Em dashes are one of the most recognizable markers of AI-generated text. LLMs insert them far more frequently than human writers, so even a single em dash can flag a document as potentially AI-written, and the author does not use them.

Replacement options (choose the best fit for each case):
- Parenthetical/appositive → commas: "X—a type of Y—does Z" → "X, a type of Y, does Z"
- Explanatory aside → parentheses: "the benefit—a 35% reduction—was significant" → "the benefit (a 35% reduction) was significant"
- Clause break → period or semicolon: "X occurred—Y followed" → "X occurred. Y followed"

Before (multiple em dashes):
> SGLT2 inhibitors—a relatively new drug class—have transformed heart failure treatment. The benefits—a 35% reduction in hospitalization—appeared early—within the first months of treatment.

After:
> SGLT2 inhibitors, a relatively new drug class, have transformed heart failure treatment. The benefits (a 35% reduction in hospitalization) appeared within the first months of treatment.

Before (a single, natural-looking em dash, which is also replaced):
> Among the subjective dimensions of sleep, the feeling of restfulness upon awakening—often termed restorative or refreshing sleep—is a particularly important clinical indicator.

After:
> Among the subjective dimensions of sleep, the feeling of restfulness upon awakening, often termed restorative or refreshing sleep, is a particularly important clinical indicator.

---

### 14. Title case in headings

Problem: AI chatbots capitalize all main words in headings.

Before:
> ## Statistical Analysis And Primary Endpoints

After:
> ## Statistical analysis and primary endpoints

---

### 15. Curly quotation marks

Problem: ChatGPT uses curly quotes (“...”) instead of straight quotes ("...").

Before:
> The authors defined “clinically significant” as a reduction of 5 mmHg or more.

After:
> The authors defined "clinically significant" as a reduction of 5 mmHg or more.

---

## Filler and hedging

### 16. Filler phrases

Before → After:
- "In order to assess efficacy" → "To assess efficacy"
- "Due to the fact that patients were excluded" → "Because patients were excluded"
- "At the present time" → "Currently" or omit
- "It is important to note that mortality was reduced" → "Mortality was reduced"
- "The study has the ability to detect" → "The study can detect"
- "With respect to safety endpoints" → "For safety endpoints"
- "in terms of sleep quality" → "with respect to sleep quality"

Exception: Single-word academic transitions ("Notably,", "Importantly,", "Interestingly,") are standard in research papers and should not be removed. Only flag them when stacked excessively (e.g., three in one paragraph).

---

### 17. Redundant multi-layered hedging

Problem: LLMs stack multiple hedging devices in a single sentence ("may suggest", "have the potential to", "beneficial effects", "in select populations"), creating vague, non-committal prose. The fix is to simplify the hedge structure, not to remove hedging entirely.

Principle: Academic writing needs hedging, but 1–2 well-chosen hedge words per claim is enough (e.g., "may reduce" or "may help reduce"). Remove the redundant layers (4–5 stacked hedges) while keeping the appropriate level of epistemic caution. See also Pattern 22 for when a slightly stronger cushion is appropriate.

Before (too many hedges stacked):
> These findings may suggest that SGLT2 inhibitors have the potential to confer beneficial effects on cardiovascular outcomes in select patient populations.

After (single appropriate hedge retained):
> These findings suggest a possible reduction in cardiovascular events with SGLT2 inhibitors.

Not this (all hedging removed, which is too assertive for observational/exploratory findings):
> ~~These findings suggest that SGLT2 inhibitors reduce cardiovascular events.~~

Distinction:
- RCT with significant primary endpoint → direct statement is fine: "Empagliflozin reduced cardiovascular death."
- Observational/secondary/exploratory finding → keep one hedge: "may reduce", "was associated with", "may help reduce"
- LLM-style multi-layer hedge → simplify to one hedge: "may suggest... have the potential to confer beneficial effects" → "suggest a possible reduction in..."

Author's form after a suggest-type verb. When "suggest", "suggesting", "indicate", or "indicating" is followed by a that-clause with "may", "might", or "could", the claim carries two hedges: one in the verb and one in the clause. The author keeps the verb and puts the remaining hedge in a noun phrase with "possible".

Before (fictional):
> In adults with chronic pain, poor sleep has been reported to be associated with fatigue, suggesting that sleep may be involved in their daytime functioning.

After:
> In adults with chronic pain, poor sleep has been reported to be associated with fatigue, suggesting the possible involvement of sleep in their daytime functioning.

Common conversions:
- "suggesting that X may be involved in Y" → "suggesting the possible involvement of X in Y"
- "suggest that X may play a role in Y" → "suggest a possible role of X in Y"
- "indicate that X may contribute to Y" → "indicate a possible contribution of X to Y"
- "suggest that X may reduce Y" → "suggest a possible reduction in Y with X"

Guardrails:
- Keep exactly one hedge. Do not keep "may" beside "possible", and do not drop the hedge ("suggesting the involvement of X").
- If the noun phrase would need stacked "of ... of ... for" phrases, or the that-clause carries a number, a comparison, or more than one condition, keep the that-clause and tell the author. The noun phrase must not hide an actor or a condition (see Reader clarity before compression).
- The rule applies only after suggest-type verbs. "X may reduce Y" with no such verb has a single hedge and stays.
- Final check 12(c) does not reverse this form: after a suggest-type verb, "the possible involvement of X in Y" is the author's hedge, not a hidden action.

---

### 18. Generic positive conclusions

Problem: Vague upbeat endings.

Before:
> Empagliflozin reduced heart failure hospitalization and cardiovascular death when added to standard care, with a benefit that was consistent in patients with and without heart failure at baseline, representing a major step in the right direction for cardiovascular medicine. The future looks bright for patients with type 2 diabetes as these exciting findings continue to reshape clinical practice.

After:
> Empagliflozin reduced heart failure hospitalization and cardiovascular death when added to standard care. The benefit was consistent in patients with and without heart failure at baseline.

---

## LLM-specific word choice patterns

### 19. "link" in any form instead of "associated with"

Problem: LLMs prefer the casual verb "linked to" over the more precise academic phrasing "associated with" or "reported to be associated with." The author does not use "link" in any form in a manuscript: not the verb ("linked to", "link X to Y", "linking") and not the noun ("the link between", "a causal link").

Before:
> EDS has been linked to shorter sleep duration, insomnia symptoms, depressive symptoms, and fatigue.

After:
> EDS has been reported to be associated with shorter sleep duration, insomnia symptoms, depressive symptoms, and fatigue.

Before (noun, fictional):
> The link between evening light exposure and delayed sleep onset is well documented.

After:
> The association between evening light exposure and delayed sleep onset is well documented.

Choose the replacement from the context:
- Findings of earlier studies (Introduction, Discussion): "has been reported to be associated with" or "have been reported to be associated with".
- The study's own results: "was associated with".
- Noun: "the association between X and Y"; "a causal link" → "a causal relationship".
- A consequence that the cited evidence states as causal: "can lead to". Do not use it for an observational association (Pattern 22).
- Data linkage: use "merge"/"combine". "successfully linked with T2 data" → "successfully merged with T2 data". "Record linkage" stays when it names a method.
- Keep "link" only inside a verbatim quotation, the title of a cited work, or a proper name.

Text from coauthors: the rule applies to every source of the text, including tracked changes by coauthors and editors. If such a change replaces "reported to be associated with" with "linked to", do not accept that part; keep "reported to be associated with" and accept the rest of the edit.

---

### 20. Overuse of "Beyond" as a transition

Problem: LLMs frequently use "Beyond" to introduce additional points, which sounds informal and journalistic. In academic writing, "In addition to" is more standard.

Before:
> Beyond the association with sleep disturbances, EDS was also related to impaired daytime functioning.

After:
> In addition to the association with sleep disturbances, EDS was also related to impaired daytime functioning.

---

### 21. Overuse of "via" instead of "through"

Problem: LLMs prefer the Latin shorthand "via" where "through" or "by means of" is more natural in academic prose.

Before:
> Informed consent was obtained via the online form.

After:
> Informed consent was obtained through an online form.

---

### 22. Overly assertive causal claims (insufficient hedging)

Problem: LLMs tend to state causal or interventional implications too strongly, dropping hedging words that academic writing requires. In observational studies especially, appropriate epistemic caution is essential.

Before:
> Among young adults, addressing fatigue may reduce the risk of developing depressive symptoms.

After:
> Among young adults, addressing fatigue may help reduce the risk of developing depressive symptoms.

Principle: For observational or speculative claims, soften the causal phrasing with an additional cushion word ("may help reduce", "could potentially contribute to") rather than stating it as near-direct causation ("may reduce", "can prevent"). This is not the same as the redundant multi-layer hedging in Pattern 17. Here, a two-word softening ("may help") is intentional and appropriate, whereas Pattern 17 targets excessive 4–5 layer stacking ("may suggest... have the potential to confer beneficial effects").

---

### 23. Artificially condensed expressions

Problem: LLMs compress complex ideas into unnaturally compact forms, either by packing nouns into dash-compounds or by substituting abstract shorthand for concrete explanations. Academic writing should be expanded and readable.

Type A: compressed noun-dash phrases

Before:
> a reinforcing fatigue–sleepiness cycle

After:
> a reinforcing cycle of fatigue and sleepiness

Before:
> the sleep–mood–cognition pathway

After:
> the pathway connecting sleep, mood, and cognition

Type B: abstract shorthand without elaboration

Before:
> Bidirectional associations between screen use before sleep and weekday sleep duration suggest mutual reinforcement.

After:
> Bidirectional associations between screen use before sleep and weekday sleep duration suggest a potentially self-reinforcing cycle, with each behavior possibly exacerbating the other.

Principle: When you encounter condensed expressions, whether dash-compounds or abstract terms like "mutual reinforcement," "bidirectional relationship," or "complex interplay", expand them into readable phrasing that makes the meaning explicit.

---

### 24. Avoid "where" as a non-locative connector

Problem: LLMs frequently use "where" to tack on elaborating clauses (especially after a comma), even when no location or setting is involved. In academic medical writing, this reads as awkward and informal. Rewrite the sentence so the additional information is presented as an independent clause, a parenthetical, or a prepositional phrase instead.

Before:
> Interestingly, although men reported higher rates of generative AI use than women, women were overrepresented among those who used LLMs for emotional support, particularly at the most intensive level, where almost daily use was more than twice as common in women as in men.

After:
> Interestingly, although men reported higher rates of generative AI use than women, women were overrepresented among those who used LLMs for emotional support, with almost daily use more than twice as common in women as in men.

Principle: Only keep "where" when it truly refers to a physical location, a dataset/cohort, or a well-defined conditional context (e.g., "in trials where blinding was not feasible"). When "where" is used simply as a loose connector to add detail, prefer "with" or restructure into a new clause. Avoid substituting "in which" as the default replacement, because "in which" also reads as an LLM tell in academic prose, and a simple "with"-phrase, prepositional phrase, or new sentence is almost always more natural. Reserve "in which" for cases where no other construction works.

---

### 25. Avoid "yield" as a result verb

Problem: LLMs overuse "yield" (e.g., "yielded results", "did not yield estimates") to describe analytic outputs. In academic medical writing, more specific verbs such as "produce", "provide", "generate", or "fail to produce" read more naturally and precisely.

Before:
> RI-CLPM analyses did not yield stable, interpretable within-person cross-lagged estimates due to sparse transitions in ordinal predictors.

After:
> RI-CLPM analyses failed to produce stable, interpretable within-person cross-lagged estimates due to sparse transitions in ordinal predictors.

Principle: Replace "yield/yielded" with a more precise verb that matches the context: "produce/produced", "provide/provided", "generate/generated", or "fail to produce" for negative results. Reserve "yield" for contexts where it is genuinely standard (e.g., chemical/biochemical yields).

---

### 26. Minor word-choice refinements (remain, given)

"remain" → a be-verb (more natural in most contexts):
- Before: However, these interpretations remain speculative.
- After: However, these interpretations are still speculative.

"Given" → "due to" when it introduces a reason:
- Before: ...are still speculative given the small sizes of the subgroup samples.
- After: ...are still speculative due to the small sizes of the subgroup samples.

---

### 27. Preserve logical discourse markers (do not over-trim connectives)

Problem: Aggressive AI-pattern removal can strip the connectives that carry a paper's logic, leaving choppy, hard-to-read prose. This is a common failure mode of automated humanizing. Logical discourse markers are not AI tells; they are hallmarks of good human academic writing, and removing them is itself a defect.

Preserve (do not delete): Although / Whereas / Thus / Hence / Thereafter / In contrast / Conversely / Based on these results / To that end / As expected / In agreement with previous reports / Over and above. A measured "not only ... but also ..." (about once per paragraph) is also natural and should be kept. This refines Pattern 9, which targets only its *overuse*, not a single natural instance.

Distinguishing rule: ask whether the phrase *inflates meaning* (delete) or *makes logic explicit* (keep).
- "underscores the pivotal importance of ..." → inflates meaning → delete (Patterns 1, 7).
- "Based on these results, we examined ..." → makes logic explicit → keep.

Benchmark (the "sweet spot"): Well-written, pre-AI human papers chain discourse markers densely and naturally ("Based on these initial observations ... To that end ... As expected ... In agreement with previous reports ... Over and above the impact of [the main exposure] ...") while using no inflated AI vocabulary. Aim for that profile: trim inflated vocabulary and significance puffery, but keep the logical connectives that make the argument easy to follow.

Vary connectives by logical relation, but only to avoid near repetition, never for decoration. When you add or rewrite a connective (per Pattern 30), first identify the logical relation the sentence actually needs, then choose a marker that fits it. If the same marker was just used nearby, substitute another from the *same* relation group so the prose does not repeat mechanically. Common groups:
- Result / consequence: thus, hence, therefore, consequently, accordingly
- Addition: moreover, furthermore, in addition (and "additionally" once per paragraph, per Pattern 7)
- Contrast: however, in contrast, conversely, on the other hand
- Concession: although, albeit, nonetheless, nevertheless, even though
- Reason / grounds: because, since, as, given that
- Sequence / enumeration: first / second, to begin with

Guardrail (this is not an exception to Pattern 11): vary connectives only when the relation is genuinely present and a near-repeat would otherwise occur. Do not sprinkle uncommon connectives (albeit, thereby, whereby, heretofore) to "sound human". That is decoration, and it reads as artificial. Each connective must be earned by the logic of the sentence. Skilled human writers reach for "thus", "hence", "moreover", or "albeit" because the relation calls for it, not to diversify their vocabulary.

---

### 28. Re-contextualize over-condensed semantic links

Problem: LLMs compress a relation into an over-direct phrasing. Expand it into natural, contextualized wording.

- Before: These males may carry substantial unmet needs to discuss their difficulties.
- After: These males may carry substantial unmet needs when it comes to discussing their difficulties.

(See also Pattern 23 on artificially condensed expressions; Pattern 28 specifically targets over-direct *semantic* links rather than noun-dash compounds.)

---

### 29. Ornamental -ly intensifier adverbs

Problem: LLMs dress up sentences with -ly intensifiers that add emphasis but no information ("markedly reduced", "critically important", "remarkably consistent"). Human-written epidemiology papers use -ly adverbs almost exclusively *functionally*: to convey magnitude, frequency, direction, or calibration.

Words to watch (ornamental; delete or downgrade): markedly, remarkably, strikingly, dramatically, profoundly, critically, fundamentally, notably (as a mid-sentence adverb, e.g. "a notably higher rate"), significantly (with no statistical test behind it), increasingly, rapidly (figurative), uniquely, vastly, deeply, exceptionally, substantially (with no quantitative backing)

Functional adverbs to keep (these carry information): approximately, slightly, modestly, consistently, almost, only, largely, generally, relatively, "statistically significantly" / "differed significantly" (when an actual test result is being reported), substantially (when it refers to a real, stated effect-size difference)

Decision rule: Delete the adverb mentally and ask whether any information was lost. If nothing was lost, it was ornamental, so delete it or replace the emphasis with the concrete number or comparison it was gesturing at. If it conveyed magnitude, frequency, direction, or calibration, it is functional, so keep it.

Before:
> Patients with both conditions face a markedly reduced median survival of approximately 4 years, and poor adherence critically worsens prognosis. The effect was remarkably consistent across subgroups, and the prevalence of heart failure in this population is increasingly rising.

After:
> Patients with both conditions have a median survival of approximately 4 years; poor adherence worsens prognosis. The effect was consistent across subgroups. In this population, the prevalence of heart failure is rising.

Benchmark (how well-written human papers use -ly adverbs): In strong epidemiology writing, the -ly adverbs almost always quantify or calibrate rather than decorate. Typical examples read like "the highest-exposure group consistently had lower mortality risk", "the exposure slightly decreases along the gradient", or "the study showed a modest association between the exposure and better self-rated health". Each adverb ("consistently", "slightly", "modest") carries information about frequency, magnitude, or calibration; none merely decorates. Aim for that profile.

(Note: Pattern 1's example "markedly reduced median survival" is the same defect viewed as significance inflation; Pattern 29 generalizes it to all ornamental intensifiers.)

---

### 30. Connective-preserving edits (never bare-delete a transition)

Problem: When an AI-pattern sentence opener is removed (an "Additionally," beyond the once-per-paragraph allowance, an "-ing" tail per Pattern 3, significance inflation per Pattern 1), the logical relation it marked (addition, contrast, or consequence) still exists between the sentences. Deleting the marker without replacing it produces bare, disconnected sentences (asyndeton). Choppy, connective-stripped prose is itself a tell of automated AI cleanup, and a known failure mode of humanizing passes.

Rule: edit, don't excise. Whenever you remove a sentence-initial transition or a clause that carried the link to the previous sentence, restore the link by one of:
1. Substituting a natural connective: "In addition," / "Moreover," / "However," / "By contrast," / "We also found that ..."
2. Echoing a key noun from the previous sentence at the start of the new sentence (old-to-new information flow): "... was associated with nonrestorative sleep. Nonrestorative sleep, in turn, ..."
3. Restructuring the two sentences into one with a conjunction that names the relation (because, although, whereas) or a semicolon. A default ", and this ..." does not restore the link; it hides it (see Pattern 35).

Before (the AI text):
> Additionally, empagliflozin reduced cardiovascular death, highlighting its cardioprotective effects. Additionally, the benefit appeared within months of treatment initiation.

Wrong fix (bare deletion, which creates choppy asyndeton):
> Empagliflozin reduced cardiovascular death. The benefit appeared within months of treatment initiation.

Also wrong (the gap is filled with a default ", and this", which leaves the relation unnamed):
> Empagliflozin also reduced cardiovascular death, and this benefit appeared within months of treatment initiation.

Right fix (a connective plus an echoed noun):
> Empagliflozin also reduced cardiovascular death. This benefit appeared within months of treatment initiation.

Division of labor with Pattern 27: Pattern 27 lists the discourse markers you must not *remove*; Pattern 30 governs what you must do when an edit *would otherwise leave a gap*: replace or restructure, never just cut.

---

### 31. Paragraph cohesion (old-to-new flow and paragraph-opening markers)

Problem: Sentence-level edits accumulate into paragraph-level damage: topic sentences get blunted, the chain from one sentence to the next breaks, and the contrast/continuity markers that tie paragraphs together disappear. Well-written human papers are tightly chained.

What well-written human papers do:
- Within a paragraph, each sentence picks up a key word from the previous one (old-to-new flow), e.g. "the exposure was associated with a higher functional score. The functional index used here consists of ... To perform these activities, ...". The repeated key term ("functional") chains the sentences so the reader is never dropped.
- Between paragraphs, the opening sentence names what the paragraph is about and, where the logic requires it, carries an explicit marker: "However, ...", "On the other hand, ...", "In addition to the differential effects described above, it is worth noting that ...", or "Taken together, the results suggest ...".
- Inside a paragraph, human authors mark the relation at the START of the sentence far more often than an LLM does. In 22 Introduction and Discussion sections by experienced epidemiologists, 31% of sentences opened with a connective or enumerator (However, Thus, In addition, For example, First); the same content written by an LLM opened 6% of its sentences this way and instead linked sentences by making each new subject a summary noun or pronoun for the previous sentence ("This finding ...", "These results ...", "Such patterns ..."). The author's own pre-2022 drafts opened 37% of sentences with a connective. Do not remove sentence-initial connectives to make the text look less formulaic, and do not replace them with summary-noun subjects. The limits that do apply: a connective must name a relation the text actually has (Pattern 27), "In addition" / "Additionally" / "Moreover" / "Furthermore" at most once per paragraph, and not the same connective in two consecutive sentences. In an Introduction, sentence-initial "However" is kept for the one turn the section is built on, usually the gap: the same experienced authors used it at most once in 10 of 11 Introductions, and none in three. Write any other opposition in an Introduction with a fronted "Although" clause, "whereas" or "but" inside the sentence, a mid-sentence "however", or "In contrast" for a comparison of two named things. "Of note," and "Notably," mark the one finding the reader should stop at; keep the author's, at most once per section.

Checklist (apply to every paragraph after editing):
1. Does the first sentence state what the paragraph claims or covers?
2. From the second sentence on, is each sentence linked to the previous one by either a connective or an echoed key word? If a link was broken by an edit, restore it (Pattern 30).
3. Across paragraphs, are the contrast/continuity openers (However / In contrast / On the other hand / Overall / Taken together / In addition to X) still present where the argument needs them? Add one if a paragraph now starts abruptly.

---

### 32. Paraphrastic repetition of the same claim

Problem: LLMs restate the same claim 2–3 times using different words within the same paragraph or across adjacent sentences, often joined by "In other words," "That is," "Put differently," or "Essentially,". Each sentence should advance the argument, not rephrase the previous one.

Words to watch: In other words, That is, Put differently, Essentially, To put it another way, Simply put, This means that (when followed by a near-verbatim restatement)

Before:
> These findings suggest that sleep disturbance is associated with depressive symptoms. In other words, poor sleep quality may contribute to the development of depression. That is, disrupted sleep patterns appear to play a role in mood disorders.

After:
> These findings suggest that sleep disturbance is associated with depressive symptoms.

Before:
> Empagliflozin reduced the risk of cardiovascular death. Put differently, patients treated with empagliflozin had a lower likelihood of dying from cardiovascular causes. Essentially, the drug conferred a survival benefit.

After:
> Empagliflozin reduced the risk of cardiovascular death.

Principle: State each claim once. If a second sentence follows, it should add new information (a mechanism, a comparison, a qualification), not repackage the same assertion in different vocabulary. When removing paraphrastic repetitions, keep the version that is most specific or most precisely worded and delete the rest. Apply Pattern 30 (connective-preserving edits) if deletion would break the logical flow to the next sentence.

Exception: Genuine clarification of a technical term is not paraphrastic repetition. "The hazard ratio was 0.65, meaning that empagliflozin reduced the event rate by 35% relative to placebo" adds information by translating a statistical metric into a clinical interpretation. The problem is when the "clarification" says the same thing in equally vague terms.

---

### 33. Content-free evaluation and empty preview sentences

Problem: LLMs insert standalone sentences that add no data, mechanism, comparison, or claim. They appear in two forms: (a) verdict sentences that merely label a finding as important, and (b) empty preview or throat-clearing sentences that announce a topic or transition before the next sentence actually states it (see Example 6 in [reader clarity](references/reader-clarity.md)). These are distinct from Pattern 1 (significance inflation embedded within data-bearing sentences) and Pattern 3 (-ing tails appended to factual sentences); Pattern 33 targets freestanding sentences that carry no substantive content of their own.

Words to watch: This is an important/significant/noteworthy finding. These results are of clinical/public health significance. This observation is clinically relevant. This finding has important implications. This is a meaningful/notable result. This deserves attention. Interpreting X requires careful consideration of Y. These findings bear on how X is assessed. While X may affect Y, the precise mechanisms remain poorly understood.

Before:
> Empagliflozin reduced cardiovascular death by 38%. This is a noteworthy finding. The benefit was consistent across subgroups. This observation is of clinical significance.

After:
> Empagliflozin reduced cardiovascular death by 38%. The benefit was consistent across subgroups.

Before (empty preview, fictional):
> Moreover, interpreting sleep as a potential mediator requires careful consideration of depression. Depression commonly co-occurs with both conditions and affects sleep and daytime functioning.

After:
> Depression commonly co-occurs with both conditions and affects sleep and daytime functioning.

Principle: If a finding is genuinely significant, show why: state the mechanism, the clinical consequence, or the contrast with prior evidence. If a sentence only announces that a topic requires consideration or bears on practice, delete it and let the next sentence state the point directly. When deleting, apply Pattern 30 (connective-preserving edits) if the logical link to the preceding sentence would otherwise break.

Exception: An evaluation or topic sentence is acceptable when it states a concrete claim or reason in the same sentence ("This finding is clinically relevant because it identifies patients who may benefit from earlier intervention") or serves as an established section signpost ("Some limitations should be noted."). The standalone verdict ("This is important.") and the empty preview that adds nothing to the sentence that follows are the targets.

---

### 34. Sentence rhythm and structural diversity (burstiness), in the service of clarity

Burstiness is required, but never at the cost of clarity. AI-generated text converges on a narrow band of sentence lengths (typically 15-25 words) with uniform Subject-Verb-Object openings; human writing mixes short and long sentences with varied openings. Every paragraph of three or more sentences must show this variation (see the Benchmark below for the criterion). Obtain it only through edits that keep actors, comparisons, conditions, and logical links explicit (see Reader clarity before compression).

What to change (structure only, not vocabulary):
1. Split sentences that stack conditions or comparisons. A sentence that makes readers hold several conditions in memory is both a clarity defect and a source of long-sentence uniformity. Split it so each sentence carries one comparison or condition.
2. Combine adjacent supporting sentences (not claim sentences) when they share a logical relation, using a conjunction or a semicolon that names that relation. This is a characteristic of the author's style. A comma plus "and" names no relation, so it is not a valid way to combine sentences for rhythm; use it at most once per paragraph, and only for genuinely parallel facts (Pattern 35).
3. Diversify sentence openings. If three consecutive sentences start with a noun-phrase subject, restructure one to open with a prepositional phrase ("In this meta-analysis,"), a subordinate clause ("Although the sample was small,"), or a connective ("However,").
4. Relocate clause elements. Move a qualifying phrase from the end to the beginning, or vice versa: "In patients over 65, the risk was elevated" vs. "The risk was elevated in patients over 65."

What not to change:
- Do not merge an existing short sentence that states a claim outright ("The largest difference was cost.") into its neighbor; see Voice calibration. Such sentences already supply the short end of the rhythm. Obtain the remaining variation from the supporting sentences around them
- Do not introduce staccato drama (multiple new very short sentences in a row for rhetorical effect)
- Do not merge sentences in a way that hides which comparison or condition applies to which result
- Do not alter technical vocabulary, data, or the author's approved strength of interpretation
- Do not break the connective structure (Pattern 27/30/31 still apply)
- Do not change the voice (active/passive) of the original unless this is needed to make the actor explicit (see Reader clarity before compression)

Interaction with Pattern 29 (ornamental adverbs): Deleting an adverb like "markedly" can leave a shorter sentence that fits the uniform cadence. After removing ornamental adverbs, re-check the paragraph's rhythm; if it has become uniform, restructure one of the supporting sentences.

Before (uniform rhythm: 16, 15, 14, 13 words):
> All three DACS had elevated PRRs for pantry overflow compared with comparator services (PRR <= 2.07). PRRs for bean hoarding were markedly higher for DACS (MorningHarbor 77.89, CopperKettle 3.92, DailyGrind 3.24). Four of eight comparator services had no bean hoarding reports whatsoever in the database. The remaining four comparator services, by contrast, had PRRs that were below one.

After (more varied rhythm: 16, 12, 18 words):
> All three DACS had elevated PRRs for pantry overflow compared with comparator services (PRR <= 2.07). PRRs for bean hoarding were higher (MorningHarbor 77.89, CopperKettle 3.92, DailyGrind 3.24). Among the eight comparator services, four had no bean hoarding reports; the remaining four had PRRs below 1.

Benchmark: In well-written human medical papers, sentence lengths within a single paragraph typically range from about 10 to 55 words, with standard deviations of 10-15 words; the author's short claim sentences may be shorter. AI-generated paragraphs typically have standard deviations under 5 words.

Criterion (used in the self-audit and the final rhythm check): A paragraph of three or more sentences is too uniform if all of its sentences fall within a 5-word range of each other. Restructure it until at least one sentence is notably shorter and one notably longer than the paragraph average.

Clarity example (illustrative, not research evidence). Splitting a compressed sentence often adds rhythm and clarity together:
- Dense: `Using matched samples from both settings and adjusted models, exposure predicted higher mortality in both settings despite attenuation.`
- Clearer: `We compared matched samples from both settings. The association between exposure and mortality was weaker after adjustment but remained present in both settings.`

Name the actual exposure and adjustment variables where needed for the argument. Do not invent them to complete an ambiguous sentence. See [reader clarity](references/reader-clarity.md) for the full audit.

---

### 35. Independent clauses chained with ", and" (especially ", and this/it ...")

Words to watch: ", and this ...", ", and it ...", ", and these ...", any ", and" that joins two independent clauses, gapped clauses (", and greater in A than in B"), lists nested inside lists, "between X and A and B"

Problem: LLMs join independent clauses with ", and" by default, whatever the relation between them. A cause, a contrast, or a specification then reads as a plain list, and the reader has to reconstruct the logic. When the second clause opens with "this" or "it", the referent is often unclear as well (see example 2 in [reader clarity](references/reader-clarity.md)). The construction appears most often where other edits leave a gap: after an -ing tail is deleted (Pattern 3), when a link is restored (Pattern 30), or when sentences are merged for rhythm (Pattern 34).

Rule: do not join two independent clauses with ", and". Name the relation between them and write it out; when there is no relation to name, write two sentences.
- Cause or grounds: "because", "as", or two sentences with "Thus,"
- Contrast: "whereas", "while", or two sentences with "However,"
- Concession: "although"
- Degree or location of the same finding (where it was strongest, in whom it occurred): a phrase attached to the first clause, such as "most prominently for X" or "particularly in X"
- Closely related supporting facts: a semicolon (author's style)
- Parallel, independent facts: two sentences (the default), or "while" / "whereas" when the two facts are set side by side for comparison ("Pain decreased in the intervention group, while sleep duration did not change in either group"). Not ", and"

When the second clause opens with "this" or "it", rewrite it in one of these ways or name the referent ("This benefit ..."). These connectives are chosen because the logic requires them, so they are not the decorative variation that Pattern 27 warns against. Do not use "where" or "in which" as the replacement (Pattern 24).

Before (fictional data, as in Pattern 34):
> User-reported service data showed disproportionately higher reporting of pantry overflow and bean hoarding for DACS, and this was most prominent for MorningHarbor. Although bean hoarding was infrequent, its impact on user satisfaction may be disproportionate to its frequency, and it warrants attention in service design.

After:
> User-reported service data showed disproportionately higher reporting of pantry overflow and bean hoarding for DACS, most prominently for MorningHarbor. Although bean hoarding was infrequent, it warrants attention in service design because its impact on user satisfaction may be disproportionate to its frequency.

In the first sentence, "this" had no clear referent, and the clause only stated where the same finding was strongest, so it becomes a phrase. In the second, ", and it warrants attention" hid a causal relation: the issue warrants attention because its impact may exceed its frequency.

Not targeted: simple lists ("A, B, and C"), a compound predicate of two short verbs without a second subject ("was infrequent and mild"), and the ", and" before the last item of a list.

Three related constructions are targeted even though they have no second subject. They are most common in Results sentences that report many comparisons and in Introduction or Discussion sentences that cite many studies, and they also come from the author's draft, not only from your edits.

1. Stacked predicates on one subject. A subject that carries three or more predicates, or two predicates separated by statistics, parentheses, or a block of citations, makes the reader hold the subject across the whole sentence. A gapped clause (", and greater in A than in B", ", and later in C"), which drops both subject and verb, is worse. Split the sentence where the subject or the comparison changes, and restate the subject in the new sentence.

   In Introduction and Discussion the separator is usually a citation block: "X has been associated with A (refs), and with B (refs)". After four or five references, the reader no longer knows what ", and with" attaches to. When the sentence then continues past a semicolon to another subject, the reader has to hold three things at once. This is often the first sentence of the paper, where it does the most damage.

   Before (fictional):
   > Shift work has been associated with poorer glycemic control, including among workers who had never received a diagnosis of diabetes [1, 2, 3, 4], and with weight gain [5, 6]; night work has likewise been associated with weight gain [7].

   After:
   > Shift work has been associated with poorer glycemic control, even in workers who had never received a diagnosis of diabetes [1, 2, 3, 4]. Shift work has also been associated with weight gain [5, 6], as has night work [7].

   In Results the separator is usually statistics.

   Before (fictional data):
   > Serum ferritin differed among the clinics (χ² = 12.4, p = 0.006) and was lower in clinics A (p = 0.010) and B (p = 0.021) than in clinic D, and lower in clinic B than in clinic C (p = 0.034), whereas clinic C did not differ from clinic D (p = 0.410) and had higher ferritin than clinic A (p = 0.018).

   After:
   > Serum ferritin differed among the clinics (χ² = 12.4, p = 0.006) and was lower in clinics A (p = 0.010) and B (p = 0.021) than in clinic D. Ferritin was also lower in clinic B than in clinic C (p = 0.034). Clinic C did not differ from clinic D (p = 0.410) and had higher ferritin than clinic A (p = 0.018).

2. Nested lists. When the items of a list contain their own "and" or their own comma list, the reader cannot see where one item ends. Separate the outer items with semicolons.

   Before (fictional):
   > Earlier studies linked poorer school performance to early waking in children [1], delayed or irregular bedtimes in adolescents [2], young adults [3], and older adults [4], and short naps in shift workers [5].

   After:
   > Earlier studies reported associations between poorer school performance and several sleep features: early waking in children [1]; delayed or irregular bedtimes in adolescents [2], young adults [3], and older adults [4]; and short naps in shift workers [5].

3. "between X and Y" when Y contains "and". "Correlations between each covariate and A and B" does not show which "and" closes the pair. Name the second side as one unit: "correlations between each covariate and each of the two outcomes (A and B)".

When you shorten text to meet a word limit, reread every sentence you shortened for these constructions and for pronouns introduced to save words ("remained associated with it"). Restore the noun even if it costs words; drop a lower-priority sentence instead (see Shortening order in [reader clarity](references/reader-clarity.md)).

---

### 36. Over-repeated non-term phrases

Problem: When avoiding AI vocabulary or standard phrases (such as "statistically significant" or "mediated"), models often lock onto a single replacement phrase (such as "excluded the null" or "carried the association") and repeat it across multiple paragraphs. The first use reads naturally; the fifth or eighth use reads like a mechanical rule applied by an algorithm.

Division of labor with Pattern 11: Pattern 11 fixes the name of every defined term (a study construct, exposure, outcome, group, or statistical quantity) according to its test: would a reader take the alternative wording for a different thing? Pattern 36 applies only to wording that passes that test as free: idioms, replacement predicates, reporting verbs, and framing expressions. Never replace a fixed term with a synonym to satisfy Pattern 36.

Before (fictional):
> In the primary model, the indirect estimate through sleep quality excluded the null (0.08; 95% CI, 0.05 to 0.11), whereas the estimate through sleep duration did not exclude the null. The exposure-mediator interaction excluded the null in group A, whereas it did not exclude the null in group B. Across all four sensitivity models, the indirect estimate through sleep quality excluded the null.

After:
> In the primary model, the indirect estimate through sleep quality excluded the null (0.08; 95% CI, 0.05 to 0.11), whereas the confidence interval for sleep duration included zero. The exposure-mediator interaction was statistically significant in group A, whereas the estimate in group B was compatible with the null. Across all four sensitivity models, the confidence interval for sleep quality remained above zero.

Rule: When a non-term replacement phrase appears four or more times across a manuscript, keep one or two natural uses and vary the rest with plain, direct wording (such as "was associated with", "was statistically significant", "the confidence interval included zero", "was compatible with the null", or "remained above zero"). Preserve the statistical meaning when varying phrasing: never turn "did not exclude the null" into a claim of absence ("did not mediate", "was not present") or imply a between-group difference without a direct comparison. Do not replace one pet phrase with another stylized idiom; prefer plain academic phrasing.

#### Local form: one reporting verb forced onto parallel clauses

Problem: The same lock-in happens inside a sentence and across adjacent sentences. When a model summarizes several studies in parallel clauses, it tends to give every clause the same reporting verb ("reported ... reported ...", "showed ... showed ... showed ..."), because the parallel frame makes the repeated verb the most likely continuation. A model asked to review a sentence makes the same move in reverse: it sees two different verbs in parallel clauses and proposes to unify them "for parallelism".

Before (fictional):
> Nurses on rotating shifts showed shorter sleep duration in actigraphy recordings, while nurses on permanent night shifts showed more daytime sleepiness on the Epworth Sleepiness Scale.

After:
> Nurses on rotating shifts had shorter sleep duration in actigraphy recordings, while nurses on permanent night shifts reported more daytime sleepiness on the Epworth Sleepiness Scale.

Rule: Choose each verb from what the study measured, not from the neighbouring clause. "Reported" fits self-report (questionnaires, interviews); "had" or "showed" fits a measured or observed result (actigraphy, polysomnography, a registry diagnosis); "was associated with" fits a model estimate. The group names stay fixed (Pattern 11); only the verb moves.

Guardrails:
- Do not unify verbs that the author varied. If the input says one group "reported" a result and another "had" one, keep both; the difference may record how each result was measured.
- Do not vary a verb only to make it differ. Two clauses that rest on the same kind of evidence can share a verb.
- If the input does not say how a result was measured, keep the author's verb. Choosing "reported" or "measured" without that information adds a claim (see the fidelity check).

Not a target of Pattern 36: a long noun phrase or a defined term repeated in full. Human authors repeat long noun phrases word for word ("religious service attendance", a four-part list of stakeholders four times in one Discussion); in the corpus above, repeated four-word sequences were about twice as frequent in the human texts as in the LLM versions of the same content (16 vs 7 per 1,000 words; the author's own pre-2022 drafts: 23). Do not shorten, abbreviate, or vary such a phrase to avoid repetition (see also Pattern 11).

---

### 37. Flattened evidence status (every cited claim written as an established fact)

Problem: An LLM writes every claim it is given in the same voice. A well-established fact, a pattern seen in several studies, a single study in one population, a contested finding, and a proposed mechanism all come out as plain present-tense statements, so the reader can no longer tell textbook knowledge from one report. Experienced human authors make the distinction in the form of each sentence. In 466 sentences about prior literature from 22 sections by experienced epidemiologists, compared with an LLM version of the same content, the LLM turned about one in five attributed reports into bare facts, stated about one in five hedged mechanisms flatly (sometimes turning an association into a cause), and dropped the words that tell how much evidence there is ("some", "a few", "growing", "preliminary"). The number of citations did not decide the form: claims with one citation were stated as fact and as a report about equally often. What decided it was the kind of evidence and the claim's role in the argument.

How human authors write each kind (the status letters match the author's CEC sheet):

| Status | When | Form | Example (fictional) |
|---|---|---|---|
| E, established knowledge | statistics, definitions, classifications, guidelines, textbook knowledge, agreement of several meta-analyses, background used as a premise of the argument | present tense, the phenomenon as subject, no hedge, citation only | "Insomnia is a risk factor for depression [3]." |
| B, a body of studies | several studies point the same way, not yet settled | present perfect, studies or evidence as subject, a quantity word | "Several cohort studies have reported that ... [6-9]." / "Growing evidence suggests that ... [10-12]." |
| S, one or a few reports | one or two studies, one population, country, or design, a new topic | past tense, a subject that shows it is one study; population, design, or size may be named | "A recent study of Japanese shift workers found that ... [15]." |
| C, conflicting reports | studies disagree | set the reports against each other | "Some studies have reported X [17, 18], whereas others found no association [19]." |
| M, mechanism, theory, hypothesis | proposed pathways and explanatory models | may / could / plausible; theories as proposals | "Evening light exposure may delay circadian timing [20]." / "One proposed explanation is that ... [21]." |

Two rules that override the table:
- The association that the manuscript itself tests is written as a report (B or S), however many studies support it. A claim the study sets out to examine is not a premise.
- Statements about the literature itself ("Most previous studies have been cross-sectional") are stated plainly.

Before (fictional):
> Long commuting shortens sleep [23]. Evening screen use delays circadian timing [20]. Studies have shown that social jetlag impairs school attendance [9].

After (when [23] is one study of Japanese workers, [20] proposes a mechanism, and [9] is one cross-sectional study):
> A study of Japanese workers found that longer commuting was associated with shorter sleep [23]. Evening screen use may delay circadian timing [20]. In one cross-sectional study of adolescents, social jetlag was associated with lower motivation to attend school [9].

Guardrails:
- Decide the status from the evidence the input gives you (the citation context, the author's notes, a CEC sheet). If the input does not tell you whether a claim is established or rests on one study, do not guess: keep the author's form and flag the sentence for the author ("[STATUS?: established or single report?]").
- Do not add a reporting frame to an established fact ("Insomnia has been reported to be a risk factor for depression" for a textbook fact), and do not add study details to a body of evidence; details are what mark a single report.
- A quantity word must match the citations: "several studies" needs several citations; one citation is "a study" or "a previous study". Do not inflate one study into "studies have shown".
- Keep each claim's strength (fidelity check). Moving a claim from fact to report, or adding "may" to a mechanism, is a change of status, not of content; report it in the change list.
- Vary the reporting frame across the manuscript (Pattern 36, local form): evidence frames ("Previous evidence has suggested that"), impersonal passives ("has been reported to be associated with", "has been proposed as"), quantified studies ("several studies have reported"), and single studies ("one study of ... found") were all common in the human texts.

---

## Process (two-pass draft-audit)

### Pass 1: draft rewrite

1. Read the input text carefully.
2. Audit meaning and information priority first. Identify unclear referents, omitted comparisons, stacked conditions, and redundant summary sentences using references/reader-clarity.md. Restore necessary relations without inventing facts.
3. Restructure sentence rhythm (Pattern 34). Before touching vocabulary, vary sentence lengths and diversify sentence openings across each paragraph. Keep the author's short claim sentences short; take the variation from the supporting sentences.
4. Identify and fix all vocabulary/phrase-level patterns (Patterns 1-33, 35, and 36). After removing a transition or linking clause, check whether the logical relationship remains clear. Add a link only when needed; do not replace redundant summaries with generic bridge sentences. After removing ornamental adverbs (Pattern 29), re-check that the paragraph's rhythm has not become uniform.
5. Ensure the draft:
   - Sounds natural when read in an academic context
   - Matches the author's voice profile (Voice calibration section)
   - Uses precise, specific language with one name for each defined term (Pattern 11)
   - Maintains data integrity (numbers, statistics, findings)
   - Uses simple constructions (is/are/has) where appropriate
   - Avoids promotional or inflated language

### Pass 2: self-audit

6. Ask yourself: "What makes this draft still look AI-generated?" List any remaining tells briefly. Common survivors include:
   - Omitted comparison conditions or ambiguous pronouns that force readers to reconstruct meaning
   - A subject that does not naturally perform its verb, or wording that hides who judged or acted and on what basis (see Subject and verb compatibility)
   - Sentence lengths still too uniform (check the Pattern 34 criterion: in paragraphs of three or more sentences, do all sentences fall within a 5-word range?)
   - Sentence openings still repetitive (check: do three+ consecutive sentences start the same way?)
   - Vocabulary tells that slipped through (check Patterns 1, 7, 29 word lists)
   - "link" in any form, including in text that a coauthor edited (Pattern 19), and "suggest/indicate that ... may" (Pattern 17)
   - Over-repeated non-term phrases introduced during editing (check Pattern 36: has a single replacement phrase such as "excluded the null" or "carried the association" been repeated mechanically across paragraphs, while leaving study terms consistent per Pattern 11? Has one reporting verb been forced onto parallel clauses, or have verbs that the author varied been unified?)
   - Independent clauses chained with ", and", especially ", and this/it ..." (check Pattern 35: is the relation causal, contrastive, or a specification? Does any ", and" still join two independent clauses, including parallel facts that should be two sentences or joined with "while" / "whereas"? Does one subject carry three or more predicates, two predicates split by a citation block (", and with ..." after the references), or a gapped clause? Is a list nested inside a list without semicolons? Read every paragraph for these yourself; the checker lists only some of them.)
   - Broken connective chain (check Pattern 31 checklist)
7. Fix every issue found in the self-audit.

### Mandatory final checks

When you can run commands, start these checks by running the bundled checker once on the draft. It counts what is easy to miscount: the words in each sentence of every paragraph, em dashes, curly quotes, repeated sentence openers, sentences that may chain clauses with ", and", repeated phrases across paragraphs, repeated reporting verbs, and numbers that appear in the revision but not in the original.

```bash
python "${CLAUDE_SKILL_DIR}/scripts/humanizer_check.py" <<'HUMANIZER_EOF'
===ORIGINAL===
(the input text)
===REVISED===
(your draft)
HUMANIZER_EOF
```

The script is in the `scripts` folder next to this file. Use that path if the variable above is not set, and use `python3` if `python` is not available. For text that is already in files, pass the revised file as the argument and the original with `--original`.

Use the report as follows:
- Take its counts as the result of the em dash check and of the 5-word criterion in the rhythm check, then fix what it reports.
- Check each added number against the input. A number that the input spelled out as a word is fine.
- Read each candidate word in context. The list names candidates, and a legitimate use stays (see Preserve legitimate academic phrases).
- Read each sentence in the ", and" list (Pattern 35). Commas before the last item of a simple list are counted too, so many entries are fine. A paragraph that the checker does not list can still chain clauses; the checker does not replace reading. A clean report is not the end of the Pattern 35 read: read the first sentence of each paragraph and every sentence over 40 words yourself, because those are where stacked predicates hide.
- Scan the repeated-phrases list (Pattern 36). Ignore study constructs, variable names, and standard statistical notation (Pattern 11 requires repeating those consistently). If a non-term replacement phrase or idiom recurs mechanically across paragraphs, vary it with plain academic wording.
- Read each entry in the repeated-reporting-verbs list (Pattern 36, local form). Keep the repeat when the clauses rest on the same kind of evidence. Change a verb only when the input shows that the result was measured differently, and compare with the input: if your draft unified verbs that the author varied, restore the author's verbs.
- Run it at most twice: once on the draft and once after your fixes. Do not keep rewriting to clear the candidate list.
- Do not paste the report into your answer. Fold what you fixed into the summary of changes.

If the checker cannot run (no Python, no permission to run commands, or a chat without tools), do checks 8 to 13 by hand as written and continue. Do not ask the author to install anything.

8. Fidelity check: Compare the output with the input and any author-supplied sources. Every number, unit, statistic, date, named entity (trial, drug, cohort, instrument, author), and citation in the output must also appear in the input or in those sources, and every assertion must be grounded in the input. If anything is not, revert that span to the input's wording or replace it with a `[DATA NEEDED: ...]` placeholder. Do not rewrite around the problem.
9. Em dash check: Search your output for "—". If any remain, replace them. Zero em dashes allowed.
10. Paragraph cohesion check (Pattern 31): Re-read every paragraph top to bottom: (a) first sentence states the paragraph's claim; (b) every subsequent sentence is linked to the previous one by a connective or echoed key word; (c) paragraph-opening contrast/continuity markers survive where the argument needs them. If any link was broken, repair it. Choppy, disconnected prose is not acceptable humanized output.
11. Rhythm and readability check (Pattern 34): This check is mandatory. (a) Apply the Pattern 34 criterion to every paragraph of three or more sentences. If all sentences fall within a 5-word range of each other, restructure at least one supporting sentence (split a sentence that stacks conditions, combine related supporting sentences, or reposition clauses). Never merge a short claim sentence to do this. (b) Re-read for one-pass comprehension: no restructuring may hide an actor, comparison, or condition. Remove redundant summaries; preserve concrete interpretation, necessary qualifications, and approved author opinions.
12. Reader-expectation check (sentence structure): This check is mandatory and applies to the author's sentences as well as to your edits. Read every sentence once more and ask four questions. Fix only the sentences that fail; leave sentences that pass as they are. Examples are fictional.
    (a) Subject–verb distance: does the reader reach the main verb quickly? A long subject, such as a nominalization with stacked "of ... for ..." phrases or a subject followed by a parenthetical or a citation block, makes the reader wait. Shorten the subject and move the rest after the verb.
        Before: "The use of actigraphy-based sleep estimates for the assessment of insomnia severity in older adults living alone is needed."
        After: "Actigraphy-based sleep estimates are needed to assess insomnia severity in older adults living alone."
    (b) Topic and stress: does the sentence open with what the reader already knows (often a key word from the previous sentence) and end with the new or important point? If the finding sits in the middle and a minor qualifier ends the sentence, move the finding to the end.
        Before: "Sleep onset was later in the evening-light group, as recorded in the sleep diaries."
        After: "In the sleep diaries, sleep onset was later in the evening-light group."
    (c) Hidden actions: is the action buried in a noun ("the reduction of X by Y", "performed an evaluation of", "led to an improvement in")? Restore the verb and, where it is not obvious, the actor: "Y reduced X", "evaluated", "improved". Keep the passive voice in Methods when the actor is obvious (Pattern 34, voice rule). Exception: after a suggest-type verb, "the possible involvement of X in Y" is the author's preferred hedge (Pattern 17); do not turn it back into "that X may be involved in Y".
    (d) Separated pairs: are items that belong together far apart, as in "The risk ratios for men and women were 1.3 and 1.1, respectively"? Put each value next to its group: "The risk ratio was 1.3 among men and 1.1 among women."
    Guardrails: keep every number, citation, defined term, and the strength of each claim; do not create a new ", and" chain or stacked predicates while moving material (Pattern 35); keep the author's short claim sentences short (Voice calibration).
13. Evidence-status check (Pattern 37): For every sentence that cites prior work, say to yourself which status it has (established knowledge, a body of studies, one report, conflicting reports, mechanism) and check that the form shows it: no bare present-tense fact for a single study, no "studies have shown" for one citation, no flat statement of a hedged mechanism, the manuscript's own tested association written as a report. Where the input does not tell you the status, keep the author's form and flag it.
14. Present the humanized version.

## Output format

Provide:
1. The rewritten text
2. A brief summary of changes made, noting which patterns were applied and any rhythm restructuring performed
3. Fidelity check result: confirm that every number, statistic, named entity, and citation in the output appears in the input or in author-supplied sources, and name any span you reverted
4. A list of every `[DATA NEEDED: ...]` placeholder inserted, so the author can fill each one
5. If any: "Candidate data for the author (unverified, not inserted)", listing figures or references you recalled that might fill a placeholder or support a vague claim. The author must verify each one against the primary source before using it

---

## Full example

Before (AI-sounding):
> Heart failure represents a pivotal challenge in the evolving landscape of diabetes care, affecting more than one in five patients with type 2 diabetes aged over 65 years and underscoring the critical importance of addressing cardiovascular comorbidities. This groundbreaking study showcases the profound impact of empagliflozin, a pivotal therapeutic option that serves as a cornerstone of modern cardiovascular medicine: when added to standard of care in patients with type 2 diabetes and high cardiovascular risk, it reduced heart failure hospitalization and cardiovascular death.
>
> Studies have shown that SGLT2 inhibitors reduce cardiovascular events. Additionally, in the EMPA-REG OUTCOME trial, empagliflozin reduced the risk of hospitalization for heart failure or cardiovascular death by 34%—a remarkable finding—highlighting the cardioprotective effects of this intervention. The number needed to treat of 35 over 3 years to prevent one event underscores the crucial clinical value of this therapeutic approach.
>
> Despite challenges typical of large clinical trials, including a diagnosis of heart failure at baseline that relied solely on investigator report without measures of cardiac function or biomarkers, the trial's strategic design continues to provide valuable insights for the future outlook of heart failure management. With a benefit that was consistent in patients with and without heart failure at baseline, the future looks bright for patients with type 2 diabetes as these exciting findings continue to reshape clinical practice.

After (Humanized):
> Heart failure is highly prevalent in patients with diabetes, occurring in more than one in five patients with type 2 diabetes aged over 65 years. In patients with type 2 diabetes and high cardiovascular risk, empagliflozin reduced heart failure hospitalization and cardiovascular death when added to standard of care.
>
> In the EMPA-REG OUTCOME trial, empagliflozin reduced the risk of hospitalization for heart failure or cardiovascular death by 34%. The number needed to treat to prevent one event was 35 over 3 years.
>
> The diagnosis of heart failure at baseline was based solely on the report of investigators, with no measures of cardiac function or biomarkers recorded. Empagliflozin reduced heart failure hospitalization and cardiovascular death when added to standard care. The benefit was consistent in patients with and without heart failure at baseline.

Changes made:
- Eliminated all em dashes ("—") per Pattern 13
- Removed significance inflation ("pivotal challenge", "evolving landscape", "groundbreaking", "cornerstone")
- Removed promotional language ("profound impact", "remarkable finding", "exciting findings")
- Removed the unsupported vague attribution ("Studies have shown" with no citation) and let the specific trial result carry the claim (note: "Prior studies have shown that..." followed by citations would be preserved)
- Removed superficial -ing phrases ("underscoring", "highlighting")
- Removed copula avoidance ("serves as") in favor of "is"
- Removed AI vocabulary ("crucial", "pivotal") and ornamental intensifiers ("remarkable"). Note that the "Additionally" disappeared only because its whole sentence was rewritten; a single "Additionally" per paragraph is acceptable and would otherwise be kept (Pattern 7 exception)
- Removed formulaic challenges section ("Despite challenges... future outlook")
- Removed generic positive conclusion ("The future looks bright", "continue to reshape")
- Fixed grammar ("The number needed to treat of 35" → "was 35")
- Used simple sentence structures and specific data
- Split long sentences that stacked conditions (the baseline-diagnosis limitation now stands as its own long sentence, followed by two shorter ones)
- Fidelity check passed: every number, trial name, and statistic in the After appears in the Before, so no `[DATA NEEDED]` placeholders or candidate data were needed

---

## Reference

This skill is based on [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup, adapted for medical and academic writing contexts. The patterns documented there come from observations of thousands of instances of AI-generated text.

Medical paper examples are adapted from:

> Fitchett D, Inzucchi SE, Cannon CP, et al. Empagliflozin Reduced Mortality and Hospitalization for Heart Failure Across the Spectrum of Cardiovascular Risk in the EMPA-REG OUTCOME Trial. *Circulation*. 2019;139(11):1384-1395. doi:10.1161/CIRCULATIONAHA.118.037778

This article is published under CC-BY-4.0 license.
