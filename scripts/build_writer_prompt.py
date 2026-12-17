#!/usr/bin/env python3
"""
build_writer_prompt.py - build the step 3 writer prompt of rebuild mode.

The writer in step 3 must receive the writing rules word for word: in testing,
a condensed copy of the rules pushed the same ledger from 0/16 marked sentences
to 7/14. This script copies references/writing-rules.md unchanged, fills in the
input's word count (N) and the 105% cap, and adds the section name and the
ledger. The input text itself is never part of the prompt. Standard library only.

Usage:
    python build_writer_prompt.py ledger.md --section Methods --input input.txt [--fixed fixed.txt] -o writer_prompt.txt
    python build_writer_prompt.py ledger.md --section Results --words 424 -o writer_prompt.txt
    python build_writer_prompt.py --extract writer_reply.txt [--fixed fixed.txt] -o draft.txt

--fixed is the step 0 fixed text (sub-labels of a structured abstract, ethics,
consent, AI-use, funding, data availability statements), one block per
paragraph, blocks separated by a blank line. The ledger marks where each block
goes with [FIXED 1], [FIXED 2], ... in order. The writer does not write fixed
text, so its words are taken out of N and out of the cap: the finished section
(draft plus fixed text) then stays within 105% of the input. With --extract,
each marker is replaced by its block unchanged.

--extract takes the writer's reply and writes the text inside its ```text block
(or the whole reply if there is no such block).
"""

import argparse
from pathlib import Path
import re
import sys

RULES_FILE = Path(__file__).resolve().parent.parent / "references" / "writing-rules.md"
N_PLACEHOLDER = "N words (step 3 gives the writer this number)"
CAP_PLACEHOLDER = "1.05 N words"

# The prompt that the tested runs used (rebuild-mode step 3). Keep it as it is.
TEMPLATE = """Write the {section} section of a medical research paper in English from the claim ledger below.
Return only the finished text inside a ```text block (paragraphs separated by a blank line). Do not use tools.

Content is fixed: every claim with its exact hedge, comparison, condition, and relations; no new claim, interpretation,
evaluation, summary, or preview; paragraphs and claims in ledger order; numbers, citation tokens and defined terms exactly
as in the ledger.
{fixed_note}
{rules}
# Ledger
{ledger}
"""
FIXED_NOTE = """
The ledger marks fixed text as [FIXED 1], [FIXED 2], and so on. Copy each marker unchanged at its place (as its own
paragraph or sentence, as the ledger puts it). Do not write the fixed text yourself; it is put back afterwards.
"""
MARKER = re.compile(r"\[FIXED (\d+)\]")


def read(path):
    return Path(path).read_text(encoding="utf-8")


def emit(text, out):
    data = text.encode("utf-8")
    if out:
        Path(out).write_bytes(data)  # bytes: no newline translation on Windows
    else:
        sys.stdout.buffer.write(data)


def fixed_blocks(path):
    if not path:
        return []
    return [b.strip() for b in re.split(r"\n\s*\n", read(path)) if b.strip()]


def build(args):
    rules = read(RULES_FILE)
    if N_PLACEHOLDER not in rules or CAP_PLACEHOLDER not in rules:
        sys.exit(f"error: the Length rule in {RULES_FILE} no longer has the N placeholders")
    if args.words is not None:
        n = args.words
    elif args.input:
        n = len(read(args.input).split())
    else:
        sys.exit("error: give --input (the section before step 1) or --words N")
    blocks = fixed_blocks(args.fixed)
    ledger = read(args.ledger)
    if blocks:
        found = sorted({int(m) for m in MARKER.findall(ledger)})
        if found != list(range(1, len(blocks) + 1)):
            sys.exit(f"error: the ledger must mark [FIXED 1] to [FIXED {len(blocks)}] once each; found {found}")
    f_words = sum(len(b.split()) for b in blocks)
    total_cap = int(n * 1.05)
    n_w, cap_w = n - f_words, total_cap - f_words
    rules = rules.replace(N_PLACEHOLDER, f"{n_w} words").replace(CAP_PLACEHOLDER, f"{cap_w} words")
    prompt = TEMPLATE.format(section=args.section, rules=rules, ledger=ledger,
                             fixed_note=FIXED_NOTE if blocks else "")
    emit(prompt, args.output)
    print(f"N = {n} words, cap = {total_cap} words"
          + (f"; fixed text {f_words} words, so the writer gets N = {n_w}, cap = {cap_w}" if blocks else "")
          + f"; prompt = {len(prompt.split())} words" + (f" -> {args.output}" if args.output else ""),
          file=sys.stderr)


def extract(args):
    reply = read(args.extract)
    m = re.search(r"```text\s*(.*?)```", reply, re.S)
    if not m:
        print("note: no ```text block found; the whole reply was kept", file=sys.stderr)
    text = (m.group(1) if m else reply).strip()
    blocks = fixed_blocks(args.fixed)
    if blocks:
        found = [int(x) for x in MARKER.findall(text)]
        if sorted(found) != list(range(1, len(blocks) + 1)):
            sys.exit(f"error: the reply must keep [FIXED 1] to [FIXED {len(blocks)}] once each; found {found}")
        text = MARKER.sub(lambda mm: blocks[int(mm.group(1)) - 1], text)
    text += "\n"
    emit(text, args.output)
    print(f"draft = {len(text.split())} words" + (" (fixed text restored)" if blocks else "")
          + (f" -> {args.output}" if args.output else ""), file=sys.stderr)


def main():
    p = argparse.ArgumentParser(description="Build the rebuild-mode step 3 writer prompt, or extract the writer's draft.")
    p.add_argument("ledger", nargs="?", help="claim ledger file from step 2")
    p.add_argument("--section", help="section name, e.g. Abstract, Introduction, Methods, Results, Discussion")
    p.add_argument("--input", help="the input section (its word count is N in the Length rule)")
    p.add_argument("--words", type=int, help="N given directly instead of --input")
    p.add_argument("--fixed", help="step 0 fixed text, one block per paragraph; the ledger marks [FIXED n]")
    p.add_argument("--extract", metavar="REPLY", help="writer reply to extract the ```text block from")
    p.add_argument("-o", "--output", help="output file (default: standard output)")
    args = p.parse_args()
    if args.extract:
        extract(args)
    elif args.ledger and args.section:
        build(args)
    else:
        p.error("give a ledger file and --section, or --extract REPLY")


if __name__ == "__main__":
    main()
