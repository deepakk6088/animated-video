# Storyboard (six sections, 300 s)
Style throughout: dark navy (#0f1724), bold sans-serif, yellow = pivot, blue = row being changed, green = row used, white = results, gold = final answers. No on-screen section titles.

| # | Section | Video time | Duration |
|---|---|---|---|
| 1 | Hook and Motivation | 0:00–0:40 | 40 s |
| 2 | Mathematical Concepts | 0:40–1:15 and 1:50–2:20 | 35 s + 30 s |
| 3 | Geometric Intuition | 1:15–1:50 | 35 s |
| 4 | Worked Example | 2:20–4:00 | 100 s |
| 5 | Interpretation | 4:00–4:30 | 30 s |
| 6 | Summary and Credits | 4:30–5:00 | 20 s + 10 s |

## 1. Hook and Motivation (opening 10 s + motivation 30 s)
Animated grid lines draw on the navy background; the title fades in, then name, URN and course. Fade to the three equations, which appear one by one. Grey substitution attempts appear and are crossed out in red; red curved arrows tangle the equations. All fade, and the question "Is there a method that always works?" appears large, then the answer "Yes — Gaussian elimination."

## 2. Mathematical Concepts (notation 35 s + row operations 30 s)
*Notation:* big "Ax = b"; A, x, b each pulse while its meaning appears. A, x, b are shown as a matrix and two vectors; the b column slides into A to form the dashed-bar augmented matrix, labelled "Augmented Matrix". The first entry gets a yellow glow with a downward arrow ("pivot"). Finally a generic [1 * * | *; 0 1 * | *; 0 0 1 | *] with yellow pivots, labelled "Row Echelon Form".
*Row operations:* three small-matrix demos (swap rows with curved motion; scale a row; add a multiple of one row to another), blue = changed row, green = source row. After each, a curved double arrow and "Reversible" plus the inverse operation.

## 3. Geometric Intuition (35 s)
3D axes x, y, z. Three semi-transparent planes (pink, violet, teal) fade in with their equations top-left. A glowing gold sphere marks (1, 2, 3). The camera orbits slowly. "R2 → R2 − 2R1" appears; the violet plane morphs into y − z = −1 while the gold point stays put. Caption: "The planes change, but the solution point stays fixed."

## 4. Worked Example (100 s)
Augmented matrix with row labels on the left; arithmetic panel on the right. First pivot glows. Step 1 R2 → R2 − 2R1 (row 2 blue, row 1 green, four arithmetic lines, entries update). Step 2 R3 → R3 − R1. Second pivot glows. Step 3 R3 → R3 − R2; three pivots 1, 1, 3 glow. Back substitution row by row (3z = 9 → z = 3; y − z = −1 → y = 2; x + y + z = 6 → x = 1). Gold boxed answer. Verification of all three original equations, each followed by a green check mark.

## 5. Interpretation (30 s)
Final matrix with three yellow pivots next to three planes meeting at a point: "Three pivots → One unique solution". Row 3 becomes [0 0 0 | 5] (red): "0 = 5", triangular-prism planes with no common point. Row 3 becomes [0 0 0 | 0]: three planes sharing a gold line, "Free variable → Infinitely many solutions". A matrix with a 0 pivot is highlighted red, rows swap, new yellow pivot: "Zero pivot? Swap rows."

## 6. Summary and Credits (summary 20 s + credits 10 s)
Three takeaways appear one at a time with key phrases highlighted, then dim; gold "x = 1, y = 2, z = 3". Credits page: CREDITS heading, project details and AI disclosure, and at the very bottom "Deepak Kumar" and "URN: E25B070526".
