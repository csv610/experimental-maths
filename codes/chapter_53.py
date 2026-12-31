"""Chapter 53: Constraint Solving, SAT and SMT.

Implement a minimal pure-Python DPLL SAT solver on CNF formulas and test
it on both a satisfiable formula and an unsatisfiable pigeonhole formula
(3 pigeons into 2 holes).

Usage:
    python3 codes/chapter_53.py
"""
from __future__ import annotations

Clause = tuple[int, ...]
CNF = list[Clause]


def simplify(clauses: CNF, lit: int) -> CNF | None:
    out: CNF = []
    for cl in clauses:
        if lit in cl:
            continue
        new_cl = tuple(x for x in cl if x != -lit)
        if not new_cl:
            return None
        out.append(new_cl)
    return out


def dpll(clauses: CNF, assignment: dict[int, bool] | None = None) -> dict[int, bool] | None:
    if assignment is None:
        assignment = {}
    if not clauses:
        return assignment
    # Unit propagation
    for cl in clauses:
        if len(cl) == 1:
            lit = cl[0]
            nxt = simplify(clauses, lit)
            if nxt is None:
                return None
            return dpll(nxt, {**assignment, abs(lit): lit > 0})
    lit = clauses[0][0]
    for choice in (lit, -lit):
        nxt = simplify(clauses, choice)
        if nxt is not None:
            sol = dpll(nxt, {**assignment, abs(choice): choice > 0})
            if sol is not None:
                return sol
    return None


def main() -> None:
    sat_cnf: CNF = [(1, 2), (-1, 3), (-2, -3), (1, 3)]
    print("SAT example solution:", dpll(sat_cnf))

    # Pigeonhole principle PHP(3, 2): 3 pigeons, 2 holes -> vars p*2 + h + 1 (1..6)
    def v(p: int, h: int) -> int:
        return p * 2 + h + 1

    php: CNF = [(v(p, 0), v(p, 1)) for p in range(3)]
    for h in range(2):
        for p1 in range(3):
            for p2 in range(p1 + 1, 3):
                php.append((-v(p1, h), -v(p2, h)))
    print("PHP(3,2) UNSAT check (expect None):", dpll(php))


if __name__ == "__main__":
    main()
