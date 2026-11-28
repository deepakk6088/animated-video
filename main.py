"""
main.py  --  Gaussian Elimination: Solving a 3x3 System Step by Step
=====================================================================
Author  : Deepak Kumar (URN: E25B070526) -- Linear Algebra and Calculus (M3)
Framework: Manim Community Edition (v0.18 or newer)

Design notes (useful for the viva)
----------------------------------
* ONE file, ONE Scene class (GaussianElimination).  The class inherits from
  ThreeDScene because Section 4 needs 3D; a ThreeDScene behaves exactly like a
  normal Scene for all 2D sections (camera phi=0), so nothing else is needed.
* Every section is a method (show_opening, show_motivation, ...).  construct()
  just calls them in order, so the output is ONE continuous MP4.
* TIMING is a central dictionary.  Each section calls self.begin() at its start
  and self.finish(key) at its end; finish() waits for whatever time is left so
  the section lasts exactly TIMING[key] seconds (total = 300 s).
* No LaTeX is required: all text and all matrices are built from Text objects.
  That makes rendering robust, and lets us colour every single matrix entry
  (pivot = yellow, row being changed = blue, row used = green).
* The video is silent: no voiceover, no music, no sound effects.

Render command (see README.md):
    manim -r 1920,1080 --fps 30 main.py GaussianElimination
"""

from manim import *
import numpy as np

# --------------------------------------------------------------------------
# GLOBAL CONFIGURATION: 1920x1080, 30 fps, dark navy background
# --------------------------------------------------------------------------
NAVY = "#0f1724"
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = NAVY

# --------------------------------------------------------------------------
# COLOUR SCHEME (kept identical in every section)
# --------------------------------------------------------------------------
C_PIVOT = "#ffe600"    # yellow : pivot elements
C_CHANGE = "#4dabf7"   # blue   : row currently being changed
C_SOURCE = "#51cf66"   # green  : row used for an operation
C_TEXT = "#ffffff"     # white  : results and normal text
C_GOLD = "#f0a500"     # gold   : final answers
C_DIM = "#8fa3bf"      # soft grey-blue for secondary text
C_RED = "#ff6b6b"      # used only for "wrong / impossible" things
C_GRID = "#22324d"     # subtle background grid
# Plane / symbol colours (deliberately different from the row-operation colours)
C_P1 = "#ff5fa2"       # pink
C_P2 = "#9b7bff"       # violet
C_P3 = "#20c5b5"       # teal

# --------------------------------------------------------------------------
# CENTRAL TIMING DICTIONARY (seconds) -- must add up to 300
# --------------------------------------------------------------------------
TIMING = {
    "opening": 10,
    "motivation": 30,
    "notation": 35,
    "geometry": 35,
    "row_ops": 30,
    "worked": 100,
    "cases": 30,
    "summary": 20,
    "credits": 10,
}
assert sum(TIMING.values()) == 300, "Timing table must add up to 300 seconds"

# The system used throughout the video
M0 = [[1, 1, 1, 6], [2, 3, 1, 11], [1, 2, 3, 14]]


def fmt(v):
    """Turn a number into display text with a proper minus sign."""
    return str(v).replace("-", "\u2212")


