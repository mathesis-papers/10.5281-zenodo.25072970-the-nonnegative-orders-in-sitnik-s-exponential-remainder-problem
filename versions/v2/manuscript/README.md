# The nonnegative orders in Sitnik's exponential remainder problem

Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`) or run
`pdflatex note.tex` twice. The bibliography is contained in `note.tex`.
The source uses the standard `lmodern`, AMS, `booktabs`, `array`,
`geometry`, and `hyperref` packages.

Run `python3 verify.py` to check the six numerical bounds with exact
rational arithmetic. Its output is recorded in `verification.txt`.
The all-order classification, endpoint limits, large-index limit and
conclusions about zeros are proved in the note. The linked Lean source
proves the negative third difference at index and argument one and
the negation of universal nonnegativity.

Theorem 1 classifies the globally nonnegative orders as exactly 1 and 2.
For each higher order and each index threshold, a negative instance occurs
at some index beyond that threshold. The even-order two-zero conclusion
has this same existential scope in the index. Proposition 4 additionally
gives five explicit instances at index one. Section 5 computes the
fixed-argument limit appearing in Sitnik's Problem 7.

Haobo Ma and Wenlin Zhang. Creative Commons Attribution 4.0 International
(CC BY 4.0).
