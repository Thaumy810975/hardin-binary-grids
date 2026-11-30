# Counting Hardin’s binary grids by column changes

Zhang Weizhi, Capital Medical University · [English paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Bibliography](references.bib) · [Python verifier](verify.py)

## Problem statement

Fill a grid of $n+1$ rows and $k+1$ columns with zeros and ones, where $n,k\geq 1$. In every adjacent two-by-two square, read the top row as $(a,b)$ and the bottom row as $(c,d)$. Two conditions must hold for every square:

$$b-a\leq d-c,\qquad \min(a,c)\leq\min(b,d).$$

Let $T(n,k)$ count the resulting grids with rows and columns in their given order. R. H. Hardin recorded an empirical formula for this count in 2014. [OEIS A250656](https://oeis.org/A250656)

## Main result

Theorem 1 proves that for all $n,k\geq 1$,

$$T(n,k)=2^{n-1}(k+1)(k+4)-k.$$

For square grids of sides 2, 3 and 4 the counts are 9, 34 and 109. Setting $k=5$ also gives the six-column formula $27\cdot 2^n-5$ suggested by N. J. A. Sloane in 2018. [OEIS A250653](https://oeis.org/A250653)

## Proof overview

Compare consecutive columns from top to bottom. The horizontal differences can only be a run of −1s, followed by zeros, followed by +1s, with any run possibly empty. The second rule preserves each adjacent vertical pair of ones. It therefore allows at most one −1, at the top of a column beginning with 10. The +1s turn a bottom block of zeros into ones.

The bottom block can change only once because the bottom bit then stays one. The top bit can drop only once because it can rise again only in a change from an all-zero column to an all-one column, after which the column stays fixed. The paper counts the possibilities at zero, one or two changing boundaries, including both operations at the same boundary. [Complete proof](paper.pdf)

## How to verify

From the repository directory, run this command with Python 3. It uses only the standard library and works offline.

```sh
python3 verify.py
```

Expected output:

```text
PASS: exhaustive enumeration of all grids for 2..4 rows and 2..4 columns.
PASS: column counts for 2..8 rows and 1..41 columns (287 sizes).
2 x 2 = 9
3 x 3 = 34
4 x 4 = 109
```

The first check tests every grid of the indicated sizes against the two inequalities. The second counts valid extensions one column at a time. Width one supplies the starting value for this calculation. To compare the formula with Hardin’s published table, download [b250656.txt](https://oeis.org/A250656/b250656.txt) and run `python3 verify.py --oeis-table b250656.txt`. The table used for this note has 880 entries.

To rebuild the paper, run `tectonic paper.tex` in this directory with Tectonic installed. The file `references.bib` supplies the references.

## AI assistance disclosure

Zhang Weizhi initiated the investigation. OpenAI Codex (GPT-6) derived the counting argument, checked its cases, wrote and ran the verification program, and drafted the manuscript and README. Independent human review of the proof has not been recorded.

## License

The verification code is available under the [MIT License](LICENSE). The manuscript and README are available under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
