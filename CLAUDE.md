# Instructions for Claude: adding a problem to APSDS Practice

This repo is a static practice site for a beginner Python club. Read this file first, then add the problem exactly as described. (README.md has the full docs.)

## Before doing anything
1. **Read the whole folder structure first** (`find` / list recursively, then read `README.md`, `serve.py` and `tools/build_manifest.py`). Do not guess a layout. Past mistake: a solution was saved in a loose, made-up folder, so the site never showed it.
2. Look at one existing exercise in `exercises/*/*/` and copy its style (description wording, test case style).

## Where the problem goes
```
exercises/
  YYYY-MM-DD/              <- the meeting date. Ask the user if unsure; if they say "today", use today's date.
    Problem Name/          <- folder name = title shown on the site
      description.txt
      solution.py
      testcase.py
```
- Date folder must be ISO `YYYY-MM-DD` (e.g. `2026-11-03`), never `11/3/2026` (slashes aren't allowed in folder names, and the format has to sort).
- Do NOT create anything outside `exercises/`. No loose `.py` / `.cpp` files, no `paint.in`, no extra folders.
- If the date folder already exists, add the new problem folder inside it.

## Language and audience
- **Python only**, never C++ or other languages, even if the source (e.g. USACO) is usually done in C++.
- The audience is beginners who **have not learned input yet**. So:
  - Never use `input()`, `sys.stdin`, `open(...)`, `paint.in` / `paint.out`.
  - The inputs come from the **header**: grey, read-only Python lines (`a = 7`, `n = 10`, `nums = [1, 2, 3]`) shown above the student's code. The student writes code below it and `print()`s the answer.
- Keep solutions simple (variables, `if`, loops, `min`/`max`, lists). Avoid fancy tricks.

## The three files
**testcase.py** generates the header as a string of Python source:
```python
NUM_CASES = 10      # optional, default 10
TIME_LIMIT = 5      # optional, seconds per case

def generate(case, rng):          # case = 1..NUM_CASES, rng = random.Random (use it, not `random`)
    a = rng.randint(1, 10)
    return f"a = {a}"             # may contain several lines, "\n"-separated
```
- Start with fixed edge cases (the sample first, then boundaries), random cases afterwards, big ones last.
- Respect the constraints written in the description.

**solution.py** is the reference *body*: it uses the header's variables and `print()`s the answer. No expected outputs are stored anywhere. It is run as `header + solution` and compared line by line with the student's `header + code`.

**description.txt** is an HTML fragment (no `<html>`/`<body>`, no title; the folder name is the title):
```html
<p>Story / problem statement.</p>
<h3>Given (in the grey header)</h3>
<p><code>x</code>: what the variable is, with its range</p>
<h3>Task</h3>
<p><code>print()</code> what to print.</p>
<h3>Sample</h3>
<div class="samples">
  <div><strong>Header</strong><pre>x = 5</pre></div>
  <div><strong>Output</strong><pre>Mildred</pre></div>
</div>
<p class="muted small">Explanation of the sample, hints, and the source if it's from USACO.</p>
```
- Describe the variables the header provides, and say to `print()` instead of talking about input/output files.
- If the problem comes from USACO/another site, adapt it (remove file I/O wording) and mention the source in the small muted line.
- Fetch the original problem page first so the details (story, ranges, sample) are correct, and keep the story, constraints and sample faithful to it. Only the file I/O wording changes (header variables + `print()` instead).
- **Do not paste the original statement word for word.** The problem text is copyrighted and Claude can't reproduce it verbatim, even when the user asks (WebFetch also refuses). Write a close adaptation in your own words, and put a clickable link to the original in the muted source line (`<a href="..." target="_blank" rel="noopener">`) so students can read the real statement. If the user insists on exact wording, tell them they can paste it into `description.txt` themselves.
- If the details can't be fetched, tell the user the statement was written from memory.

## After writing the files
1. Run `python tools/build_manifest.py` from the repo root (`serve.py` also does this on start). It rewrites `exercises/manifest.json`, which is what builds the site menu. Confirm the output counts the new exercise and prints no "skipping ... missing" warning.
2. **Verify the solution**: run it against every header from `generate()` and, where possible, compare with an independent brute-force check. Report the result.
3. Don't leave stray files (compiled binaries, `.out` files, scratch scripts). Do scratch work in a temp location, not in the repo. Deleting files in the user's folder is blocked by default; if you do make a mess, move it into `_to_delete/` and tell the user.
4. Do not run `commit.bat` or `git push`; the user does that. Tell them the new path and that `python serve.py` will show it.

## Quick checklist
- [ ] Read the full structure + README
- [ ] Folder is `exercises/YYYY-MM-DD/Problem Name/`
- [ ] Python, header-based inputs, no input()/files
- [ ] description.txt, solution.py, testcase.py all present
- [ ] `build_manifest.py` run, new exercise listed
- [ ] Solution verified on all generated cases
- [ ] No stray files left behind
