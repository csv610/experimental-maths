-- Chapter 54: Formal Proof Verification with Lean 4 (Starter File)
-- Run with Lean 4 (or paste into https://live.lean-lang.org/)

theorem add_zero_nat (n : Nat) : n + 0 = n := by
  rfl

theorem modus_ponens (P Q : Prop) (hp : P) (himp : P → Q) : Q :=
  himp hp

theorem sum_first_n_twice (n : Nat) :
    2 * (List.range (n + 1)).sum = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [List.range_succ, List.sum_append]
    simp [Nat.mul_add, ih]
    omega
