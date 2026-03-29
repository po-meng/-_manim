# from manimlib import*
# class OpeningManimExample(Scene):
#     def construct(self):
#         intro_words = Text("""
#             The original motivation for manim was to
#             better illustrate mathematical functions
#             as transformations.
#         """,font="Arial", font_size=24)
#         intro_words.to_edge(UP)

#         self.play(Write(intro_words))
#         self.wait(2)

#         # Linear transform
#         grid = NumberPlane((-10, 10), (-5, 5))
#         matrix = [[1, 1], [0, 1]]
#         linear_transform_words = VGroup(
#             Text("This is what the matrix"),
#             IntegerMatrix(matrix),
#             Text("looks like")
#         )
#         linear_transform_words.arrange(RIGHT)
#         linear_transform_words.to_edge(UP)
#         linear_transform_words.set_stroke(GREY_A, 10,behind = True)

#         self.play(
#             ShowCreation(grid),
#             FadeTransform(intro_words, linear_transform_words)
#         )
#         self.wait()
#         self.play(grid.animate.apply_matrix(matrix), run_time=3)
#         self.wait()
#         title_sub_1 = Tex(
#             r"F_\text{叫我胡戈就好}=ma",  # 长破折号 \textemdash  #Latex
#             font_size=50,
#             color=YELLOW
#         ).set_color(RED)
#         self.play(Write(title_sub_1))
#         # Complex map
#         c_grid = ComplexPlane()
#         moving_c_grid = c_grid.copy()
#         moving_c_grid.prepare_for_nonlinear_transform()
#         c_grid.set_stroke(BLUE_E, 1)
#         c_grid.add_coordinate_labels(font_size=24)
#         complex_map_words = TexText("""
#             Or thinking of the plane as $\\mathds{C}$,\\\\
#             this is the map $z \\rightarrow z^2$
#         """)
#         complex_map_words.to_corner(UR)
#         complex_map_words.set_stroke(BLACK, 5)

#         self.play(
#             FadeOut(grid),
#             Write(c_grid, run_time=3),
#             FadeIn(moving_c_grid),
#             FadeTransform(linear_transform_words, complex_map_words),
#         )
#         self.wait()
#         self.play(
#             moving_c_grid.animate.apply_complex_function(lambda z: z**2),
#             run_time=6,
#         )
#         self.wait(2)
# test3.py (for ManimGL)
# from manimlib import *

# class TransformerCircuit(Scene):
#     def construct(self):
#         tran = Tex(r"""
#             \begin{circuitikz}
#                 \draw
#                 (0,0) to[sV, l=$V_1$] (0,3) -- (1,3)
#                 to[L, l_=$N_1$] (1,0) -- (0,0)
#                 (2,0) -- (2,3)
#                 to[L, l=$N_2$] (3,3) -- (3,0) -- (2,0);
#             \end{circuitikz}
#         """, font_size=60)
#         tran.set_color(YELLOW)
#         tran.set_stroke(width=3)
#         self.play(Write(tran),run_time=2)
#         self.add(tran)
#         self.wait(2)
from manimlib import *

class TransformerCircuitWithCurrent(Scene):
    def construct(self):
        # The original circuit (rendered with circuitikz via Tex)
        tran = Tex(r"""
            \begin{circuitikz}
                \draw
                (0,0) to[sV, l=$V_1$] (0,3) -- (1,3)
                to[L, l_=$N_1$] (1,0) -- (0,0)
                (2,0) to[L, l=$N_2$](2,3) -- (3,3)
                -- (3,0) -- (2,0);
            \end{circuitikz}
        """, font_size=60)
        tran.set_color(YELLOW)
        tran.set_stroke(width=3)

        # 辅助函数：在 tran 的边界框上按比例取点
        def bbox_point(mobj, fx, fy):
            left = mobj.get_left()[0]
            right = mobj.get_right()[0]
            bottom = mobj.get_bottom()[1]
            top = mobj.get_top()[1]
            x = left + fx * (right - left)
            y = bottom + fy * (top - bottom)
            return np.array([x, y, 0])

        # Primary loop path (using relative coordinates in the bounding box)
        p0 = bbox_point(tran, 0.24, 0.00)
        p1 = bbox_point(tran, 0.24, 1.00)
        p2 = bbox_point(tran, 0.52, 1.00)
        p3 = bbox_point(tran, 0.52, 0.00)

        primary_path = VMobject()
        primary_path.set_points_as_corners([p0, p1, p2, p3, p0])
        primary_path.close_path()
        primary_path.set_stroke(width=0)

        # Secondary loop path
        s0 = bbox_point(tran, 0.72, 0.00)
        s1 = bbox_point(tran, 0.72, 1.00)
        s2 = bbox_point(tran, 1.00, 1.00)
        s3 = bbox_point(tran, 1.00, 0.00)

        secondary_path = VMobject()
        secondary_path.set_points_as_corners([s0, s1, s2, s3, s0])
        secondary_path.close_path()
        secondary_path.set_stroke(width=0)

        # Dots that represent current (one for each loop)
        dot_primary = Dot(radius=0.08).set_color(RED)
        dot_secondary = Dot(radius=0.08).set_color(BLUE)

        # Trackers to drive motion along the path (0..1)
        t1 = ValueTracker(0)
        t2 = ValueTracker(0)

        # Updaters place the dots on path according to tracker
        dot_primary.add_updater(lambda d: d.move_to(primary_path.point_from_proportion(t1.get_value() % 1)))
        dot_secondary.add_updater(lambda d: d.move_to(secondary_path.point_from_proportion(t2.get_value() % 1)))

        # Small arrowheads to indicate instantaneous direction
        arrow_primary = always_redraw(lambda: Arrow(
            start=primary_path.point_from_proportion((t1.get_value()-0.02) % 1),
            end=primary_path.point_from_proportion(t1.get_value() % 1),
            buff=0,
            stroke_width=3
        ).set_opacity(0.6))

        arrow_secondary = always_redraw(lambda: Arrow(
            start=secondary_path.point_from_proportion((t2.get_value()-0.02) % 1),
            end=secondary_path.point_from_proportion(t2.get_value() % 1),
            buff=0,
            stroke_width=3
        ).set_opacity(0.6))

        # Legends
        legend_p = Tex("Primary\\text{一次侧}", font_size=36).next_to(tran, DOWN+LEFT).set_color(RED)
        legend_s = Tex("Secondary\\text{二次侧}", font_size=36).next_to(tran, DOWN+RIGHT).set_color(BLUE)

        # Add everything to scene
        self.add(tran, primary_path, secondary_path, dot_primary, dot_secondary, arrow_primary, arrow_secondary, legend_p, legend_s)

        # Animate AC-like oscillation
        self.play(
        t1.animate.set_value(1),
        t2.animate.set_value(1),
        run_time=2,
        rate_func=linear
            )

        # self.play(t1.animate.set_value(0), t2.animate.set_value(0.5), run_time=2, rate_func=linear)
        # self.play(t1.animate.set_value(1), t2.animate.set_value(2), run_time=1.5, rate_func=linear)
        # self.play(t1.animate.set_value(0), t2.animate.set_value(0.5), run_time=1.5, rate_func=linear)

        self.wait(2)

# Usage: manimgl manimgl_transformer_current.py TransformerCircuitWithCurrent
