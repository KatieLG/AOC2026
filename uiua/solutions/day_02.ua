~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_02" # listed waypoints
  ⊂"r"                # add start position
)

Dist ← (
  ∩(⨂"roygbv")⊃⊢⊣ # waypoint positions
  +1◿6+5-         # wrap round if needed
)

# Part 1
/+≡Dist⧈∘2Data
