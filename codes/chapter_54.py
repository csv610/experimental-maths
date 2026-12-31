"""Chapter 54: Formal Proof Verification with Lean.

Demonstrate a tiny proof-object checker in Python (Modus Ponens + axioms
for propositional implication) to illustrate the de Bruijn criterion: a
small, trusted kernel verifies every step of a formal proof.

Usage:
    python3 codes/chapter_54.py
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ProofStep:
    id: int
    formula: str
    rule: str
    premises: tuple[int, ...] = ()


def check_proof(steps: list[ProofStep]) -> bool:
    known: dict[int, str] = {}
    for s in steps:
        if s.rule == "assume":
            known[s.id] = s.formula
        elif s.rule == "mp":
            p_id, imp_id = s.premises
            p = known[p_id]
            imp = known[imp_id]
            expected = f"({p} -> {s.formula})"
            if imp != expected:
                print(f"INVALID step {s.id}: expected {expected}, got {imp}")
                return False
            known[s.id] = s.formula
        else:
            print(f"Unknown rule: {s.rule}")
            return False
    return True


def main() -> None:
    proof = [
        ProofStep(1, "A", "assume"),
        ProofStep(2, "(A -> B)", "assume"),
        ProofStep(3, "B", "mp", (1, 2)),
        ProofStep(4, "(B -> C)", "assume"),
        ProofStep(5, "C", "mp", (3, 4)),
    ]
    print("Valid proof check:", check_proof(proof))

    bad_proof = proof[:-1] + [ProofStep(5, "D", "mp", (3, 4))]
    print("Invalid proof check:", check_proof(bad_proof))


if __name__ == "__main__":
    main()
