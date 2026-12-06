~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_06"
)

GenPairs  ← □≡⌞⊟⊓⋕(⊜⋕⊸≠@,)            # Pair up the wire with each neighbour
ParseRow  ← GenPairs⊙↘₁⊃↙↘⊢⊚⊸⌕@-      # Split by `-` and convert to edges
ParseList ← ⊜ParseRow⊸≠@\n            # split by newlines and find edges
Edges     ← ⍆⊂ ⊸≡⇌ /◇⊂ ParseList Data # join up all pairs both ways round
Counts    ← ≡˜⊟⊕⧻⊃(⊛|∘|◴)≡⊢Edges      # Count edges per light
Corners   ← ≡⊢▽⊸≡(=2⊣)Counts          # Cornes are those with 2 edges each
Nodes     ← ◴≡⊢Edges                  # Unique nodes
Nbrs      ← memo(≡⊣▽⤚(≡⊢=)Edges)      # Select edges of current node

Dist ← memo(-1⧻⊢pathNbrs=) # Length of shortest path between notes

# Part 1
⤚⊞Dist Nodes Corners # For each node get distances from all cornes
⊏⊢⊚=1≡(⧻◴)           # Find the middle where all are the same
