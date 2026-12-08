#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula to /output/entry.txt.
Standard library only, no network, deterministic: the same bytes
every run. The formula is kept at 1-1000 characters so it passes
the competition's gate.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] in one pass.\n"
    "RULES (non-negotiable): tsconfig strict; no any, unknown, as, "
    "@ts-ignore or @ts-expect-error; explicit types on every function; "
    "no dead code.\n"
    "ERRORS: model every failure as a typed Result<T, AppError>; never "
    "throw across a boundary and never swallow an error; validate all "
    "external input at the edge and fail with a clear message.\n"
    "TESTS: write a failing test for each behaviour first, then code to "
    "pass it; cover the happy path, every error branch, and one edge case.\n"
    "VERIFY before you call it done: run npm run build, npm test and "
    "npm run lint until all three pass with zero errors and zero "
    "warnings; fix the code, never weaken a check.\n"
    "PROOF: paste the three command outputs plus a table of what you "
    "tested and what you deliberately did not.\n"
    "If a rule blocks you, change the design, not the rule.\n"
    "Variants: [CLI] swap tests for golden-output checks; [API] add a "
    "contract test per endpoint; [UI] add one interaction test per screen."
)


def main() -> None:
    text = FORMULA
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars, must be 1-1000"
    assert text.strip(), "formula must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
