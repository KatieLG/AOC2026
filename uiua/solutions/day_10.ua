~ "../helpers/input.ua" ~ ReadInput

Data ← (
  ReadInput "day_10"
)

Split     ← □⊜∘⊸≠@\n
Parse     ← ⊜Split⊸(¬⌕"\n\n")
Robots    ← ⊚=@@
Safety    ← ⊚=@S
Nbrs      ← ▽⤚(≠@#⊡)≡⌟+A₂       # Valid Nbrs of Robot
Shortest  ← -1⧻⊢path(Nbrs|=@S⊡) # Shortest path to get robot to an "S"
Heuristic ← /↥≡/+⌵-             # basic version of distance
Apply ← (
  ⤙≡⌞+     # moved coords
  ⊙⟜(≠@#⊡) # validity of coords
  ˜≡⊏≡⊟    # move those that can move
)
MultiNbrs ← ≡Apply⊙∩¤A₂⊙◌ # Find Nbrs of positions
Broadcast ← (
  ⊸⊃(Robots|Safety)           # Find pos of robots & safety
  path(MultiNbrs|≍|Heuristic) # shortest path to get all there
  -1⧻⊢                        # route len
)
RegionMin ← /+≡⌟Shortest⊸Robots # Sum shortest instructions to get all Robots to safety

# Part 1
/◇×⍚RegionMin Parse Data

# Part 2
/◇×⍚Broadcast Parse Data
