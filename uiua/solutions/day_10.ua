~ "../helpers/input.ua" ~ ReadInput ReadSample

Sample ← (
  ReadSample "day_10"
)
Data ← (
  ReadInput "day_10"
)

Split  ← □⊜∘⊸≠@\n
Parse  ← ⊜Split⊸(¬⌕"\n\n")
Robots ← ⊚=@@
Safety ← ⊚=@S
Apply ← (
  ⤙≡⌞+     # moved coords
  ⊙⟜(≠@#⊡) # validity of coords
  ˜≡⊏≡⊟    # move those that can move
)
Heuristic ← /↥≡/+⌵-       # basic version of distance
Nbrs      ← ≡Apply⊙∩¤A₂⊙◌ # Find Nbrs of position
Broadcast ← (
  ⊸⊃(Robots|Safety)      # Find pos of robots & safety
  path(Nbrs|≍|Heuristic) # shortest path to get all there
  -1⧻⊢                   # route len
)

# Part 2
/◇×⍚Broadcast Parse Sample # Multiply Route lengths
&p
/◇×⍚Broadcast Parse Data # Multiply Route lengths
