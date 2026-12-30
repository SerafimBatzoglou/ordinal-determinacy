# Determinacy on Every Ordinal and the Canonical Inner Model

[Serafim Batzoglou](https://orcid.org/0009-0009-1513-8452) · 29 December 2026

**[Read the paper](paper/determinacy.pdf)** · [LaTeX](paper/main.tex) · [What Lean proves](VERIFICATION.md) · [Reproduce the checks](BUILDING.md)

Choice supplies games in which neither player has a winning strategy. Can we specify such a game using only ordinals as parameters? What if a single move can be any ordinal below a bound larger than the continuum?

The paper constructs, from a Vopěnka cardinal, **one countable transitive model** $W$ of ZFC with internally unbounded extendible cardinals. In $W$, for every nonzero ordinal $λ$ and every ordinal-definable payoff $A ⊆ λ^ω$, one player has a winning strategy for the length-$ω$ game on $λ$. The definability requirement concerns the payoff. A winning strategy may have no ordinal definition.

A second result distinguishes two places where a strategy might live. Write $N^W$ for the [Berkeley Inner Model Theory Group’s canonical model](https://math.berkeley.edu/~goldberg/Papers/CanonicalModel.pdf) computed in $W$. For every game belonging to $N^W$ on a nonempty set, the winner has an ordinary strategy in $W$. Inside $N^W$ the winner has instructions that can ask a referee to make choices and that win for every sequence of legal answers. This addresses [Taranovsky’s question](https://mathoverflow.net/questions/480783/a-version-of-determinacy-for-all-sets).

## Reading the proof

- **§§1–4** explain why a strategy for the image game can be useless on the original alphabet. The proof pulls back two trees that decide complementary outcomes, even for new plays.
- **§§5–10** construct the model, transfer the games, then identify the canonical inner model. The identification comes after determinacy.
- **§§13–14** state the formal hypotheses and credit the sources. The [Lean conclusion](lean/UniversalDet/Statement.lean) and the [theorem supplying it](lean/Foundations/Solovay.lean) are short. The latter takes two external inputs. Identifying the specified canonical model requires further hypotheses.

## Authorship and reuse

Serafim Batzoglou directed the investigation. OpenAI Codex + GPT 6.3 Astra developed all proofs and wrote the entire manuscript. The work with Codex included the Lean formalization.

The paper and documentation are available under CC BY 4.0 and the code under Apache 2.0. See [licenses and attribution](LICENSE.md) and [citation metadata](CITATION.cff).
