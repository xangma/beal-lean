import Init

namespace ScalarTransfer19

abbrev W := BitVec 6

def bit (a : Bool) (w : W) : W := if a then w else 0

/-- Change the splitting of the two-component permutation module. -/
def switch {G : Type} (a : G → Bool) (b c : G → W) (g : G) : W :=
  c g ^^^ bit (a g) (b g)

private theorem interchange (a d : Bool) (u v b h : W) :
    ((u ^^^ v ^^^ bit d b) ^^^ bit (a ^^ d) (b ^^^ h)) =
    ((u ^^^ bit a b) ^^^ (v ^^^ bit d h) ^^^ bit a h) := by
  have cancel (v w : W) : v ^^^ (v ^^^ w) = w := by
    rw [← BitVec.xor_assoc, BitVec.xor_self, BitVec.zero_xor]
  cases a <;> cases d <;> simp [bit, BitVec.xor_assoc, cancel] <;> ac_rfl

/-- For arbitrary linear actions, switching identifies the scalar-lift cocycles
with the cocycles in the induced module whose trace is the fixed boundary. -/
theorem cocycle_iff {G : Type} (mul : G → G → G) (act : G → W → W)
    (a : G → Bool) (b c : G → W)
    (ha : ∀ g h, a (mul g h) = (a g ^^ a h))
    (hb : ∀ g h, b (mul g h) = b g ^^^ act g (b h))
    (hadd : ∀ g u v, act g (u ^^^ v) = act g u ^^^ act g v)
    (hzero : ∀ g, act g 0 = 0) :
    (∀ g h, c (mul g h) = c g ^^^ act g (c h) ^^^ bit (a h) (b g)) ↔
    (∀ g h, switch a b c (mul g h) =
      switch a b c g ^^^ act g (switch a b c h) ^^^ bit (a g) (act g (b h))) := by
  have hbit (g : G) (d : Bool) (u : W) : act g (bit d u) = bit d (act g u) := by
    cases d
    · exact hzero g
    · rfl
  constructor
  · intro hc g h
    simp only [switch, ha, hb, hc, hadd, hbit]
    exact interchange _ _ _ _ _ _
  · intro ht g h
    have eq := ht g h
    simp only [switch, ha, hb, hadd, hbit] at eq
    rw [← interchange] at eq
    have cancel := congrArg (fun u : W => u ^^^ bit (a g ^^ a h) (b g ^^^ act g (b h))) eq
    simpa [BitVec.xor_assoc] using cancel

theorem on_scalar_kernel {G : Type} (a : G → Bool) (b c : G → W) (g : G)
    (h : a g = false) : switch a b c g = c g := by simp [switch, bit, h]

end ScalarTransfer19
