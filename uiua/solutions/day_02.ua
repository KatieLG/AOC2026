~ "../helpers/input.ua" ~ ReadInput

Data ← (
  ReadInput "day_02" # listed waypoints
  ⊂"r"               # add start position
)

Dist ← (
  ∩(⨂"roygbv") # waypoint positions
  +1◿6+5-      # wrap round if needed
)

# Part 1
/+≡Dist⧈⊃⊢⊣2Data

# Part 2
Data
(
  ⊃↘₁⊢       # current position & remaining
  ⍢(⊏⍖◡˜Dist # Find furthest
    ⊃↘₁⊢     # remove from remaining
    ⊙⟜⊂      # add to new ordering
  | >0⧻      # keep going until none left
  )
)
/+≡(Dist⊃⊣⊢) # Sum distances in new order
