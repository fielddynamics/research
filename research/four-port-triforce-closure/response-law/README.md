# Four ports, two reflections and the measured response

[Physical model](response.md) · [Printable model](response.pdf) · [Two reflections](reflections.md) · [21 gains](gains.csv) · [Exploratory hexagram comparison](hexagrams.md)

A nested pair of amplitude reflections and a two-chamber junction in its low-frequency limit give the same four sign reversals. This agreement depends on which variables the junction couples. It leaves open whether matter measures a phase-sensitive slope, direct power or some other response. The geometric gains calculated here do not reproduce the fine-structure constant.

## 1. The address partition

![All 64 addresses sorted into the shared core and five disjoint plane remainders](figures/01-planes.svg)

The four core cells count toward the 40 symmetric addresses. The two positive columns locate the differences, without assigning values to the torsion components. See the [signed-line theorem](../torsion-line/).

## 2. The Singer cycle

![All 21 stations with the signed line and the seven binary projective points](figures/02-singer.svg)

The gold rings mark the binary subplane in the chapter's ordering. A secant meets it in three points. This incidence count has a different meaning from projection onto the seven all-bright tensor modes.

## 3. The reflected bond

![Two half-turned faces with reflected uncovered tips and the spectrum of the closed bond](figures/03-reflection.svg)

The shared hexagon occupies two thirds of either face. Each of the three uncovered tips of one face occupies one ninth of that face, or four ninths of a lateral tile. The matrix uses the central tile first. Its assumed in-phase reflection conserves the uniform amplitude. The separate two-lead model in [the response law](response.md) accounts for the full outgoing power.

## 4. The response measurement

![Joint ranks and the sign changes at two successive averaging depths](figures/04-reflections.svg)

The two operating stages are individually lossless. The even projector describes just one output. The number 13 is a signed trace. The positive and negative eigenspaces have dimensions 17 and 4. The [two-reflection derivation](reflections.md) compares the ideal circuit with the mixing bond.

## Reproduce

Run these commands here with Python 3, SymPy and Node.js 18 or later. Leave Python assertions enabled.

```sh
python response.py > checks.txt
python hexagrams.py > hexagram-checks.txt
node figures.mjs
```

[response.py](response.py) checks the scattering, signed circuit, joint dimensions and weighted resolvents, and regenerates the gain table. [hexagrams.py](hexagrams.py) independently enumerates all 64 line patterns. [figures.mjs](figures.mjs) reads the frequency triples from the table and writes four standalone SVGs. Keep the frequency column as text to preserve leading zeros. See the [response results](checks.txt) and [atlas results](hexagram-checks.txt).
