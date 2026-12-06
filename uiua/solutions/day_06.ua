~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_06"
)

GenPairs  ← □≡⌞⊟⊓⋕(⊜⋕⊸≠@,)       # Pair up the wire with each neighbour
ParseRow  ← GenPairs⊙↘₁⊃↙↘⊢⊚⊸⌕@- # Split by `-` and convert to edges
ParseList ← ⊜ParseRow⊸≠@\n       # split by newlines and find edges
Edges     ← ⍆⊂ ⊸≡⇌ /◇⊂ ParseList # join up all pairs both ways round
Counts    ← ≡˜⊟⊕⧻⊃(⊛|∘|◴)≡⊢      # Count edges per light
Corners   ← ≡⊢▽⊸≡(=2⊣)Counts     # Cornes are those with 2 edges each

# Part 1
Corners Edges Data
