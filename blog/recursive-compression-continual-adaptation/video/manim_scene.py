from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    UL,
    UR,
    AnimationGroup,
    Arrow,
    Create,
    Dot,
    Ellipse,
    FadeIn,
    FadeOut,
    GrowArrow,
    Line,
    MathTex,
    Rectangle,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    Write,
)

INK = "#302c35"
MUTED = "#6f6572"
BEIGE = "#f4ead9"
PANEL = "#fffaf2"
PINK = "#e87ea1"
PINK_DARK = "#ad4d73"
CYAN = "#22b8c7"
CYAN_DARK = "#087f8d"
BABY = "#a9dcef"
BABY_DARK = "#4d94b5"
BORDER = "#d7c7b3"
WHITE = "#fffdf8"
PACING = 1.45


def label(text, size=28, color=INK):
    return Text(text, font="DejaVu Sans", font_size=size, color=color)


def equation(tex, size=40):
    return MathTex(tex, font_size=size, color=INK)


def card(width, height, fill=WHITE, stroke=BORDER, radius=0.16):
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=radius,
        fill_color=fill,
        fill_opacity=0.96,
        stroke_color=stroke,
        stroke_width=2,
    )


def matrix_tile(title_tex, color=CYAN, side=0.9):
    tile = card(side, side, fill=WHITE, stroke=color, radius=0.08)
    words = equation(title_tex, 31)
    words.set_color(color)
    words.move_to(tile.get_center())
    return VGroup(tile, words)


def contour(width, height, color, opacity=0.25):
    return Ellipse(
        width=width,
        height=height,
        stroke_color=color,
        stroke_width=4,
        fill_color=color,
        fill_opacity=opacity,
    )


