<p align="center">
  <img src="./assets/banner.png" alt="humanizer_academic: Remove signs of AI writing from medical manuscripts" width="820">
</p>

# Humanizer Academic

A skill that removes signs of AI-generated writing from academic medical papers, making them sound more natural and professionally written.

The main instructions are in `SKILL.md`, with reusable examples in `references/reader-clarity.md` and a separate procedure for LLM-drafted sections in `references/rebuild-mode.md`. All are plain text, so you do not need Claude Code to use them. `scripts/humanizer_check.py` is an optional checker for agents that can run commands; the skill works without it.

## Usage

### In a browser (Claude, ChatGPT, or anything that takes an attachment)

1. Download [`SKILL.md`](SKILL.md) and [`references/reader-clarity.md`](references/reader-clarity.md) from this repository. Add [`references/rebuild-mode.md`](references/rebuild-mode.md) if you want rebuild mode (see below).
2. Upload the files to the chat along with the text you want to edit.
3. Ask: `Apply this skill to the following manuscript text: [your text]`

That is all. No installation.

You do not need the checker script in a browser chat; the skill does the same checks by hand. If your chat can run code, you can also upload [`scripts/humanizer_check.py`](scripts/humanizer_check.py), and the skill will run it on its draft.

### In Claude Code

Clone into your skills directory:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/matsuikentaro1/humanizer_academic.git ~/.claude/skills/humanizer_academic
```

Or, from a downloaded copy of the repository:

```bash
mkdir -p ~/.claude/skills/humanizer_academic/references ~/.claude/skills/humanizer_academic/scripts
cp SKILL.md ~/.claude/skills/humanizer_academic/
cp references/reader-clarity.md references/rebuild-mode.md ~/.claude/skills/humanizer_academic/references/
cp scripts/humanizer_check.py ~/.claude/skills/humanizer_academic/scripts/
```

#### Optional checker

Language models miscount words and tend to grade their own drafts generously. When Python is available, the skill runs `scripts/humanizer_check.py` once on its draft before the final checks. The script uses only the standard library and reports:

- the number of words in each sentence, paragraph by paragraph, and the paragraphs that fail the Pattern 34 rhythm criterion
- em dashes and curly quotes
- three consecutive sentences with the same first word, and "Additionally" used more than once in a paragraph
- sentences that may chain clauses with ", and" (Pattern 35): ", and" followed by a verb, long sentences with three or more "and", gapped clauses, and "between X and A and B"
- 3- to 4-word phrases repeated four or more times across multiple paragraphs (Pattern 36), listed as candidates to judge in context (ignoring study terms and statistical notation)
- a reporting verb ("reported", "showed", "found", ...) used twice in one sentence or in three consecutive sentences (Pattern 36, local form), listed as candidates; the repeat is fine when the results rest on the same kind of evidence
- numbers that appear in the revision but not in the original
- words named in the patterns, listed as candidates to read in context

It gives no score, and a candidate word is not a violation. If Python is missing, the skill does the same checks by hand. You can also run it yourself:

```bash
python scripts/humanizer_check.py revised.txt --original original.txt
```

The skill loads itself when it is relevant, so you can simply ask:

```
Please humanize this academic text: [your text]
```

## Overview

Based on [Wikipedia's "Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) guide, adapted for medical and scientific literature. Examples are derived from the EMPA-REG OUTCOME trial publications and from the author's (K. Matsui) observations during academic manuscript editing.

### Key Insight from Wikipedia

> "LLMs use statistical algorithms to guess what should come next. The result tends toward the most statistically likely result that applies to the widest variety of cases."

## 37 Patterns Detected (with Before/After Examples)

### Content Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 1 | **Significance inflation** | "represents a pivotal challenge in the evolving landscape" | "is highly prevalent in patients with diabetes" |
| 2 | **Notability claims** | "landmark trial, led by renowned investigators" | "A total of 7020 patients..." |
| 3 | **Superficial -ing analyses** | "highlighting the cardioprotective effects" | Report data without interpretation |
| 4 | **Promotional language** | "groundbreaking study showcases the profound impact" | "empagliflozin reduced heart failure hospitalization" |
| 5 | **Vague attributions** | "Studies have shown... Experts argue..." | "In the EMPA-REG OUTCOME trial..." |
| 6 | **Formulaic challenges** | "Despite challenges... future outlook" | State specific limitations |

### Language Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 7 | **AI vocabulary** | "pivotal... landscape... crucial" | Remove or replace with simple words (note: "Additionally" is allowed once per paragraph) |
| 8 | **Copula avoidance** | "serves as... standing as... representing" | "is" |
| 9 | **Negative parallelisms** | "Not only X but also Y" | "X and Y" |
| 10 | **Rule of three** | "efficacy, safety, and tolerability" | Use natural number of items |
| 11 | **Elegant variation of defined terms** | "Sleep quality... sleep health... sleep disturbance" for one variable | One name for each defined term (exposure, outcome, scale, group, statistic). Wording that a reader could not take for a different thing stays free: no decorative rotation, no forced uniformity |
| 12 | **False ranges** | "from renal function to cardiac outcomes" | List benefits directly |

### Style Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 13 | **Em dash elimination** | "benefits—a 35% reduction—appeared early—" | Use commas, parentheses, or periods. Every em dash is replaced, including natural-looking ones |
| 14 | **Title Case Headings** | "Statistical Analysis And Primary Endpoints" | "Statistical analysis and primary endpoints" |
| 15 | **Curly quotes** | “clinically significant” | "clinically significant" |

### Filler and Hedging

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 16 | **Filler phrases** | "In order to", "Due to the fact that" | "To", "Because" |
| 17 | **Redundant multi-layered hedging** | "may suggest... have the potential to confer"; "suggesting that X may be involved in Y" | "suggest a possible reduction in..."; "suggesting the possible involvement of X in Y" (one hedge) |
| 18 | **Generic conclusions** | "The future looks bright" | Specific findings and implications |

### LLM-Specific Word Choice Patterns (v1.1.0)

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 19 | **No "link" in any form → "associated with"** | "has been linked to shorter sleep duration"; "the link between" | "has been reported to be associated with"; "the association between" |
| 20 | **"Beyond" → "In addition to"** | "Beyond the association with..." | "In addition to the association with..." |
| 21 | **"via" → "through"** | "obtained via the online form" | "obtained through an online form" |
| 22 | **Insufficient hedging** | "may reduce the risk of..." | "may help reduce the risk of..." |
| 23 | **Artificially condensed expressions** | "fatigue–sleepiness cycle", "mutual reinforcement" | "cycle of fatigue and sleepiness", "a self-reinforcing cycle, with each behavior possibly exacerbating the other" |
| 24 | **"where" as a non-locative connector** | "...at the most intensive level, where almost daily use was..." | "...at the most intensive level, with almost daily use..." |
| 25 | **"yield" as a result verb** | "did not yield stable estimates" | "failed to produce stable estimates" |
| 26 | **Minor word-choice refinements** | "interpretations remain speculative", "speculative given the small sizes" | "interpretations are still speculative", "speculative due to the small sizes" |

### Cohesion and Connective Patterns (v1.1.4–1.3.0)

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 27 | **Preserve logical discourse markers** + vary by relation (do NOT over-trim) | (aggressive removal of "Although / Whereas / Thus / Based on these results") | Keep connectives that make the logic explicit; vary them by relation (result / contrast / concession) only to avoid mechanical repetition, never for decoration |
| 28 | **Re-contextualize over-condensed semantic links** | "unmet needs to discuss their difficulties" | "unmet needs when it comes to discussing their difficulties" |
| 29 | **Ornamental -ly intensifier adverbs** | "markedly reduced", "critically important", "remarkably consistent" | Remove decorative intensifiers; keep functional ones ("slightly", "consistently", "approximately") |
| 30 | **Connective-preserving edits** (never bare-delete a transition) | "X reduced death. The benefit appeared within months." (choppy) | "X also reduced death. This benefit appeared within months." (a connective plus an echoed noun, not a default ", and this") |
| 31 | **Paragraph cohesion** (old-to-new flow + paragraph-opening markers) | Disconnected sentences after editing | Mandatory final check: each sentence links to the previous one; contrast/continuity openers (However / On the other hand / Overall / Taken together) survive |
| 32 | **Paraphrastic repetition** | "X is associated with Y. In other words, X may contribute to Y. That is, X plays a role in Y." | State each claim once; keep the most specific version |
| 33 | **Content-free evaluation and empty preview sentences** (extended in v2.8) | "This is a noteworthy finding." "Interpreting X requires careful consideration of Y." | Delete standalone verdicts and empty throat-clearing previews; state the concrete reason or let the next sentence carry the point directly |

### Sentence Rhythm and Reader Clarity (v2.3)

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 34 | **Sentence rhythm & burstiness, in the service of clarity** | Uniform 18-22 word sentences; stacked conditions and unclear comparisons | Vary sentence lengths and openings in every paragraph by splitting stacked sentences and combining related supporting sentences; keep short claim sentences short |
| 35 | **Independent clauses chained with ", and"** (v2.6; stacked predicates, nested lists, and "between X and A and B" added in v2.7; predicates split by citation blocks added in v2.7.1) | "...for DACS, and this was most prominent for MorningHarbor." "...may be disproportionate to its frequency, and it warrants attention." | Name the relation: "...for DACS, most prominently for MorningHarbor." "...it warrants attention because its impact may be disproportionate to its frequency." Parallel facts become two sentences or are joined with "while" / "whereas"; ", and" no longer joins independent clauses (v3.0) |
| 36 | **Over-repeated non-term phrases** (v2.8; local form v2.9) | Repeating "excluded the null" or "carried the association" across multiple paragraphs to avoid standard terms; forcing one reporting verb onto parallel clauses ("showed ... showed ...") | Keep defined terms fixed (Pattern 11), but vary over-repeated non-term replacement phrases with plain academic wording. Choose each reporting verb from what the study measured, and never unify verbs the author varied |
| 37 | **Flattened evidence status** (v3.0) | "Long commuting shortens sleep [23]." (one study) "Studies have shown that ..." (one citation) | Write each cited claim in the form its evidence supports: established knowledge as plain fact, a body of studies with "several studies have reported", one report in the past tense ("A study of Japanese workers found ..."), conflicting reports set against each other, mechanisms with "may" |

> **Reader clarity comes first.** Preserve actors, comparisons, conditions, and logical relationships. Shorten by removing low-priority or repetitive sentences rather than compressing essential meaning. Burstiness is still required in every paragraph (mandatory rhythm check), but it is obtained only through edits that keep meaning explicit, and never by merging the author's short claim sentences. See the [eight diagnostic examples](references/reader-clarity.md).

### Preserved Academic Writing (do NOT flag as AI)

The skill explicitly **preserves** standard academic writing that was previously over-corrected:

- Transitional phrases: "Notably,", "Furthermore,", "In contrast,", etc.
- Logical discourse markers: "Although", "Whereas", "Thus", "Based on these results", "As expected", etc. (Pattern 27)
- Functional -ly adverbs: "slightly", "consistently", "modestly", "approximately" (Pattern 29)
- Interrogative sentence openers: "Who selects into...", "What predicts...", etc.
- "Additionally" up to once per paragraph (Pattern 7 exception)
- Attribution phrases with citations: "Prior studies have shown that...", "Evidence suggests that...", etc.

These are only flagged when used in excessive clusters or without supporting citations/data.

## Rebuild Mode (v3.0)

The 37 patterns edit sentences in place. That is the right tool for text the author wrote. For an Introduction or a Discussion that an LLM drafted from scratch, in-place editing changes the wording but keeps the content and arrangement the LLM chose, and in our tests against a current commercial detector it did not change the verdict. Rebuild mode is a separate, opt-in procedure for that case ([`references/rebuild-mode.md`](references/rebuild-mode.md)):

1. List what must not change (numbers, citations, abbreviations, proper names).
2. Delete redundant content by class (restatements, including later repeats of the study's own results, announcements, uncited speculation beyond one explanation, summary one-liners) and record every deletion.
3. Reduce what remains to a claim ledger written in keywords, not in the input's phrases.
4. Have the section written again from the ledger by a writer that never sees the original, preferably a model of another family.
5. Check numbers, citations, coverage, and the share of wording that the draft still shares with the input (the bundled checker prints it), then report every change to the author.

It is never the default: the skill uses it only when the author asks and accepts deletions, and never for Methods, Results, or text the author wrote. In one-run tests of the frozen procedure (no detector feedback, no second attempt) on 13 LLM-written sections, 10 were judged human by the detector: 9 of 11 Discussions and 1 of 2 Introductions. The writer in step 4 was a Gemini model. The result depends on the text and on the writer model, and the procedure does not promise a detector verdict. The reference file states the evidence and its limits.

## Full Example

**Before (AI-sounding):**
> Heart failure represents a pivotal challenge in the evolving landscape of diabetes care, underscoring the critical importance of addressing cardiovascular comorbidities. This groundbreaking study showcases the profound impact of empagliflozin. Additionally, empagliflozin reduced the risk of hospitalization for heart failure or cardiovascular death by 34%—a remarkable finding—highlighting the cardioprotective effects of this intervention. The future looks bright for patients with type 2 diabetes.

**After (Humanized):**
> Heart failure is highly prevalent in patients with diabetes, occurring in more than one in five patients with type 2 diabetes aged over 65 years. In the EMPA-REG OUTCOME trial, empagliflozin reduced the risk of hospitalization for heart failure or cardiovascular death by 34%. The benefit was consistent in patients with and without heart failure at baseline.

## References

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) - Primary source for AI writing patterns
- [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup) - Maintaining organization

### Examples Source

Medical paper examples (Patterns 1–18) are adapted from:

> Fitchett D, Inzucchi SE, Cannon CP, et al. Empagliflozin Reduced Mortality and Hospitalization for Heart Failure Across the Spectrum of Cardiovascular Risk in the EMPA-REG OUTCOME Trial. *Circulation*. 2019;139(11):1384-1395. doi:10.1161/CIRCULATIONAHA.118.037778

This article is published under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) license.

Examples for Patterns 19–31 are based on the author's (K. Matsui) observations during academic manuscript editing in sleep medicine research.

The AI-vocabulary patterns (Pattern 7) draw on the following papers that quantified words and phrases with increased or decreased frequency in post-ChatGPT medical and scientific writing:

> Matsui K. Delving Into PubMed Records: How AI-Influenced Vocabulary has Transformed Medical Writing since ChatGPT. *Perspect Med Educ*. 2025;14(1):882-890. doi:[10.5334/pme.1929](https://doi.org/10.5334/pme.1929)

> Bao T, Zhao Y, Mao J, et al. Examining linguistic shifts in academic writing before and after the launch of ChatGPT: a study on preprint papers. *Scientometrics*. 2025;130:3597-3627. doi:[10.1007/s11192-025-05341-y](https://doi.org/10.1007/s11192-025-05341-y)

> Galpin R, Anderson B, Juzek TS. Exploring the Structure of AI-Induced Language Change in Scientific English. *Int FLAIRS Conf Proc*. 2025;38. doi:[10.32473/flairs.38.1.138958](https://doi.org/10.32473/flairs.38.1.138958)

## Related Work by the Author

> Matsui K. Delving Into PubMed Records: How AI-Influenced Vocabulary has Transformed Medical Writing since ChatGPT. *Perspect Med Educ*. 2025 Dec 2;14(1):882-890. doi:[10.5334/pme.1929](https://doi.org/10.5334/pme.1929)

This is a paper I wrote. Using PubMed records, I measured how frequently LLMs such as ChatGPT tend to overuse certain words in medical writing. Take a look if you're curious!

![Figure 1 from Matsui 2025 — AI-influenced vocabulary trends in PubMed](2025_Matsui_Delving_into_PubMed_Records_Fig1.png)

*The image above is Figure 1 from the paper cited above, reproduced under the [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.*

## Releasing a New Version

When you change the version, update all of the following in the same commit:

1. `version:` in the front matter of `SKILL.md`.
2. An entry at the top of the Version History below. If you added or retired a pattern, also update the pattern tables and the "37 Patterns" heading in this README.
3. The banner. Edit the version pill (and the pattern-count pill if the count changed) in `assets/banner-src/banner.html`, then run `python assets/banner-src/render.py` (requires Playwright with Chromium) to regenerate `assets/banner.png`. Open the PNG and check it before committing; the banner is not generated automatically and otherwise keeps showing the old version.
4. Your installed copy (`~/.claude/skills/humanizer_academic/`), using the copy commands under [In Claude Code](#in-claude-code).

## Version History

- **3.0.1** - In an Introduction, sentence-initial "However" is kept for the one turn the section is built on, usually the gap (Pattern 31 and rebuild-mode rule 17). Other oppositions are written with a fronted "Although" clause, "whereas" or "but" inside the sentence, a mid-sentence "however", or "In contrast" for two named things. Experienced epidemiologists used it at most once in 10 of 11 Introductions, and rebuilt Introductions used it about twice as often. A sentence-opening "Of note," or "Notably," is the author's emphasis marker: rebuild mode no longer deletes it as padding, records it in the ledger, and keeps it at most once per section. These rules were added after the one-shot tests.
- **3.0.0** - Major update. Added rebuild mode (`references/rebuild-mode.md`), an opt-in procedure for an Introduction or Discussion that an LLM drafted from scratch: deletion by class, a claim ledger in keywords, rewriting from the ledger by a writer that does not see the original (preferably another model family), checks, and a change report. It was developed against a current commercial detector, and the reference file reports the evidence and its limits, including one-run tests of the frozen procedure (12 of 12 held-out sections of real manuscripts judged human or mixed, within 105% of the input length). The checker now prints the share of four-word sequences that a revision shares with the original (rebuild mode, check 1a). Pattern 35 no longer allows ", and" between parallel independent facts: write two sentences, or join facts that are set side by side with "while" or "whereas". Removed detector-score claims that came from older local detectors (Pattern 34, Pattern 29 interaction, and the 2.0.0 entry below); those rules stay as readability rules. Added Pattern 37 (flattened evidence status): an LLM writes every cited claim as an established fact, while experienced human authors state established knowledge plainly, introduce a body of studies with "several studies have reported", a single study in the past tense ("A study of ... found"), conflicting reports against each other, and mechanisms with "may"; the association a manuscript tests is always reported. Pattern 31 now records that human authors open about a third of their sentences with a connective (LLM about 6%), and Pattern 36 no longer applies to long noun phrases repeated in full. Rebuild-mode rules 17, 18, and 25 follow these findings ("In addition" once per paragraph; the reporting form chosen from the evidence status, and a neutral reporting form when the status is not recorded). Rebuild-mode writing rules now keep the output within 105% of the input and build longer sentences the way human authors do (predicates of one subject joined, fronted clauses) instead of one claim per sentence, and the writer cites a source again when a later sentence returns to it. Step 1 deletes later repeats of the study's own results without asking the author (a paragraph opening that restates the opening summary, a closing paragraph that restates the main results), as long as the repeat adds no number, comparison, condition, hedge, or citation; the first statement of each result stays protected, and the change report lists these deletions so that the author can restore them. Rule 21 and the step 1 rule on repeats changed after the 12-section test. Source: a comparison of 22 Introduction and Discussion sections by experienced epidemiologists (CC BY, published before November 2022) with LLM versions written from the same content, and 466 sentences about prior literature coded by evidence status.
- **2.11.0** - Pattern 19 now bans "link" in any form, as the verb ("linked to", "link X to Y", "linking") and as the noun ("the link between"). Earlier findings become "have been reported to be associated with", the study's own results "were associated with", and the noun "the association between". "Can lead to" is kept only for consequences that the cited evidence states as causal, and data linkage still becomes "merged". The rule applies to tracked changes from coauthors and editors: if a change replaces "reported to be associated with" with "linked to", that part is not accepted. Pattern 17 gained the author's form after a suggest-type verb: "suggesting that X may be involved in Y" carries two hedges and becomes "suggesting the possible involvement of X in Y", with guardrails against stacked "of" phrases and hidden conditions. Final check 12(c) no longer turns this noun phrase back into a clause, and the Voice calibration profile and the Pattern 17, Pattern 23, and subject-verb examples were brought in line. `scripts/humanizer_check.py` lists every form of "link" and "suggest/indicate that ... may" as candidates. No pattern was added or retired.
- **2.10.0** - Added mandatory final check 12, a reader-expectation check on sentence structure. It asks four questions of every sentence, including the author's own: does the reader reach the main verb quickly (subject–verb distance), does the sentence open with known information and end with the new point (topic and stress positions), is an action buried in a noun (nominalization), and are paired items separated ("..., respectively"). It was added as an audit step rather than as a new pattern, so that the skill does not grow and the check is applied once over the finished text. No pattern was added or retired.

- **2.9.0** - Narrowed Pattern 11 and extended Pattern 36, so that the two patterns share one test: would a reader take the alternative wording for a different entity, variable, group, or statistical quantity? Pattern 11 now fixes only defined terms (exposures, outcomes, scales, named groups, statistical quantities, and words that differ in technical meaning such as "association" and "correlation"). Wording that passes the test is free, and the pattern warns against both decorative rotation and forced uniformity; the earlier rule ("same construct = same term" for every noun) could itself produce mechanical repetition. The unsupported "repetition-penalty code" explanation was removed, and a Before/After for a drifting defined term was added. Pattern 36 gained a local form: one reporting verb forced onto parallel clauses ("showed ... showed ..."). The rule is to choose each verb from what the study measured ("reported" for self-report, "had" or "showed" for a measured result), with guardrails against unifying verbs the author varied, varying a verb only to differ, and guessing the measurement method. `scripts/humanizer_check.py` now lists a reporting verb used twice in one sentence or in three consecutive sentences as a candidate to read in context.
- **2.8.1** - Fixed the Pattern 36 After example and rule so varying repeated phrases preserves statistical meaning: "did not exclude the null" is no longer rewritten as a claim of absence ("sleep duration did not", "not in group B"), which also avoids implying a between-group difference without a direct comparison.
- **2.8.0** - Added Pattern 36 (over-repeated non-term phrases) to catch replacement over-concentration: when avoiding AI vocabulary or standard phrases such as "statistically significant" or "mediated", models often lock onto a single replacement phrase (such as "excluded the null" or "carried the association") and repeat it mechanically across paragraphs. Pattern 36 explicitly preserves Pattern 11 (study constructs and technical terms stay consistent). Extended Pattern 33 to also cover empty preview / throat-clearing sentences ("Interpreting X requires careful consideration of Y.", "These findings bear on how X is assessed."), aligning with Example 6 in `references/reader-clarity.md`. Added a repeated-phrases section to `scripts/humanizer_check.py` that lists 3- to 4-word phrases appearing four or more times across multiple paragraphs as candidates to read in context (excluding stopword-only spans, citation/statistic blocks, and dangling function-word edges).
- **2.7.1** - Pattern 35 now names the form that stacked predicates usually take in Introduction and Discussion: two predicates on one subject split by a block of citations ("X has been associated with A (refs), and with B (refs); Y has likewise ..."), with a fictional Before/After. The checker lists a sentence in which ", and" plus a preposition (with, to, in, among, ...) resumes right after a parenthesized or bracketed citation or statistic. The v2.7.0 checker missed this form because ", and with" is not followed by a verb. The skill now also says that a clean checker report does not end the Pattern 35 read: the first sentence of each paragraph and every sentence over 40 words are read by hand.
- **2.7.0** - Extended Pattern 35 to three constructions that v2.6 left untargeted: one subject carrying three or more predicates, or two predicates separated by statistics, including gapped clauses such as ", and greater in A than in B" (split where the subject or comparison changes and restate the subject); lists nested inside lists (separate the outer items with semicolons); and "between X and A and B" (name the second side as one unit). These constructions are common in Results sentences and come from authors' drafts as well as from model edits. After shortening text to meet a word limit, the skill now rereads each shortened sentence for these constructions and for pronouns introduced to save words (Shortening order step 5 in reader-clarity.md). The checker now lists sentences in which ", and" is followed by a verb, long sentences with three or more "and", gapped clauses, and "between X and A and B", as candidates to read. On a 33-paragraph manuscript it listed 18 paragraphs before revision and 3 after; the skill still reads every paragraph, because the checker does not catch every chain.
- **2.6.0** - Added Pattern 35 (independent clauses chained with ", and", especially ", and this/it ..."). Before joining two clauses with ", and", the skill now names their relation and writes it out: "because" for cause, "whereas" for contrast, a phrase such as "most prominently for X" for the degree of the same finding, or a semicolon for closely related facts. ", and" stays for genuinely parallel facts, at most once per paragraph as a joining device. The examples had been teaching the construction: the Afters of Patterns 29, 30, 33, and 34 joined clauses with ", and", and Pattern 30 offered ", and this benefit ..." as the right fix. They now use semicolons, echoed nouns, and prepositional openers. Pattern 3 says not to fill a deleted -ing tail with ", and this ...", and Pattern 34 no longer accepts ", and" as a way to combine sentences for rhythm. The checker lists ", and this/it/these" as a Pattern 35 candidate.
- **2.5.1** - Added a "Subject and verb compatibility" check. Its main target is anthropomorphism: a report, figure, section, or analysis written as if it made a human judgment ("This single course cannot exclude..."). Verbs of display and evidence (show, indicate, suggest) stay with non-human subjects, while verbs of judgment and decision (determine, decide, exclude) go back to the authors. The skill now asks whether the subject naturally performs the action of its verb and whether the reader can tell who judged or acted and on what basis. Conventional constructions such as "Figure 1 shows..." and "These findings suggest..." are preserved, and inanimate subjects are not mechanically replaced with "we"; Methods sections keep the passive voice. The check is part of the Pass 2 self-audit.
- **2.5.0** - The instructions now follow their own rules. A model copies the style of its prompt as well as the content, so `SKILL.md` no longer uses em dashes in its own prose (31 removed; the character remains only where Pattern 13 has to show it), bold text, capitalized emphasis such as "NOT", Title Case headings, or "Key principle" labels. The rules themselves are unchanged. Added `scripts/humanizer_check.py`, an optional standard-library checker that counts words per sentence for the Pattern 34 criterion, finds em dashes, curly quotes and repeated openers, and lists numbers that appear in the revision but not in the original. It reports candidates without a score, and the skill falls back to the manual checks when Python is unavailable.
- **2.4.0** - Keep model-recalled figures and citations out of the rewritten text. "Be specific" now uses only data from the manuscript or author-supplied sources; the `[verify: ...]` in-text insertion is removed. A new mandatory fidelity check confirms that every number, statistic, named entity, and citation in the output appears in the input, reverting any span that does not. Recalled candidates are listed separately in the output as unverified and not inserted (thanks to @kaicot for issue #5).
- **2.3.0** - Restore burstiness as a required step (Pattern 34 and the mandatory rhythm check) while keeping the v2.2 reader-clarity priority and the v2.1.1 rule that short claim sentences stay short. Rhythm variation now comes from splitting sentences that stack conditions, combining related supporting sentences, and varying openings. "Be specific" now replaces vague claims with real data, marks facts drawn from model knowledge with `[verify: ...]`, and uses `[DATA NEEDED: ...]` placeholders instead of inventing specifics. Pattern 13 keeps the zero-em-dash rule with a calmer tone (thanks to @kaicot for PR #3 and #4). Example Befores now contain every fact in their Afters, so the examples demonstrate style edits without adding facts; the Pattern 34 word counts, the rhythm criterion, and a wrong cross-reference were also corrected.
- **2.2.0** - Prioritize reader clarity over compressed prose and forced rhythm variation. Add eight reusable examples, sentence-level deletion guidance, abstract consistency checks, and protection for approved author opinions and intentional section spacing. Include the new reference file when installing or using the skill in a chat.
- **2.1.1** - Voice Calibration and Pattern 34: keep the author's short sentences that state a claim outright ("The largest difference was cost."). They are no longer merged into neighboring sentences to satisfy the rhythm check, because merging buries and softens the claim.
- **2.1.0** - Slimmed SKILL.md description to fit the 1024-character limit enforced by `claude install-skill`. No changes to patterns or skill behavior.
- **2.0.0** - Major update. Added Pattern 34 (Sentence rhythm & burstiness). Added Voice Calibration section with author reference profile. Upgraded Process to two-pass draft-audit loop with mandatory rhythm check. Strengthened Pattern 11 to explicitly require term consistency (same construct = same term throughout). Documented the interaction between Pattern 29 and Pattern 34: after removing an ornamental adverb, re-check the paragraph's rhythm.
- **1.4.0** - Added Pattern 32 (Paraphrastic repetition: detect and remove same-claim restatements joined by "In other words" / "That is" / "Essentially") and Pattern 33 (Content-free evaluation sentences: remove standalone verdicts like "This is a noteworthy finding" that add no data or mechanism). Extended Pattern 7 vocabulary with "comprehensive" (abstract use only), "holistic", and "multifaceted".
- **1.3.1** - Extended Pattern 27 to vary connectives by logical relation (result / addition / contrast / concession / reason / sequence groups) to avoid mechanical repetition, with a guardrail against decorative connective-sprinkling (this is NOT an exception to Pattern 11).
- **1.3.0** - Added Pattern 29 (Ornamental -ly intensifier adverbs: remove decorative "markedly/critically/remarkably" while keeping functional adverbs such as "slightly/consistently/approximately"), Pattern 30 (Connective-preserving edits: never bare-delete a transition — replace or restructure to avoid choppy asyndeton), and Pattern 31 (Paragraph cohesion: a mandatory final check for old-to-new flow and surviving paragraph-opening markers). Relaxed Pattern 7 so "Additionally" is allowed once per paragraph (only excessive use is flagged).
- **1.2.x** - Reworked Pattern 26 into "Minor word-choice refinements" (remain → be-verb, given → due to); added Pattern 27 (Preserve logical discourse markers), Pattern 28 (Re-contextualize over-condensed semantic links), and context-dependent handling of "linked/associated" (Pattern 19). (The earlier "Underused Classical Academic Terms" pattern was retired during this restructuring; its vocabulary is now covered by Pattern 7 and the cited author papers.)
- **1.1.3** - Added patterns 24 ("where" as a non-locative connector) and 25 ("yield" as a result verb); added author paper reference and Fig.1 to README
- **1.1.2** - Pattern 13: Em dash rule upgraded to zero-tolerance elimination (no exceptions, mandatory final check step)
- **1.1.1** - Merged compressed noun-dash phrases and vague abstractions into single "Artificially condensed expressions" pattern (23)
- **1.1.0** - Added LLM-specific word choice patterns (19-23), preserved legitimate academic phrases, fixed hedging guidance consistency
- **1.0.0** - Initial release adapted for academic medical writing

## Contributors

- [@kaicot](https://github.com/kaicot): found that the short-sentence rule still referred to a removed rhythm check ([#3](https://github.com/matsuikentaro1/humanizer_academic/pull/3)), found the broken Pattern 15 example, and proposed the data-sourcing rule for "Be specific", the calmer Pattern 13 wording, and the note on illustrative examples ([#4](https://github.com/matsuikentaro1/humanizer_academic/pull/4)). These were adopted in v2.3.0. Also proposed the fidelity check that keeps model-recalled data out of the rewritten text ([#5](https://github.com/matsuikentaro1/humanizer_academic/issues/5)), adopted in v2.4.0.

## License

MIT

Based on [blader/humanizer](https://github.com/blader/humanizer).
