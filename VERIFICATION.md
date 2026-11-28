# Mathematical verification checklist
Items were checked by hand and with a NumPy script (row operations and `np.linalg.solve`).

- [x] Initial equations: x + y + z = 6; 2x + 3y + z = 11; x + 2y + 3z = 14.
- [x] Initial augmented matrix: [1 1 1 | 6; 2 3 1 | 11; 1 2 3 | 14].
- [x] R2 → R2 − 2R1: (2−2, 3−2, 1−2, 11−12) = (0, 1, −1, −1).
- [x] R3 → R3 − R1: (1−1, 2−1, 3−1, 14−6) = (0, 1, 2, 8).
- [x] R3 → R3 − R2: (0, 1−1, 2−(−1), 8−(−1)) = (0, 0, 3, 9).
- [x] Intermediate matrices: after step 1 [1 1 1|6; 0 1 −1|−1; 1 2 3|14]; after step 2 [1 1 1|6; 0 1 −1|−1; 0 1 2|8]; final [1 1 1|6; 0 1 −1|−1; 0 0 3|9].
- [x] Pivots: first (row 1, col 1) = 1, second (row 2, col 2) = 1, third (row 3, col 3) = 3, highlighted yellow as each becomes available; all three shown together at the end of Step 3.
- [x] Back substitution: 3z = 9 ⇒ z = 3; y − 3 = −1 ⇒ y = 2; x + 2 + 3 = 6 ⇒ x = 1.
- [x] Final solution (1, 2, 3); agrees with `np.linalg.solve`.
- [x] Verification: 1+2+3 = 6; 2(1)+3(2)+3 = 2+6+3 = 11; 1+2(2)+3(3) = 1+4+9 = 14.
- [x] Geometry (Section 4): each plane contains (1, 2, 3); R2 − 2R1 gives y − z = −1, i.e. z = y + 1, which contains (1, 2, 3) (2 − 3 = −1). The animation morphs z = 11 − 2x − 3y into z = 1 + y; every intermediate plane contains (1, 2, 3) because both end planes give z = 3 there.
- [x] Row-operation demos (Section 5): R2 → R2 − 4R1 on [1 2 3; 4 5 6] gives [0 −3 −6]; R1 → 3R1 gives [3 6 9]; inverses are R2 → R2 + 4R1, R1 → (1/3)R1, and swapping again.
- [x] Special cases: three independent planes meet in one point (rank 3); a row [0 0 0 | 5] means 0 = 5, no solution (shown as a triangular prism: planes meet pairwise, no common point); a zero row [0 0 0 | 0] means a redundant equation and a free variable, infinitely many solutions (three planes through a common line); a zero in a pivot position is fixed by a row swap.
- [ ] **Still to do by you:** render the video, watch it fully for layout/overlap, and confirm the duration with `ffprobe` (target 300 s).