class GaussianElimination(ThreeDScene):
    # ======================================================================
    # MAIN ENTRY POINT
    # ======================================================================
    def construct(self):
        self.pivots = set()      # (row, col) cells currently treated as pivots
        self._t0 = 0.0           # start time of the current section
        self.show_opening()
        self.show_motivation()
        self.show_notation()
        self.show_geometry()
        self.show_row_operations()
        self.show_worked_example()
        self.show_interpretation()
        self.show_summary()
        self.show_credits()

    # ======================================================================
    # TIMING HELPERS
    # ======================================================================
    def begin(self):
        """Remember the clock time at which the current section started."""
        self._t0 = self.renderer.time

    def finish(self, key, reserve=0.0):
        """Wait until the section has lasted TIMING[key] - reserve seconds."""
        used = self.renderer.time - self._t0
        remaining = TIMING[key] - reserve - used
        if remaining > 0.01:
            self.wait(remaining)
        elif remaining < -0.05:
            print(f"[timing] section '{key}' overran its budget by {-remaining:.2f}s")

    def fade_all(self, rt=1.0):
        """Fade out everything currently on screen (smooth transition)."""
        mobs = list(self.mobjects)
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=rt)

    # ======================================================================
    # SMALL BUILDING BLOCKS
    # ======================================================================
    def t(self, s, size=36, color=C_TEXT, **kw):
        """Bold sans-serif text with our default styling."""
        return Text(s, font_size=size, color=color, weight=BOLD, **kw)

    def lines(self, strs, size=32, color=C_TEXT, buff=0.18, edge=ORIGIN):
        """Several single-line Text objects stacked vertically."""
        return VGroup(*[self.t(s, size, color) for s in strs]).arrange(
            DOWN, buff=buff, aligned_edge=edge)

    def num(self, v, size, color):
        return Text(fmt(v), font_size=size, color=color, weight=BOLD)

    def make_check(self, at):
        """A hand-drawn green check mark (avoids font glyph problems)."""
        mark = VMobject()
        mark.set_points_as_corners([
            np.array([-0.24, 0.02, 0]), np.array([-0.08, -0.18, 0]),
            np.array([0.28, 0.24, 0])])
        mark.set_stroke(C_SOURCE, 10)
        return mark.move_to(at)

    # ---------------- matrix construction (no LaTeX needed) ----------------
    def build_matrix(self, data, aug=False, size=46, col_w=1.15, row_h=0.95,
                     color=C_TEXT):
        """
        Build a matrix from Text entries.  Returns a dict:
            e   : 2-D list of entry Text objects (so each can be recoloured)
            brk : square brackets (+ dashed divider if augmented)
            grp : everything together (move this to position the matrix)
        """
        rows, cols = len(data), len(data[0])
        gap = 0.35 if aug else 0.0
        xs = [j * col_w + (gap if (aug and j == cols - 1) else 0.0)
              for j in range(cols)]
        x_mid = (xs[0] + xs[-1]) / 2
        entries, ents = [], VGroup()
        for i, row in enumerate(data):
            r = []
            for j, v in enumerate(row):
                y = -(i - (rows - 1) / 2) * row_h
                e = self.num(v, size, color).move_to([xs[j] - x_mid, y, 0])
                r.append(e)
                ents.add(e)
            entries.append(r)
        left = xs[0] - x_mid - col_w / 2
        right = xs[-1] - x_mid + col_w / 2
        top = (rows - 1) / 2 * row_h + row_h / 2
        lb, rb = VMobject(), VMobject()
        lb.set_points_as_corners([[left + .2, top, 0], [left, top, 0],
                                  [left, -top, 0], [left + .2, -top, 0]])
        rb.set_points_as_corners([[right - .2, top, 0], [right, top, 0],
                                  [right, -top, 0], [right - .2, -top, 0]])
        brk = VGroup(lb.set_stroke(C_TEXT, 4), rb.set_stroke(C_TEXT, 4))
        if aug:   # dashed vertical bar before the constants column
            xd = (xs[-2] + xs[-1]) / 2 - x_mid
            brk.add(DashedLine([xd, top - .08, 0], [xd, -top + .08, 0],
                               dash_length=0.12, stroke_color=C_DIM,
                               stroke_width=3))
        return {"e": entries, "brk": brk, "grp": VGroup(brk, ents),
                "size": size, "row_h": row_h, "rows": rows, "cols": cols}

    def row_grp(self, m, i):
        return VGroup(*m["e"][i])

    def row_rect(self, m, i, color):
        """Translucent rounded rectangle behind row i (blue / green highlight)."""
        y = m["e"][i][0].get_y()
        return RoundedRectangle(
            corner_radius=0.12, width=m["grp"].width + 0.3,
            height=m["row_h"] * 0.86, stroke_color=color, stroke_width=3,
            fill_color=color, fill_opacity=0.15
        ).move_to([m["grp"].get_center()[0], y, 0])

    def pivot_glow(self, m, i, j):
        """Subtle glowing yellow highlight around entry (i, j)."""
        c = m["e"][i][j].get_center()
        outer = RoundedRectangle(corner_radius=0.2, width=1.15, height=1.05,
                                 stroke_width=0, fill_color=C_PIVOT,
                                 fill_opacity=0.10)
        inner = RoundedRectangle(corner_radius=0.14, width=0.95, height=0.85,
                                 stroke_color=C_PIVOT, stroke_width=4,
                                 fill_color=C_PIVOT, fill_opacity=0.22)
        return VGroup(outer, inner).move_to(c)

    def recolor_row(self, m, i, color):
        """Animations that recolour row i (pivot cells always stay yellow)."""
        return [e.animate.set_color(C_PIVOT if (i, j) in self.pivots else color)
                for j, e in enumerate(m["e"][i])]

    def set_entry(self, m, i, j, val, color):
        """Animation that changes entry (i, j) to a new value."""
        old = m["e"][i][j]
        col = C_PIVOT if (i, j) in self.pivots else color
        return Transform(old, self.num(val, m["size"], col).move_to(old))

    # ======================================================================
    # SECTION 1 : OPENING CARD (10 s)
    # ======================================================================
    def show_opening(self):
        self.begin()
        # Subtle mathematical grid that draws itself and drifts slowly
        grid = VGroup()
        for x in range(-10, 11):
            grid.add(Line([x, -5, 0], [x, 5, 0], stroke_width=1.5,
                          stroke_color=C_GRID))
        for y in range(-5, 6):
            grid.add(Line([-11, y, 0], [11, y, 0], stroke_width=1.5,
                          stroke_color=C_GRID))
        self.play(LaggedStart(*[Create(l) for l in grid], lag_ratio=0.02),
                  run_time=2.5)                                    # 2.5

        title = VGroup(self.t("Gaussian Elimination:", 66),
                       self.t("Solving a 3x3 System Step by Step", 46, "#cfe0f5")
                       ).arrange(DOWN, buff=0.35).move_to(UP * 1.3)
        rule = Line(LEFT * 3, RIGHT * 3, stroke_color=C_DIM, stroke_width=3
                    ).move_to(DOWN * 0.45)
        info = VGroup(self.t("Deepak Kumar", 40),
                      self.t("URN: E25B070526", 32, C_DIM),
                      self.t("Linear Algebra and Calculus (M3)", 32, C_DIM)
                      ).arrange(DOWN, buff=0.3).move_to(DOWN * 1.8)

        self.play(FadeIn(title[0], shift=UP * 0.3),
                  grid.animate.shift(LEFT * 0.6), run_time=1.5)    # 4.0
        self.play(FadeIn(title[1], shift=UP * 0.2), run_time=1.0)  # 5.0
        self.play(Create(rule), run_time=0.5)                      # 5.5
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in info],
                              lag_ratio=0.35), run_time=1.5)       # 7.0
        self.finish("opening", reserve=1.0)                        # hold
        self.fade_all(1.0)

    # ======================================================================
    # SECTION 2 : MOTIVATION (30 s)
    # ======================================================================
    def show_motivation(self):
        self.begin()
        eqs = VGroup(*[self.t(s, 50) for s in
                       ["x + y + z = 6", "2x + 3y + z = 11", "x + 2y + 3z = 14"]]
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.7
                               ).move_to(LEFT * 3.6 + UP * 0.3)
        for e in eqs:                                  # equations one by one
            self.play(FadeIn(e, shift=RIGHT * 0.3), run_time=1.0)
            self.wait(0.4)                             # ~4.2
        self.wait(0.8)                                 # 5.0

        # Crossed-out substitution attempts
        a1 = self.t("x = 6 \u2212 y \u2212 z", 34, C_DIM).move_to(RIGHT * 3.4 + UP * 1.5)
        a2 = self.t("2(6 \u2212 y \u2212 z) + 3y + z = 11", 34, C_DIM).move_to(RIGHT * 3.4 + UP * 0.4)
        a3 = self.t("... and substitute again?", 34, C_DIM).move_to(RIGHT * 3.4 + DOWN * 0.7)
        for a in (a1, a2, a3):
            self.play(FadeIn(a, shift=LEFT * 0.2), run_time=0.9)
            self.wait(0.3)                             # ~6.6
        attempts = VGroup(a1, a2, a3)
        cross = Cross(attempts, stroke_color=C_RED, stroke_width=8)
        self.play(Create(cross), run_time=0.8)
        self.wait(0.8)
        self.play(FadeOut(attempts), FadeOut(cross), run_time=0.8)   # ~9.0

        # Messy connecting arrows between the equations
        xr = eqs.get_right()[0] + 0.35
        ys = [e.get_y() for e in eqs]
        arrows = VGroup(
            CurvedArrow([xr, ys[0], 0], [xr, ys[1], 0], angle=-PI / 2, color=C_RED),
            CurvedArrow([xr, ys[1], 0], [xr, ys[2], 0], angle=-PI / 2, color=C_RED),
            CurvedArrow([xr, ys[2], 0], [xr, ys[0], 0], angle=PI / 2, color=C_RED))
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.4),
                  run_time=2.2)
        self.wait(1.0)
        self.play(FadeOut(arrows), FadeOut(eqs), run_time=1.0)        # ~13.2

        # The question
        q = VGroup(self.t("Is there a method", 62),
                   self.t("that always works?", 62)).arrange(DOWN, buff=0.25
                   ).move_to(UP * 0.4)
        self.play(FadeIn(q, scale=0.85), run_time=1.5)
        self.play(Indicate(q, color=C_CHANGE, scale_factor=1.08), run_time=1.0)
        self.wait(1.5)                                                # ~17.2

        # Transition into the idea
        self.play(q.animate.scale(0.7).move_to(UP * 2.4), run_time=1.0)
        ans = self.t("Yes \u2014 Gaussian elimination.", 56, C_TEXT).move_to(UP * 0.3)
        sub = self.t("Eliminate the unknowns one at a time until the system is easy to solve.",
                     30, C_DIM).move_to(DOWN * 1.1)
        self.play(FadeIn(ans, shift=UP * 0.2), run_time=1.2)
        self.play(FadeIn(sub), run_time=1.0)
        self.wait(3.0)                                                # ~23.4
        self.finish("motivation", reserve=1.5)
        self.fade_all(1.5)

    # ======================================================================
    # SECTION 3 : MATHEMATICAL NOTATION (35 s)
    # ======================================================================
    def show_notation(self):
        self.begin()
        # --- Ax = b : each symbol is introduced individually ---
        header = VGroup(self.t("A", 110, C_P1), self.t("x", 110, C_P2),
                        self.t("=", 110), self.t("b", 110, C_P3)
                        ).arrange(RIGHT, buff=0.45).move_to(UP * 1.8)
        self.play(FadeIn(header, scale=0.8), run_time=1.2)
        self.wait(0.4)

        def label(letter, color, rest):
            return VGroup(self.t(letter, 38, color), self.t(rest, 38)
                          ).arrange(RIGHT, buff=0.2)
        labels = VGroup(label("A", C_P1, "=  Coefficient matrix"),
                        label("x", C_P2, "=  Unknown variables"),
                        label("b", C_P3, "=  Right-hand-side constants")
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4
                                  ).move_to(DOWN * 0.9)
        for k, (idx, col) in enumerate([(0, C_P1), (1, C_P2), (3, C_P3)]):
            self.play(FadeIn(labels[k], shift=RIGHT * 0.3),
                      Indicate(header[idx], color=col, scale_factor=1.25),
                      run_time=1.5)
            self.wait(0.7)                                   # ~9.6 so far
        self.play(FadeOut(labels), header.animate.scale(0.45).move_to(UP * 3.3),
                  run_time=1.0)                              # ~10.6

        # --- A, x and b displayed as a matrix and two vectors ---
        mA = self.build_matrix([[1, 1, 1], [2, 3, 1], [1, 2, 3]], size=40,
                               col_w=0.95, row_h=0.8)
        mX = self.build_matrix([["x"], ["y"], ["z"]], size=40, col_w=0.9,
                               row_h=0.8, color=C_P2)
        mB = self.build_matrix([[6], [11], [14]], size=40, col_w=1.1,
                               row_h=0.8, color=C_P3)
        pa, px, pb = (self.t("A =", 42, C_P1), self.t("x =", 42, C_P2),
                      self.t("b =", 42, C_P3))
        gA = VGroup(pa, mA["grp"]).arrange(RIGHT, buff=0.3)
        gX = VGroup(px, mX["grp"]).arrange(RIGHT, buff=0.3)
        gB = VGroup(pb, mB["grp"]).arrange(RIGHT, buff=0.3)
        VGroup(gA, gX, gB).arrange(RIGHT, buff=0.8).move_to(DOWN * 0.3)
        self.play(FadeIn(gA), run_time=1.2)
        self.wait(0.3)
        self.play(FadeIn(gX), run_time=0.9)
        self.play(FadeIn(gB), run_time=0.9)
        self.wait(1.0)                                       # ~15.0

        # --- the b column joins A -> augmented matrix ---
        aug = self.build_matrix(M0, aug=True, size=46, col_w=1.1, row_h=0.9)
        aug["grp"].move_to(LEFT * 3.4 + DOWN * 0.3)
        self.play(FadeOut(pa), FadeOut(px), FadeOut(pb), FadeOut(mA["brk"]),
                  FadeOut(mB["brk"]), FadeOut(mX["grp"]), run_time=0.8)
        moves = [ReplacementTransform(mA["e"][i][j], aug["e"][i][j])
                 for i in range(3) for j in range(3)]
        moves += [ReplacementTransform(mB["e"][i][0], aug["e"][i][3])
                  for i in range(3)]
        self.play(*moves, run_time=1.6)
        self.play(FadeIn(aug["brk"]), run_time=0.6)
        aug_lbl = self.t("Augmented Matrix", 44).next_to(aug["grp"], DOWN, buff=0.6)
        self.play(FadeIn(aug_lbl, shift=UP * 0.2), run_time=0.8)
        self.wait(0.5)                                       # ~19.3

        # --- pivot: first non-zero entry, used to eliminate entries below ---
        glow = self.pivot_glow(aug, 0, 0)
        self.play(FadeIn(glow), aug["e"][0][0].animate.set_color(C_PIVOT),
                  run_time=0.8)
        pv_title = self.t("Pivot", 52, C_PIVOT).move_to([3.7, 1.7, 0])
        pv_lines = self.lines(["the leading non-zero entry", "of a row. We use it to",
                               "eliminate the entries", "below it."], 32
                              ).move_to([3.7, 0.2, 0])
        xl = aug["grp"].get_left()[0] - 0.45
        down_arrow = Arrow([xl, aug["e"][0][0].get_y(), 0],
                           [xl, aug["e"][2][0].get_y() - 0.1, 0],
                           color=C_PIVOT, buff=0, stroke_width=6)
        self.play(FadeIn(pv_title), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(l) for l in pv_lines], lag_ratio=0.3),
                  Create(down_arrow), run_time=1.6)
        self.wait(1.5)                                       # ~24.3
        self.fade_all(0.9)                                   # ~25.2

        # --- generic row echelon form ---
        ref = self.build_matrix([["1", "*", "*", "*"], ["0", "1", "*", "*"],
                                 ["0", "0", "1", "*"]], aug=True, size=56,
                                col_w=1.3, row_h=1.05)
        ref["grp"].move_to(UP * 0.5)
        glows = VGroup(*[self.pivot_glow(ref, k, k) for k in range(3)])
        self.play(FadeIn(ref["grp"]), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(g) for g in glows], lag_ratio=0.3),
                  *[ref["e"][k][k].animate.set_color(C_PIVOT) for k in range(3)],
                  run_time=1.2)
        ref_lbl = self.t("Row Echelon Form", 48).next_to(ref["grp"], DOWN, buff=0.6)
        ref_sub = self.t("zeros below every pivot \u2014 a staircase pattern", 30, C_DIM
                         ).next_to(ref_lbl, DOWN, buff=0.35)
        self.play(FadeIn(ref_lbl, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(ref_sub), run_time=0.8)             # ~29
        self.finish("notation", reserve=1.0)
        self.fade_all(1.0)

    # ======================================================================
    # SECTION 4 : GEOMETRIC INTUITION (35 s)  -- 3D
    # ======================================================================
    def plane_surface(self, axes, f, color):
        """
        Semi-transparent patch of the plane z = f(x, y), drawn around the
        solution point (x, y) = (1, 2).  The same grid resolution is always
        used so that one patch can be smoothly Transformed into another.
        """
        return Surface(lambda u, v: axes.c2p(u, v, f(u, v)),
                       u_range=[0.3, 1.7], v_range=[1.3, 2.7],
                       resolution=(10, 10), fill_color=color, fill_opacity=0.4,
                       stroke_color=color, stroke_width=1, stroke_opacity=0.5,
                       checkerboard_colors=False)

    def show_geometry(self):
        self.begin()
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)

        # Axes with labels that always face the camera
        axes = ThreeDAxes(x_range=[-1, 3, 1], y_range=[-1, 4, 1],
                          z_range=[-2, 8, 2], x_length=5, y_length=5,
                          z_length=5,
                          axis_config={"color": "#9fb3d1", "stroke_width": 3})
        ax_labels = [self.t("x", 36).move_to(axes.c2p(3.5, 0, 0)),
                     self.t("y", 36).move_to(axes.c2p(0, 4.5, 0)),
                     self.t("z", 36).move_to(axes.c2p(0, 0, 8.7))]
        self.add_fixed_orientation_mobjects(*ax_labels)
        self.play(Create(axes), *[FadeIn(l) for l in ax_labels], run_time=2.5)
        self.begin_ambient_camera_rotation(rate=0.07)   # slow orbit

        # The three planes (z written as a function of x and y)
        f1 = lambda x, y: 6 - x - y                # x +  y +  z = 6
        f2 = lambda x, y: 11 - 2 * x - 3 * y       # 2x + 3y +  z = 11
        f3 = lambda x, y: (14 - x - 2 * y) / 3     # x + 2y + 3z = 14
        planes = [self.plane_surface(axes, f, c)
                  for f, c in [(f1, C_P1), (f2, C_P2), (f3, C_P3)]]
        caps = VGroup(*[self.t(s, 32, c) for s, c in
                        [("x + y + z = 6", C_P1), ("2x + 3y + z = 11", C_P2),
                         ("x + 2y + 3z = 14", C_P3)]]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.25
                                ).to_corner(UL, buff=0.5)
        self.add_fixed_in_frame_mobjects(*caps)
        self.play(LaggedStart(*[FadeIn(p) for p in planes], lag_ratio=0.5),
                  FadeIn(caps), run_time=3.5)                       # ~6.0
        self.wait(0.5)

        # Glowing marker at the unique intersection (1, 2, 3)
        pt = axes.c2p(1, 2, 3)
        core = Sphere(center=pt, radius=0.13, resolution=(20, 20)).set_color(C_GOLD)
        halo = Sphere(center=pt, radius=0.3, resolution=(20, 20)
                      ).set_color(C_GOLD).set_opacity(0.25)
        coord = self.t("(1, 2, 3)", 38, C_GOLD).move_to(pt + UP * 0.55 + RIGHT * 0.9)
        self.add_fixed_orientation_mobjects(coord)
        self.play(FadeIn(core), FadeIn(halo), run_time=1.2)
        self.play(Indicate(core, color=C_GOLD, scale_factor=1.6), FadeIn(coord),
                  run_time=1.0)
        self.wait(8.0)          # camera keeps orbiting: see it from new angles

        # R2 -> R2 - 2R1 :  (2x + 3y + z = 11) - 2(x + y + z = 6)  gives  y - z = -1,
        # i.e. z = y + 1.  Check at the solution point: 2 - 3 = -1  (true).
        # The old plane z = f2(x, y) and the new plane z = 1 + y both give z = 3
        # at (x, y) = (1, 2), so EVERY plane in between,
        # z = (1 - s) f2(x, y) + s (1 + y), also passes through (1, 2, 3).
        # The Transform animates exactly that family, so the point never moves.
        op_cap = self.t("R2 \u2192 R2 \u2212 2R1", 44, C_TEXT,
                        t2c={"R2": C_CHANGE, "R1": C_SOURCE}
                        ).to_edge(DOWN, buff=1.2)
        self.add_fixed_in_frame_mobjects(op_cap)
        self.play(FadeIn(op_cap), run_time=1.0)
        new_plane = self.plane_surface(axes, lambda x, y: 1 + y, C_P2)
        new_cap2 = self.t("y \u2212 z = \u22121", 32, C_P2
                          ).align_to(caps[1], LEFT).match_y(caps[1])
        self.play(Transform(planes[1], new_plane), Transform(caps[1], new_cap2),
                  run_time=4.0)
        final = self.t("The planes change, but the solution point stays fixed.", 34
                       ).to_edge(DOWN, buff=0.45)
        self.add_fixed_in_frame_mobjects(final)
        self.play(FadeIn(final), Indicate(core, color=C_GOLD, scale_factor=1.6),
                  run_time=1.2)
        self.finish("geometry", reserve=1.2)
        self.fade_all(1.2)

        # Clean up 3D state so later sections are ordinary 2D scenes
        self.stop_ambient_camera_rotation()
        self.remove_fixed_in_frame_mobjects(*caps, op_cap, final)
        self.remove_fixed_orientation_mobjects(*ax_labels, coord)
        self.remove(*self.mobjects)
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES)

    # ======================================================================
    # SECTION 5 : ELEMENTARY ROW OPERATIONS (30 s)
    # ======================================================================
    def show_row_operations(self):
        self.begin()

        def setup(data, caption_text):
            """Caption on top, small 2x3 matrix with row labels R1, R2."""
            cap = self.t(caption_text, 44).move_to(UP * 3.0)
            m = self.build_matrix(data, size=50, col_w=1.2, row_h=1.0)
            m["grp"].move_to(LEFT * 1.6 + UP * 0.2)
            rl = VGroup(*[self.t(f"R{i + 1}", 32, C_DIM).move_to(
                [m["grp"].get_left()[0] - 0.6, m["e"][i][0].get_y(), 0])
                for i in range(2)])
            return cap, m, rl

        def reversible(m, undo_text):
            """Curved double arrow + 'Reversible' label + the inverse operation."""
            c = m["grp"].get_right() + RIGHT * 0.5
            arc = CurvedDoubleArrow(c + UP * 0.75, c + DOWN * 0.75,
                                    angle=-PI / 2, color=C_TEXT, stroke_width=5)
            rev = self.t("Reversible", 40).next_to(arc, RIGHT, buff=0.35).shift(UP * 0.25)
            und = self.t(undo_text, 30, C_DIM).next_to(rev, DOWN, buff=0.25,
                                                      aligned_edge=LEFT)
            self.play(Create(arc), run_time=0.8)
            self.play(FadeIn(rev, shift=LEFT * 0.2), FadeIn(und), run_time=0.7)
            return VGroup(arc, rev, und)

        # ---- Operation 1: swap rows ----
        cap, m, rl = setup([[0, 2, 4], [1, 3, 5]], "Swap rows")
        self.play(FadeIn(cap), FadeIn(m["grp"]), FadeIn(rl), run_time=1.0)
        self.play(*self.recolor_row(m, 0, C_CHANGE), *self.recolor_row(m, 1, C_CHANGE),
                  run_time=0.6)
        r1, r2 = self.row_grp(m, 0), self.row_grp(m, 1)
        dy = r1.get_y() - r2.get_y()
        t1 = r1.copy().shift(DOWN * dy)
        t2 = r2.copy().shift(UP * dy)
        self.play(Transform(r1, t1, path_arc=PI / 2), Transform(r2, t2, path_arc=PI / 2),
                  run_time=1.8)
        self.play(*[e.animate.set_color(C_TEXT) for e in list(r1) + list(r2)],
                  run_time=0.4)
        grp1 = reversible(m, "undo: swap again")
        self.wait(2.2)
        self.play(*[FadeOut(x) for x in (cap, m["grp"], rl, grp1)], run_time=0.7)

        # ---- Operation 2: scale a row ----
        cap, m, rl = setup([[1, 2, 3], [4, 5, 6]], "Multiply a row by a non-zero number")
        formula = self.t("R1 \u2192 3R1", 40, C_TEXT, t2c={"R1": C_CHANGE}
                         ).move_to(DOWN * 1.8 + LEFT * 1.6)
        self.play(FadeIn(cap), FadeIn(m["grp"]), FadeIn(rl), FadeIn(formula), run_time=1.0)
        self.play(*self.recolor_row(m, 0, C_CHANGE), run_time=0.6)
        self.play(*[self.set_entry(m, 0, j, v, C_CHANGE)
                    for j, v in enumerate([3, 6, 9])], run_time=1.8)
        self.play(*self.recolor_row(m, 0, C_TEXT), run_time=0.4)
        grp2 = reversible(m, "undo: R1 \u2192 (1/3)R1")
        self.wait(2.2)
        self.play(*[FadeOut(x) for x in (cap, m["grp"], rl, formula, grp2)], run_time=0.7)

        # ---- Operation 3: add a multiple of one row to another ----
        cap, m, rl = setup([[1, 2, 3], [4, 5, 6]], "Add a multiple of one row to another")
        formula = self.t("R2 \u2192 R2 \u2212 4R1", 40, C_TEXT,
                         t2c={"R2": C_CHANGE, "R1": C_SOURCE}
                         ).move_to(DOWN * 1.8 + LEFT * 1.6)
        self.play(FadeIn(cap), FadeIn(m["grp"]), FadeIn(rl), FadeIn(formula), run_time=1.0)
        self.play(*self.recolor_row(m, 1, C_CHANGE), *self.recolor_row(m, 0, C_SOURCE),
                  run_time=0.6)
        # 4-4(1)=0 ; 5-4(2)=-3 ; 6-4(3)=-6
        self.play(*[self.set_entry(m, 1, j, v, C_CHANGE)
                    for j, v in enumerate([0, -3, -6])], run_time=1.8)
        self.play(*self.recolor_row(m, 1, C_TEXT), *self.recolor_row(m, 0, C_TEXT),
                  run_time=0.4)
        grp3 = reversible(m, "undo: R2 \u2192 R2 + 4R1")
        self.wait(2.2)
        self.finish("row_ops", reserve=0.8)
        self.play(*[FadeOut(x) for x in (cap, m["grp"], rl, formula, grp3)], run_time=0.8)

    # ======================================================================
    # SECTION 6 : COMPLETE WORKED EXAMPLE (100 s)
    # ======================================================================
    def apply_step(self, m, target, source, label, lines, cols, vals):
        """
        One elimination step: highlight target row (blue) and source row
        (green), show the arithmetic line by line, update matrix entries.
        """
        rect_t = self.row_rect(m, target, C_CHANGE)
        rect_s = self.row_rect(m, source, C_SOURCE)
        lab = Text(label, font_size=46, weight=BOLD,
                   t2c={f"R{target + 1}": C_CHANGE, f"R{source + 1}": C_SOURCE}
                   ).move_to([3.5, 3.0, 0])
        self.play(FadeIn(lab), FadeIn(rect_t), FadeIn(rect_s),
                  *self.recolor_row(m, target, C_CHANGE),
                  *self.recolor_row(m, source, C_SOURCE), run_time=1.4)
        shown = VGroup()
        for k, (s, col, val) in enumerate(zip(lines, cols, vals)):
            ln = self.t(s, 36).move_to([0.6, 1.9 - 0.75 * k, 0], aligned_edge=LEFT)
            shown.add(ln)
            self.play(FadeIn(ln, shift=RIGHT * 0.2), run_time=0.8)
            self.play(self.set_entry(m, target, col, val, C_CHANGE), run_time=0.7)
            self.wait(0.3)
        self.wait(1.0)
        self.play(FadeOut(rect_t), FadeOut(rect_s), FadeOut(shown), FadeOut(lab),
                  *self.recolor_row(m, target, C_TEXT),
                  *self.recolor_row(m, source, C_TEXT), run_time=0.8)

    def show_worked_example(self):
        self.begin()
        self.pivots = set()
        m = self.build_matrix(M0, aug=True, size=50, col_w=1.15, row_h=1.0)
        m["grp"].move_to(LEFT * 3.1 + UP * 0.2)
        rl = VGroup(*[self.t(f"R{i + 1}", 28, C_DIM).move_to(
            [m["grp"].get_left()[0] - 0.55, m["e"][i][0].get_y(), 0])
            for i in range(3)])
        self.play(FadeIn(m["grp"]), FadeIn(rl), run_time=2.0)           # 2.0

        # First pivot
        self.pivots.add((0, 0))
        g1 = self.pivot_glow(m, 0, 0)
        p_lbl = self.t("First pivot", 40, C_PIVOT).move_to([3.5, 1.2, 0])
        self.play(FadeIn(g1), FadeIn(p_lbl), m["e"][0][0].animate.set_color(C_PIVOT),
                  run_time=1.2)
        self.wait(1.8)
        self.play(FadeOut(p_lbl), run_time=0.5)                         # ~5.5

        # Step 1: R2 -> R2 - 2R1
        self.apply_step(m, 1, 0, "R2 \u2192 R2 \u2212 2R1",
                        ["2 \u2212 2(1) = 0", "3 \u2212 2(1) = 1",
                         "1 \u2212 2(1) = \u22121", "11 \u2212 2(6) = \u22121"],
                        [0, 1, 2, 3], [0, 1, -1, -1])                   # ~16
        # Step 2: R3 -> R3 - R1
        self.apply_step(m, 2, 0, "R3 \u2192 R3 \u2212 R1",
                        ["1 \u2212 1 = 0", "2 \u2212 1 = 1", "3 \u2212 1 = 2",
                         "14 \u2212 6 = 8"],
                        [0, 1, 2, 3], [0, 1, 2, 8])                     # ~26.5
        # Second pivot (row 2, column 2)
        self.pivots.add((1, 1))
        g2 = self.pivot_glow(m, 1, 1)
        self.play(FadeIn(g2), m["e"][1][1].animate.set_color(C_PIVOT), run_time=1.2)
        self.wait(1.0)                                                  # ~28.7

        # Step 3: R3 -> R3 - R2   (column 1 of row 3 is already 0)
        self.apply_step(m, 2, 1, "R3 \u2192 R3 \u2212 R2",
                        ["1 \u2212 1 = 0", "2 \u2212 (\u22121) = 3", "8 \u2212 (\u22121) = 9"],
                        [1, 2, 3], [0, 3, 9])                           # ~38.5
        # Third pivot -> all three pivots 1, 1, 3 in yellow
        self.pivots.add((2, 2))
        g3 = self.pivot_glow(m, 2, 2)
        self.play(FadeIn(g3), m["e"][2][2].animate.set_color(C_PIVOT), run_time=1.2)
        piv_txt = self.t("Pivots: 1, 1, 3", 44, C_PIVOT).move_to([3.5, 1.2, 0])
        self.play(FadeIn(piv_txt), run_time=0.8)
        self.wait(3.0)
        self.play(FadeOut(piv_txt), run_time=0.5)                       # ~44

        # Step 4: back substitution (bottom row first)
        blocks = [(2, ["3z = 9", "z = 3"], [2.7, 2.1]),
                  (1, ["y \u2212 z = \u22121", "y \u2212 3 = \u22121", "y = 2"],
                   [1.2, 0.6, 0.0]),
                  (0, ["x + y + z = 6", "x + 2 + 3 = 6", "x = 1"],
                   [-0.9, -1.5, -2.1])]
        bs_all = VGroup()
        for row, strs, ys in blocks:
            rect = self.row_rect(m, row, C_TEXT)
            self.play(FadeIn(rect), run_time=0.6)
            for k, (s, y) in enumerate(zip(strs, ys)):
                ln = self.t(s, 40).move_to([0.8, y, 0], aligned_edge=LEFT)
                bs_all.add(ln)
                self.play(FadeIn(ln, shift=RIGHT * 0.2), run_time=0.8)
                if k == len(strs) - 1:
                    self.play(Indicate(ln, color=C_TEXT, scale_factor=1.12),
                              run_time=0.6)
                self.wait(0.8)
            self.play(FadeOut(rect), run_time=0.4)                      # ~65

        # Final answer in gold
        self.play(FadeOut(bs_all), run_time=0.8)
        ans = VGroup(self.t("x = 1", 72, C_GOLD), self.t("y = 2", 72, C_GOLD),
                     self.t("z = 3", 72, C_GOLD)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.35
                               ).move_to([3.8, 0.1, 0])
        box = SurroundingRectangle(ans, color=C_GOLD, buff=0.35, corner_radius=0.15)
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.2) for a in ans],
                              lag_ratio=0.35), Create(box), run_time=2.0)
        self.wait(3.0)                                                  # ~71
        self.fade_all(1.0)

        # Step 5: verification in all three ORIGINAL equations
        note = self.t("Substitute x = 1, y = 2, z = 3 into the original equations",
                      30, C_GOLD).move_to(UP * 3.4)
        self.play(FadeIn(note), run_time=0.8)
        bands = [("x + y + z = 6", ["1 + 2 + 3 = 6", "6 = 6"], 1.9),
                 ("2x + 3y + z = 11",
                  ["2(1) + 3(2) + 3 = 11", "2 + 6 + 3 = 11", "11 = 11"], -0.1),
                 ("x + 2y + 3z = 14",
                  ["1 + 2(2) + 3(3) = 14", "1 + 4 + 9 = 14", "14 = 14"], -2.1)]
        for hdr, strs, yc in bands:
            h = self.t(hdr, 30, C_DIM).move_to([-4.3, yc, 0])
            self.play(FadeIn(h), run_time=0.8)
            n = len(strs)
            for k, s in enumerate(strs):
                # 3-line bands: +0.55, 0, -0.55 ; 2-line band: +0.28, -0.28
                y = yc + 0.55 * (1 - k) if n == 3 else yc + 0.28 - 0.56 * k
                ln = self.t(s, 36).move_to([-0.6, y, 0], aligned_edge=LEFT)
                self.play(FadeIn(ln, shift=RIGHT * 0.2), run_time=1.0)
                self.wait(0.7)
            self.play(Create(self.make_check([5.3, yc, 0])), run_time=0.7)
            self.wait(1.2)
        sol = self.t("Solution:  x = 1,  y = 2,  z = 3", 44, C_GOLD).move_to(DOWN * 3.5)
        self.play(FadeIn(sol, shift=UP * 0.2), run_time=1.2)
        self.finish("worked", reserve=1.0)
        self.fade_all(1.0)

    # ======================================================================
    # SECTION 7 : INTERPRETATION AND SPECIAL CASES (30 s)
    # ======================================================================
    def proj(self, p, s=1.0):
        """Simple oblique projection used for the schematic plane pictures."""
        a, e = np.radians(30), np.radians(25)
        x, y, z = p
        X = x * np.cos(a) - y * np.sin(a)
        Y = z * np.cos(e) + (x * np.sin(a) + y * np.cos(a)) * np.sin(e)
        return np.array([X * s, Y * s, 0.0])

    def poly(self, corners, color):
        return Polygon(*[self.proj(c) for c in corners], fill_color=color,
                        fill_opacity=0.35, stroke_color=color, stroke_width=3)

    def pic_point(self, center):
        """Three planes with independent normals meet in ONE point."""
        h = 1.4
        planes = VGroup(
            self.poly([(0, -h, -h), (0, h, -h), (0, h, h), (0, -h, h)], C_P1),
            self.poly([(-h, 0, -h), (h, 0, -h), (h, 0, h), (-h, 0, h)], C_P2),
            self.poly([(-h, -h, 0), (h, -h, 0), (h, h, 0), (-h, h, 0)], C_P3))
        dot = VGroup(Dot(radius=0.26, color=C_GOLD).set_opacity(0.3),
                     Dot(radius=0.1, color=C_GOLD))
        return VGroup(planes, dot).shift(center), dot

    def pic_none(self, center):
        """Triangular prism: planes meet pairwise but share NO common point."""
        A, B, C = (-1.3, -1.0), (1.3, -1.0), (0.0, 1.3)
        z0, z1 = -1.2, 1.2
        walls = VGroup(*[
            self.poly([(p[0], p[1], z0), (q[0], q[1], z0),
                       (q[0], q[1], z1), (p[0], p[1], z1)], c)
            for (p, q), c in [((A, B), C_P1), ((B, C), C_P2), ((C, A), C_P3)]])
        return walls.shift(center)

    def pic_line(self, center):
        """Three planes sharing a common line (like pages around a spine)."""
        s, hz = 1.5, 1.2
        pages = VGroup()
        for ang, c in [(0, C_P1), (60, C_P2), (120, C_P3)]:
            th = np.radians(ang)
            cx, cy = s * np.cos(th), s * np.sin(th)
            pages.add(self.poly([(-cx, -cy, -hz), (cx, -cy, -hz),
                                 (cx, cy, hz), (-cx, cy, hz)], c))
        spine = VGroup(
            Line(self.proj((0, 0, -1.5)), self.proj((0, 0, 1.5)),
                 stroke_color=C_GOLD, stroke_width=16, stroke_opacity=0.3),
            Line(self.proj((0, 0, -1.5)), self.proj((0, 0, 1.5)),
                 stroke_color=C_GOLD, stroke_width=6))
        return VGroup(pages, spine).shift(center)

    def show_interpretation(self):
        self.begin()
        self.pivots = set()
        center = np.array([3.9, 0.7, 0.0])

        # ---------- Case 1: unique solution ----------
        ref = self.build_matrix([[1, 1, 1, 6], [0, 1, -1, -1], [0, 0, 3, 9]],
                                aug=True, size=44, col_w=1.0, row_h=0.9)
        ref["grp"].move_to(LEFT * 3.4 + UP * 1.0)
        glows = VGroup(*[self.pivot_glow(ref, k, k) for k in range(3)])
        for g in glows:
            g.scale(0.9)
        self.play(FadeIn(ref["grp"]), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(g) for g in glows], lag_ratio=0.3),
                  *[ref["e"][k][k].animate.set_color(C_PIVOT) for k in range(3)],
                  run_time=0.9)
        pic1, dot = self.pic_point(center)
        self.play(FadeIn(pic1[0]), run_time=1.2)
        pt_lbl = self.t("(1, 2, 3)", 34, C_GOLD).next_to(dot, UR, buff=0.2)
        self.play(FadeIn(dot), FadeIn(pt_lbl), run_time=0.8)
        cap = self.t("Three pivots \u2192 One unique solution", 38).move_to(DOWN * 3.1)
        self.play(FadeIn(cap, shift=UP * 0.2), run_time=1.0)
        self.wait(1.2)                                                   # ~6

        # ---------- Case 2: no solution ----------
        note2 = self.lines(["Row 3 says  0x + 0y + 0z = 5", "i.e.  0 = 5  \u2014 impossible!"],
                           30, C_DIM).move_to([-3.4, -1.5, 0])
        pic2 = self.pic_none(center)
        cap2 = self.t("No common point \u2192 No solution", 38).move_to(DOWN * 3.1)
        self.play(self.set_entry(ref, 2, 2, 0, C_RED), self.set_entry(ref, 2, 3, 5, C_RED),
                  FadeOut(glows[2]), run_time=1.0)
        self.play(FadeIn(note2), run_time=1.0)
        self.play(FadeOut(pic1), FadeOut(pt_lbl), FadeIn(pic2),
                  ReplacementTransform(cap, cap2), run_time=1.4)
        self.wait(2.4)                                                   # ~12

        # ---------- Case 3: infinitely many solutions ----------
        note3 = self.lines(["Row 3 says  0 = 0 : a redundant equation,",
                            "so z can be a free variable."], 30, C_DIM
                           ).move_to([-3.4, -1.5, 0])
        pic3 = self.pic_line(center)
        cap3 = self.t("Free variable \u2192 Infinitely many solutions", 38
                      ).move_to(DOWN * 3.1)
        self.play(self.set_entry(ref, 2, 3, 0, C_TEXT),
                  ref["e"][2][2].animate.set_color(C_TEXT),
                  FadeOut(note2), run_time=1.0)
        self.play(FadeIn(note3), run_time=1.0)
        self.play(FadeOut(pic2), FadeIn(pic3), ReplacementTransform(cap2, cap3),
                  run_time=1.4)
        self.wait(2.4)                                                   # ~18

        # ---------- Case 4: zero pivot -> swap rows ----------
        self.fade_all(1.0)
        m = self.build_matrix([[0, 2, 4], [1, 3, 5]], size=60, col_w=1.4, row_h=1.2)
        m["grp"].move_to(UP * 0.5)
        bad = RoundedRectangle(corner_radius=0.14, width=1.0, height=0.95,
                               stroke_color=C_RED, stroke_width=4, fill_color=C_RED,
                               fill_opacity=0.2).move_to(m["e"][0][0])
        cap4 = self.t("Zero pivot? Swap rows.", 50).move_to(DOWN * 2.4)
        self.play(FadeIn(m["grp"]), run_time=0.8)
        self.play(FadeIn(bad), run_time=0.7)
        self.play(FadeIn(cap4, shift=UP * 0.2), run_time=1.0)
        self.wait(0.6)
        r1, r2 = self.row_grp(m, 0), self.row_grp(m, 1)
        dy = r1.get_y() - r2.get_y()
        self.play(FadeOut(bad),
                  *[e.animate.set_color(C_CHANGE) for e in list(r1) + list(r2)],
                  run_time=0.5)
        self.play(Transform(r1, r1.copy().shift(DOWN * dy), path_arc=PI / 2),
                  Transform(r2, r2.copy().shift(UP * dy), path_arc=PI / 2),
                  run_time=1.6)
        good = self.pivot_glow(m, 0, 0).scale(1.1)
        # after the swap, m["e"][1] is the row that now sits on top
        top_first = m["e"][1][0]
        good.move_to(top_first)
        self.play(FadeIn(good), *[e.animate.set_color(C_TEXT) for e in list(r1) + list(r2)],
                  top_first.animate.set_color(C_PIVOT), run_time=0.9)
        self.wait(1.0)
        self.finish("cases", reserve=1.0)
        self.fade_all(1.0)

    # ======================================================================
    # SECTION 8 : SUMMARY (20 s)
    # ======================================================================
    def show_summary(self):
        self.begin()

        def takeaway(strs, hl):
            """One takeaway; every key phrase in `hl` is highlighted."""
            g = VGroup(*[Text(s, font_size=34, weight=BOLD, color=C_TEXT,
                              t2c={w: C_P3 for w in hl if w in s}) for s in strs]
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            return g
        items = VGroup(
            takeaway(["1. A system of linear equations can be represented",
                      "using an augmented matrix."], ["augmented matrix"]),
            takeaway(["2. Elementary row operations preserve the solution set."],
                     ["preserve the solution set"]),
            takeaway(["3. Row echelon form and back substitution",
                      "help us find the solution."],
                     ["Row echelon form", "back substitution"]),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.7)
        for it in items:
            self.play(FadeIn(it, shift=RIGHT * 0.3), run_time=1.2)
            self.wait(1.6)                                    # ~8.4
        self.play(items.animate.set_opacity(0.35), run_time=0.8)
        final = self.t("x = 1,   y = 2,   z = 3", 70, C_GOLD).move_to(DOWN * 2.8)
        self.play(FadeIn(final, scale=1.2), run_time=1.2)
        self.play(Indicate(final, color=C_GOLD, scale_factor=1.1), run_time=1.0)
        self.finish("summary", reserve=1.0)
        self.fade_all(1.0)

    # ======================================================================
    # SECTION 9 : FINAL CREDITS PAGE (10 s)
    # ======================================================================
    def show_credits(self):
        self.begin()
        head = self.t("CREDITS", 56).move_to(UP * 3.35)
        rows = [("Project: ", "Gaussian Elimination \u2013 Animated Mathematical Explanation"),
                ("Subject: ", "Linear Algebra and Calculus (M3)"),
                ("Animation Framework: ", "Manim Community Edition"),
                ("Programming Language: ", "Python"),
                ("Animation Development: ", "Claude AI assistance"),
                ("Voiceover: ", "Recorded and added separately by the student")]
        body = VGroup()
        for lab, val in rows:
            body.add(VGroup(self.t(lab, 24, C_DIM), self.t(val, 24)
                            ).arrange(RIGHT, buff=0.1))
        # The AI disclosure is wrapped over three lines so it fits the page
        disc = VGroup(
            VGroup(self.t("AI Disclosure: ", 24, C_DIM),
                   self.t("AI assistance was used to generate", 24)
                   ).arrange(RIGHT, buff=0.1),
            self.t("the animation code. The mathematical content and", 24),
            self.t("final output should be reviewed by the student.", 24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        body.add(disc)
        body.arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(UP * 0.3)
        # Name and URN at the very bottom of the page
        rule = Line(LEFT * 3, RIGHT * 3, stroke_color=C_DIM, stroke_width=2
                    ).move_to(DOWN * 2.3)
        name = VGroup(self.t("Deepak Kumar", 38), self.t("URN: E25B070526", 32)
                      ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in body],
                              lag_ratio=0.25), run_time=3.0)
        self.play(Create(rule), FadeIn(name, shift=UP * 0.15), run_time=1.0)
        self.finish("credits")
