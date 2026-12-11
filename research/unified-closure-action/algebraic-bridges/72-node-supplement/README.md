# 72-node supplement and verification

[Author's catalog of bridges B1–B29](GFD_72_NODE_DAG_SUMMARY.md) · [Audit (PDF)](GFD-72-node-audit.pdf) · [Audit source](ADDENDUM.md) · [Attachment evidence](attachment-results.json)

The supplied [B1–B8 specification](ALGEBRAIC_BRIDGES.md) and [numerical verifier](verify_gfd_algebraic_bridges.py) cover the eight original bridges. With Python assertions enabled, the verifier reports 101 numerical checks. The schema 2.0 edge manifest was absent from the supplied materials, so the audit could check the catalog and its arithmetic while the 72-node topology and ancestry remained unresolved.

The [live repository DAG](../../../../proofs/DAG.md) has a separate, executable dependency manifest. For B28, the [initial CSS check construction](<../../../quantum compute/projective-bch/initial-css-audit/verify_walsh_css.py>) is superseded in the research sequence by the [extended BCH equivalence and oscillator study](<../../../quantum compute/projective-bch/>).
