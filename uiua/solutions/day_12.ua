~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_12"
)

# Constants
Size ← 5
Mid  ← ⌊÷2Size

# Parsing
Split ← ⊜∘⊸≠@\n           # Split by newlines
Grids ← ⊃↙↘÷2⊸⧻           # Split the unified room into recursive & mundane grid
Parse ← ⊃⊡₅(Split↘₁₀)     # Parse a room with two grids
Tiles ← ⊜Parse⊸(¬⌕"Room") # Get parsed Tiles from input
Tile  ← ⊏⊢⊚⌕              # Lookup Tile

# Mundane Cost helpers
Nbrs ←

Tiles Data

◌Grids Tile @T

⊚≠@#