class RecursiveCompressionIntuition(Scene):
    def construct(self):
        self.camera.background_color = BEIGE
        self.phase_bayesian_recursion()
        self.phase_exact_accumulation()
        self.phase_recursive_compression()
        self.phase_drift_residual()

    def paced_play(self, *args, **kwargs):
        kwargs["run_time"] = kwargs.get("run_time", 1.0) * PACING
        return super().play(*args, **kwargs)

    def paced_wait(self, duration=1.0):
        return self.wait(duration * PACING)

    def clear(self, group):
        self.paced_play(FadeOut(group), run_time=0.7)

    def phase_bayesian_recursion(self):
        section = label("1. Exact Bayesian recursion", 30, CYAN_DARK).to_corner(UL, buff=0.55)
        eq = equation(
            r"p(\theta\mid D_{1:t})\propto p(D_t\mid\theta)\,p(\theta\mid D_{1:t-1})",
            39,
        ).move_to(UP * 2.55)
        self.paced_play(FadeIn(section), Write(eq), run_time=1.6)

        blocks = VGroup()
        for i, (name, col) in enumerate([("D₁", CYAN), ("D₂", PINK), ("D₃", BABY_DARK)]):
            block = card(0.82, 0.56, fill=WHITE, stroke=col, radius=0.09)
            block.move_to(LEFT * 5.2 + UP * (1.0 - i) * 0.9)
            words = label(name, 25, col).move_to(block.get_center())
            blocks.add(VGroup(block, words))

        memory = card(2.9, 1.55, fill=PANEL, stroke=CYAN_DARK).move_to(RIGHT * 2.5 + UP * 0.15)
        memory_words = VGroup(
            label("posterior", 26, INK),
            label("state", 26, INK),
        ).arrange(DOWN, buff=0.06)
        memory_words.move_to(memory.get_center() + DOWN * 0.38)
        prior = label("yesterday's posterior", 23, MUTED).move_to(LEFT * 2.3 + UP * 1.55)
        prior_arrow = Arrow(LEFT * 1.2, RIGHT * 0.85, color=MUTED, stroke_width=3).move_to(UP * 1.0)
        new_evidence = label("new evidence", 23, PINK_DARK).move_to(LEFT * 3.9 + DOWN * 1.55)

        self.paced_play(FadeIn(blocks), FadeIn(memory), FadeIn(memory_words), run_time=0.8)
        self.paced_play(Write(prior), GrowArrow(prior_arrow), Write(new_evidence), run_time=0.8)
        self.paced_play(
            AnimationGroup(
                blocks[0].animate.move_to(memory.get_center() + LEFT * 0.68 + UP * 0.35),
                blocks[1].animate.move_to(memory.get_center() + UP * 0.35),
                blocks[2].animate.move_to(memory.get_center() + RIGHT * 0.68 + UP * 0.35),
                lag_ratio=0.18,
            ),
            run_time=1.6,
        )

        update = equation(r"\text{posterior}_{t-1}\longrightarrow\text{prior}_t", 34).move_to(
            DOWN * 1.15
        )
        note = label("the past enters only through the state you carried", 27, MUTED).move_to(
            DOWN * 2.05
        )
        self.paced_play(Write(update), run_time=1.0)
        self.paced_play(FadeIn(note), run_time=0.8)
        self.paced_wait(1.2)
        self.clear(VGroup(section, eq, blocks, memory, memory_words, prior, prior_arrow, new_evidence, update, note))

    def phase_exact_accumulation(self):
        section = label("2. When memory can be exact", 30, CYAN_DARK).to_corner(UL, buff=0.55)
        eq = equation(
            r"H_t=\sum_{j\le t}\Lambda_j,\qquad c_t=\sum_{j\le t}\eta_j",
            42,
        ).move_to(UP * 2.55)
        self.paced_play(FadeIn(section), Write(eq), run_time=1.3)

        tiles = VGroup()
        for i, col in enumerate([CYAN, PINK, BABY_DARK]):
            tile = matrix_tile(rf"\Lambda_{i+1}", col)
            tile.move_to(LEFT * 4.7 + RIGHT * i * 1.15 + UP * 0.45)
            tiles.add(tile)
        plus_one = label("+", 35, MUTED).move_to(LEFT * 4.12 + UP * 0.45)
        plus_two = label("+", 35, MUTED).move_to(LEFT * 2.98 + UP * 0.45)
        arrow = Arrow(LEFT * 1.55 + UP * 0.45, RIGHT * 0.25 + UP * 0.45, color=CYAN_DARK, stroke_width=5)
        accum = card(1.7, 1.2, fill=PANEL, stroke=CYAN_DARK).move_to(RIGHT * 1.5 + UP * 0.45)
        accum_label = equation(r"H_t", 42).move_to(accum.get_center())

        self.paced_play(FadeIn(tiles), FadeIn(plus_one), FadeIn(plus_two), run_time=0.9)
        self.paced_play(GrowArrow(arrow), FadeIn(accum), Write(accum_label), run_time=1.0)

        contours = VGroup(
            contour(2.9, 1.8, BABY_DARK, 0.12),
            contour(2.15, 1.3, CYAN_DARK, 0.15),
            contour(1.35, 0.82, PINK, 0.18),
        ).move_to(RIGHT * 3.8 + DOWN * 1.45)
        center = Dot(contours.get_center(), radius=0.06, color=INK)
        contour_title = label("uncertainty contracts", 25, MUTED).move_to(RIGHT * 3.8 + DOWN * 2.85)
        self.paced_play(Create(contours[0]), run_time=0.75)
        self.paced_play(Create(contours[1]), run_time=0.75)
        self.paced_play(Create(contours[2]), FadeIn(center), run_time=0.75)
        self.paced_play(FadeIn(contour_title), run_time=0.5)

        normal = equation(r"H_t\widehat w_t=c_t", 43).move_to(LEFT * 3.55 + DOWN * 1.55)
        note = label("fixed model → fixed-size sufficient memory", 23, MUTED).move_to(
            LEFT * 2.4 + DOWN * 2.35
        )
        self.paced_play(Write(normal), run_time=0.9)
        self.paced_play(FadeIn(note), run_time=0.7)
        self.paced_wait(1.1)
        self.clear(
            VGroup(
                section,
                eq,
                tiles,
                plus_one,
                plus_two,
                arrow,
                accum,
                accum_label,
                contours,
                center,
                contour_title,
                normal,
                note,
            )
        )

    def phase_recursive_compression(self):
        section = label("3. Finite memory forces a projection", 30, PINK_DARK).to_corner(UL, buff=0.55)
        eq = equation(
            r"\widetilde H_t=\widehat H_{t-1}+\Lambda_t,\qquad \widehat H_t=C(\widetilde H_t)",
            39,
        ).move_to(UP * 2.55)
        self.paced_play(FadeIn(section), Write(eq), run_time=1.4)

        incoming = matrix_tile(r"\widetilde H_t", CYAN_DARK, 1.15).move_to(LEFT * 4.5 + UP * 0.3)
        compressor = card(1.65, 1.65, fill=PANEL, stroke=PINK, radius=0.22).move_to(LEFT * 0.6 + UP * 0.3)
        compressor_label = equation(r"C", 51).move_to(compressor.get_center())
        compressor_caption = label("compress", 23, PINK_DARK).move_to(LEFT * 0.6 + DOWN * 0.85)
        in_arrow = Arrow(LEFT * 3.45 + UP * 0.3, LEFT * 1.65 + UP * 0.3, color=MUTED, stroke_width=4)

        bars = VGroup()
        for i, (w, col) in enumerate([(1.8, CYAN_DARK), (1.15, BABY_DARK)]):
            bar = Rectangle(
                width=w,
                height=0.28,
                fill_color=col,
                fill_opacity=0.9,
                stroke_color=col,
            )
            bar.move_to(RIGHT * 3.65 + UP * (0.68 - i * 0.48))
            bars.add(bar)
        output_label = label("kept directions", 24, CYAN_DARK).move_to(RIGHT * 3.65 + UP * 1.25)
        out_arrow = Arrow(RIGHT * 0.45 + UP * 0.3, RIGHT * 1.8 + UP * 0.3, color=PINK_DARK, stroke_width=4)

        residuals = VGroup()
        for i in range(5):
            bit = Rectangle(width=0.32, height=0.12, fill_color=PINK, fill_opacity=0.85, stroke_color=PINK)
            bit.move_to(RIGHT * (2.45 + i * 0.35) + DOWN * 0.35)
            bit.rotate((i - 2) * 0.18)
            residuals.add(bit)
        residual_label = label("discarded residual", 24, PINK_DARK).move_to(RIGHT * 3.3 + DOWN * 1.1)

        self.paced_play(FadeIn(incoming), FadeIn(compressor), Write(compressor_label), run_time=0.9)
        self.paced_play(GrowArrow(in_arrow), FadeIn(compressor_caption), run_time=0.7)
        self.paced_play(incoming.animate.set_opacity(0.25), FadeIn(bars), GrowArrow(out_arrow), FadeIn(output_label), run_time=1.4)
        self.paced_play(FadeIn(residuals), FadeIn(residual_label), run_time=0.8)
        self.paced_play(residuals.animate.shift(DOWN * 0.55).set_opacity(0.25), run_time=1.0)

        recursion = equation(
            r"R_t=\widetilde H_t-\widehat H_t,\qquad E_t=\sum_{j\le t}R_j",
            40,
        ).move_to(DOWN * 2.15)
        self.paced_play(Write(recursion), run_time=1.1)
        self.paced_wait(1.0)
        self.clear(
            VGroup(
                section,
                eq,
                incoming,
                compressor,
                compressor_label,
                compressor_caption,
                in_arrow,
                bars,
                output_label,
                out_arrow,
                residuals,
                residual_label,
                recursion,
            )
        )

    def phase_drift_residual(self):
        section = label("4. Discarded directions return under drift", 30, PINK_DARK).to_corner(UL, buff=0.55)
        eq = equation(r"\sum_j R_j(m_t-m_j)", 46).move_to(UP * 2.55)
        self.paced_play(FadeIn(section), Write(eq), run_time=1.2)

        axis_x = Line(LEFT * 5.2 + DOWN * 1.3, RIGHT * 5.2 + DOWN * 1.3, color=BORDER, stroke_width=3)
        axis_y = Line(LEFT * 3.8 + DOWN * 2.5, LEFT * 3.8 + UP * 1.55, color=BORDER, stroke_width=3)
        self.paced_play(Create(axis_x), Create(axis_y), run_time=0.7)

        positions = [LEFT * 3.2 + DOWN * 0.85, LEFT * 1.3 + DOWN * 0.25, RIGHT * 1.1 + UP * 0.55]
        names = ["m₁", "m₂", "mₜ"]
        dots = VGroup()
        dot_labels = VGroup()
        for pos, name, col in zip(positions, names, [CYAN_DARK, BABY_DARK, PINK_DARK]):
            dot = Dot(pos, radius=0.09, color=col)
            words = label(name, 24, col).move_to(pos + UP * 0.32)
            dots.add(dot)
            dot_labels.add(words)
        path = VGroup(
            Arrow(positions[0], positions[1], buff=0.08, color=MUTED, stroke_width=3),
            Arrow(positions[1], positions[2], buff=0.08, color=MUTED, stroke_width=3),
        )
        drift_label = label("posterior drift", 25, MUTED).move_to(LEFT * 1.0 + UP * 1.1)
        self.paced_play(FadeIn(dots), FadeIn(dot_labels), run_time=0.7)
        self.paced_play(GrowArrow(path[0]), GrowArrow(path[1]), FadeIn(drift_label), run_time=1.0)

        discarded = Arrow(positions[0], positions[0] + UP * 1.45, color=PINK, stroke_width=6)
        discarded_label = label("discarded direction", 25, PINK_DARK).move_to(
            positions[0] + UP * 1.45 + RIGHT * 1.5
        )
        self.paced_play(GrowArrow(discarded), FadeIn(discarded_label), run_time=0.9)

        exact = contour(2.7, 1.0, CYAN_DARK, 0.1).move_to(positions[2]).rotate(0.48)
        compressed = contour(2.15, 1.0, PINK, 0.12).move_to(positions[2]).rotate(0.0)
        exact_label = label("exact shape", 23, CYAN_DARK).move_to(RIGHT * 4.0 + UP * 1.35)
        compressed_label = label("compressed shape", 23, PINK_DARK).move_to(RIGHT * 4.0 + UP * 0.85)
        self.paced_play(Create(exact), Create(compressed), run_time=1.1)
        self.paced_play(FadeIn(exact_label), FadeIn(compressed_label), run_time=0.7)

        takeaway = label(
            "error = what was discarded × how far the learner moved",
            30,
            INK,
        ).move_to(DOWN * 2.45)
        underline = Line(LEFT * 3.65 + DOWN * 2.8, RIGHT * 3.65 + DOWN * 2.8, color=CYAN, stroke_width=4)
        self.paced_play(FadeIn(takeaway), Create(underline), run_time=1.0)
        self.paced_wait(1.5)
        self.clear(
            VGroup(
                section,
                eq,
                axis_x,
                axis_y,
                dots,
                dot_labels,
                path,
                drift_label,
                discarded,
                discarded_label,
                exact,
                compressed,
                exact_label,
                compressed_label,
                takeaway,
                underline,
            )
        )
