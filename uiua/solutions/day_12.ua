~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_12"
)

# Constants
Size  ← 5
Mid   ← ⌊÷2Size
Full  ← -₁Size
Edges ← [[0 Mid] [Mid 0] [Mid Full] [Full Mid]] # Top Left Right Bottom

# Parsing
Split ← ⊜∘⊸≠@\n           # Split by newlines
Grids ← ⊃↙↘÷2⊸⧻           # Split the unified room into recursive & mundane grid
Parse ← ⊃⊡₅(Split↘₁₀)     # Parse a room with two grids
Tiles ← ⊜Parse⊸(¬⌕"Room") # Get parsed Tiles from input
Tile  ← ⊏⊢⊚⌕              # Lookup Tile

# Mundane Cost helpers
Bounded  ← =1/↧⊂⊃(≥₀|<Size)     # check row & col are in bounds 
Free     ← =@.⬚@#⊡              # check its a free tile
Valid    ← ↧⊃(Free|Bounded)     # free tile in the grid
Nbrs     ← ▽⤚≡⌟Valid≡⌟+A₂       # Find valid nbrs of the position
Shortest ← ⍣(⧻⊢path(Nbrs⊙◌|≍))∞ # Length of shortest mundane path between two coords

Tiles Data

◌Grids Tile @t
≡⌟(Shortest°⊟)? ⧅<2 Edges
