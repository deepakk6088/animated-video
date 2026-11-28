# Narration script (supporting document – not used by the code)
Timeline matches the 300-second animation. Speaking pace ≈ 150 words/minute.

**1. Opening card (0:00 – 0:10)**
Hello, I'm Deepak Kumar. This video explains Gaussian elimination, a systematic way to solve a three-by-three system of linear equations, step by step.

**2. Motivation (0:10 – 0:40)**
Here are three equations in three unknowns: x plus y plus z equals six, two x plus three y plus z equals eleven, and x plus two y plus three z equals fourteen. We could try substituting one equation into another, but the algebra quickly becomes messy and easy to get wrong. So we ask: is there a method that always works? Yes. Gaussian elimination removes the unknowns one at a time until the system is easy to solve.

**3. Mathematical notation (0:40 – 1:15)**
We write the system as A x equals b. A is the coefficient matrix, x holds the unknown variables, and b holds the right-hand-side constants. Placing b next to A gives the augmented matrix, which stores the whole system in one table. A pivot is the leading non-zero entry of a row; we use it to eliminate the entries below it. Our goal is row echelon form: a staircase pattern with pivots on the diagonal and zeros below them.

**4. Geometric intuition (1:15 – 1:50)**
Each equation is a plane in three-dimensional space. Here the three planes meet at exactly one point, one, two, three, and that point is the solution. Now apply the row operation R2 becomes R2 minus two R1. The second plane turns into the plane y minus z equals minus one, and it still passes through the same point. The planes change, but the solution point stays fixed.

**5. Elementary row operations (1:50 – 2:20)**
There are three elementary row operations. First, swap two rows. Second, multiply a row by a non-zero number. Third, add a multiple of one row to another. Each one can be undone by another operation of the same kind, so none of them can change the solution set.

**6. Worked example (2:20 – 4:00)**
Start with the augmented matrix. The first pivot is the one in row one. To clear the entry below it, replace R2 by R2 minus two R1: two minus two is zero, three minus two is one, one minus two is minus one, and eleven minus twelve is minus one. Next, replace R3 by R3 minus R1: one minus one is zero, two minus one is one, three minus one is two, fourteen minus six is eight. The second pivot is the one in row two. Now replace R3 by R3 minus R2: two minus minus one is three, and eight minus minus one is nine. The pivots are one, one and three, and the matrix is in row echelon form. Back substitution starts at the bottom: three z equals nine, so z is three. Then y minus z equals minus one, so y minus three equals minus one, and y is two. Finally x plus two plus three equals six, so x is one. The solution is x equals one, y equals two, z equals three. Let's verify in the original equations: one plus two plus three is six. Two plus six plus three is eleven. One plus four plus nine is fourteen. All three hold.

**7. Interpretation and special cases (4:00 – 4:30)**
Three pivots mean one unique solution: three planes meeting at a single point. If we ever get a row of zeros equal to five, that says zero equals five, which is impossible, so there is no solution and the planes share no common point. If we get a row of all zeros, one equation is redundant, a variable is free, and there are infinitely many solutions along a line. And if a pivot position holds zero, simply swap rows.

**8. Summary (4:30 – 4:50)**
To summarise: a system of equations can be written as an augmented matrix; elementary row operations preserve the solution set; and row echelon form with back substitution gives the solution: x equals one, y equals two, z equals three.

**9. Closing credits (4:50 – 5:00)**
Thank you for watching. Animation built with Manim and Python, with AI assistance for the code. Presented by Deepak Kumar.



# Voice-over script, synchronised to the video timeline (0:00 – 5:00)

**How to use:** each row gives the time at which the on-screen event starts and the line to say. Start each line at its time and finish before the next row. Pace is about 2–2.5 words per second, and pauses are intended.
**Accuracy note:** times are computed from the animation code (`main.py`), not from a rendered video, so expect about ±1–2 s. After rendering, scrub the MP4 once and shift any cue that drifts. Nothing in the code uses this script.

Notation: "R2" is read as "R two", and "−" as "minus".

---

 git add .