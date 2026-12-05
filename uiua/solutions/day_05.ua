~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_05"
)

Parse ← ⊜(□↘1↘¯1)⊸≠@\s # extract each button text
Transform ← (
  ⊃⊣⊢⊙°⋕  # take find replace & number as strings
  ⊙⊸(↧1⦷) # mask occurences of first number
  ⍜⊙▽˜⋅∘  # under selection replace with second
  ⋕       # convert back to number
)
Button ← (
  {"bksp" "oct" "->" "/" "*"} # possible matches
  ⍣⊢5⊚⊸≡⌟(/↥⌕°□)              # find index of hit (else 5)
  ⨬(⋅⍜°⋕(⊂@0↘¯1)              # bksp - remove last digit
  | ⋕/◇⊂°⋕ ⊂0 ⇌⊥⋅8            # oct - get base 8 digits
  | Transform                 # find & replace
  | ⌊÷⋕↘1                     # division
  | ×⋕↘1                      # mult
  | ⋕˜⊂⊙°⋕                    # addition (as strings)
  )
)
ApplySeq ← (
  ⊙0                       # start with 0
  ◌⍢(⊙Button⊃(↘₁|°□⊢)|>0⧻) # apply buttons until done
)

# Part 1
/+◴ ≡ApplySeq ⧅⋅⋅1 3 Parse Data # sum possible numbers from all combos of 3
