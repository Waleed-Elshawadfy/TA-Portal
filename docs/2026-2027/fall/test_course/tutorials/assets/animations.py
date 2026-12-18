from manim import *
import numpy as np


class gain(Scene):
    config.background_color = WHITE

    # config.frame_rate = 15
    # config.pixel_height = 480
    # config.pixel_width = 854
    def construct(self):
        vt = ValueTracker(1)

        t2 = MathTex(r"\text{Gain} = \frac{A_g}{A_o}", color=BLACK)
        t3 = MathTex(r"\text{Gain (dB)} = 20 \log_{10} \frac{A_g}{A_o}", color=BLACK)

        tgroup = (
            VGroup(t2, t3)
            .arrange(DOWN, aligned_edge=LEFT)
            .shift(DOWN * 2.6 + LEFT * 3.6)
            .set_color(BLACK)
        )
        # a = always_redraw(lambda: DecimalNumber(vt.get_value(), num_decimal_places=2).set_color(BLUE).next_to(t,RIGHT))

        ax = Axes(
            x_range=[0, 2, 1],
            y_range=[-4, 4, 1],
            x_length=10,
            axis_config={"color": BLACK},
        ).to_corner(LEFT, buff=0.5)
        ax_labels = ax.get_axis_labels(x_label="time", y_label="Amplitude").set_color(
            BLACK
        )

        sin = always_redraw(
            lambda: ax.plot(
                lambda x: vt.get_value() * np.sin(2 * np.pi * x), color=ORANGE
            ).set_z_index(1)
        )
        sin2 = ax.plot(lambda x: np.sin(2 * np.pi * x), color=GRAY)

        ar1 = Arrow(
            start=ax.c2p(1.25, 0),
            end=ax.c2p(1.25, vt.get_value()),
            buff=0,
            color=ORANGE,
        )

        ao = (
            MathTex(r"A_o = 1", color=BLACK)
            .next_to(ar1.get_end(), RIGHT)
            .set_color(ORANGE)
        )

        ar2 = always_redraw(
            lambda: Arrow(
                start=ax.c2p(1.25, 0),
                end=ax.c2p(1.25, vt.get_value()),
                buff=0,
                color=ORANGE,
            )
        )

        ag = always_redraw(
            lambda: (
                MathTex(r"A_g = " + str(round(vt.get_value(), 2)), color=BLACK)
                .next_to(ar2.get_end(), RIGHT)
                .set_color(ORANGE)
            )
        )

        self.play(Create(ax), Create(sin), Create(ax_labels), Create(sin2))

        self.play(Create(t2), Create(t3))

        self.wait(1)

        self.play(Create(ar1), Create(ao), Create(ar2), Write(ag))

        self.play(vt.animate.set_value(4), run_time=4, rate_func=linear)
        self.wait(1)


class phase(Scene):
    def construct(self):
        vt = ValueTracker(0)

        ax = Axes(
            x_range=[0, 2, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            axis_config={"color": BLACK},
        ).to_corner(LEFT, buff=0.5)
        ax_labels = ax.get_axis_labels(x_label="time", y_label="Amplitude").set_color(
            BLACK
        )

        sin1 = always_redraw(
            lambda: ax.plot(lambda x: np.sin(2 * np.pi * x), color=GRAY)
        )
        sin2 = always_redraw(
            lambda: ax.plot(
                lambda x: np.sin(2 * np.pi * x + vt.get_value()), color=BLUE
            )
        )

        ar = always_redraw(
            lambda: Arrow(
                start=ax.c2p(1.25, np.sin(2 * np.pi * 1.25)),
                end=ax.c2p(1.25 - vt.get_value() / (2 * np.pi), 1),
                buff=0,
                color=BLUE,
            )
        )
        ag = always_redraw(
            lambda: (
                MathTex(
                    r"\phi = " + str(round(vt.get_value() * 180 / np.pi, 2)),
                    color=BLACK,
                )
                .next_to(ar.get_end(), UP)
                .set_color(BLUE)
            )
        )

        self.play(Create(ax), Create(sin1), Create(sin2), Create(ax_labels))

        self.play(Create(ar), Write(ag))

        self.wait(1)

        self.play(vt.animate.set_value(2 * np.pi), run_time=6, rate_func=linear)
        self.wait(1)


class systemonphaseandgain(Scene):
    def construct(self):
        system = Square(fill_color=BLUE, fill_opacity=0.5, color=BLACK)
        system_text = MathTex(r"\text{System}", color=BLACK).move_to(
            system.get_center()
        )
        arrow1 = Arrow(start=RIGHT, end=RIGHT * 2, color=BLACK)
        arrow2 = Arrow(start=LEFT * 2, end=LEFT, color=BLACK)

        in_text = MathTex(r"\text{Input } x(t)", color=BLACK).shift(
            LEFT * 4.5 + DOWN * 2
        )
        out_text = MathTex(r"\text{Output } y(t)", color=BLACK).shift(
            RIGHT * 4.5 + DOWN * 2
        )

        ax1 = Axes(
            x_range=[0, 2, 1],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(LEFT, buff=0.5)

        ax2 = Axes(
            x_range=[0, 2, 1],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(RIGHT, buff=0.5)

        self.add(system, system_text, arrow1, arrow2, in_text, out_text, ax1, ax2)

        a_out = np.array([2, 1.5, 1, 0.5, 0.1])
        f = np.array([1, 2, 4, 8, 16])
        phases = np.array([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi])
        colors = [RED, BLUE, GREEN, YELLOW, ORANGE]

        # inputs_group = VGroup()
        # outputs_group = VGroup()
        for i in range(5):
            input_sin = ax1.plot(
                lambda x: np.sin(2 * np.pi * f[i] * x), x_range=[0, 2, 0.001]
            ).set_color(colors[i])
            output_sin = ax2.plot(
                lambda x: a_out[i] * np.sin(2 * np.pi * f[i] * x + phases[i]),
                x_range=[0, 2, 0.001],
            ).set_color(colors[i])
            # inputs_group.add(input_sin)
            # outputs_group.add(output_sin)

            self.play(Create(input_sin))
            self.play(Create(output_sin))
            self.wait(0.5)
            self.play(Uncreate(input_sin), Uncreate(output_sin))
            self.wait(0.5)

        # self.add(inputs_group,outputs_group)


class GainPlot(Scene):
    def construct(self):

        ax = Axes(
            x_range=[-1, 5, 1],
            y_range=[-20, 30, 10],
            x_axis_config={
                "scaling": LogBase(),
                "include_numbers": True,
                "numbers_to_include": [
                    0.1,
                    1,
                    10,
                    100,
                    1000,
                    10000,
                ],  # Labels for log scale
            },
            y_axis_config={
                "include_numbers": True,
            },
            axis_config={"tip_shape": StealthTip, "tip_width": 0.2, "tip_height": 0.2},
        ).set_color(BLACK)
        ax_labels = ax.get_axis_labels(
            x_label="frequency (Hz)", y_label="Gain (dB)"
        ).set_color(BLACK)

        wc = 10

        gain_graph = ax.plot(
            lambda x: 20 * np.log10(10 / (1 + (x / wc) ** 2) ** 0.5), x_range=[-1, 3]
        ).set_color(ORANGE)

        gain_arrow = Arrow(start=ax.c2p(1, 0), end=ax.c2p(1, 20), buff=0, color=BLUE)
        gain_text = (
            Tex("Amplification")
            .next_to(gain_arrow.get_start(), DOWN, buff=0.6)
            .set_color(BLUE)
        )

        unity_indicator = Dot(point=ax.c2p(100, 0), color=GREEN).scale(1.5)
        unity_text = (
            Tex("Unity Gain").next_to(unity_indicator, DOWN, buff=0.5).set_color(GREEN)
        )

        attu_arrow = Arrow(ax.c2p(600, 0), ax.c2p(600, -15), buff=0, color=RED)
        attu_text = (
            Tex("Attenuation")
            .next_to(attu_arrow.get_start(), UP, buff=0.2)
            .set_color(RED)
        )

        # self.add(ax,ax_labels,gain_graph,gain_arrow,gain_text,unity_indicator,unity_text,attu_arrow,attu_text)

        ## Animations

        self.play(Create(ax), Write(ax_labels))
        self.wait(0.5)
        self.play(Create(gain_graph))

        self.wait()

        self.play(Create(gain_arrow), Write(gain_text))
        self.wait(0.5)
        self.play(Create(unity_indicator), Write(unity_text))
        self.wait(0.5)
        self.play(Create(attu_arrow), Write(attu_text))
        self.wait(0.5)


class GainPlotAnimation(Scene):
    def construct(self):

        ax = (
            Axes(
                x_range=[-1, 2, 1],
                y_range=[-20, 30, 10],
                x_length=10,
                y_length=4,
                x_axis_config={
                    "scaling": LogBase(),
                },
                y_axis_config={
                    "include_numbers": True,
                },
                axis_config={
                    "tip_shape": StealthTip,
                    "tip_width": 0.2,
                    "tip_height": 0.2,
                },
            )
            .set_color(BLACK)
            .to_corner(UP, buff=0.5)
            .scale(0.8)
        )
        ax_labels = ax.get_axis_labels(
            x_label="frequency (Hz)", y_label="Gain (dB)"
        ).set_color(BLACK)

        wc = 0.8

        gain_graph = ax.plot(
            lambda x: 20 * np.log10(10 / (1 + (x / wc) ** 2) ** 0.5), x_range=[-1, 1.8]
        ).set_color(ORANGE)

        system = Square(fill_color=BLUE, fill_opacity=0.5, color=BLACK).shift(DOWN * 2)
        system_text = MathTex(r"\text{System}", color=BLACK).move_to(
            system.get_center()
        )
        arrow1 = Arrow(start=DOWN * 2 + RIGHT, end=DOWN * 2 + RIGHT * 2, color=BLACK)
        arrow2 = Arrow(start=DOWN * 2 + LEFT * 2, end=DOWN * 2 + LEFT, color=BLACK)

        in_text = MathTex(r"\text{Input } x(t)", color=BLACK).shift(
            LEFT * 4.5 + DOWN * 3.5
        )
        out_text = MathTex(r"\text{Output } y(t)", color=BLACK).shift(
            RIGHT * 4.5 + DOWN * 3.5
        )

        x_max = 0.3
        ax1 = Axes(
            x_range=[0, x_max, 1],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(DL, buff=0.5)

        ax2 = Axes(
            x_range=[0, x_max, 1],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(DR, buff=0.5)

        self.add(system, system_text, arrow1, arrow2, in_text, out_text, ax1, ax2)

        vt = ValueTracker(0.1)

        dot = always_redraw(
            lambda: Dot(
                ax.c2p(
                    10 ** (vt.get_value()),
                    20 * np.log10(10 / (1 + (10 ** (vt.get_value()) / wc) ** 2) ** 0.5),
                ),
                color=ORANGE,
            ).scale(1.5)
        )

        sin = always_redraw(
            lambda: ax1.plot(
                lambda x: np.sin(2 * np.pi * (10 ** vt.get_value() + 2) * x),
                x_range=[0, x_max, 0.001],
            ).set_color(BLUE)
        )

        sin_out = always_redraw(
            lambda: ax2.plot(
                lambda x: (
                    10
                    / (1 + (10 ** (vt.get_value()) / wc) ** 2) ** 0.5
                    * np.sin(2 * np.pi * (10 ** (vt.get_value()) + 2) * x)
                ),
                x_range=[0, x_max, 0.001],
            ).set_color(BLUE)
        )

        self.add(ax, ax_labels, gain_graph, dot, sin, sin_out)

        # ## Animations

        # self.play(Create(ax),Write(ax_labels))
        # self.wait(0.5)
        # self.play(Create(gain_graph))

        # self.wait()

        # self.play(Create(gain_arrow),Write(gain_text))
        # self.wait(0.5)
        # self.play(Create(unity_indicator),Write(unity_text))
        # self.wait(0.5)
        # self.play(Create(attu_arrow),Write(attu_text))
        # self.wait(0.5)

        self.play(vt.animate.set_value(1.8), run_time=5, rate_func=linear)


class PhasePlotAnimation(Scene):
    def construct(self):
        system = Square(fill_color=BLUE, fill_opacity=0.5, color=BLACK)
        system_text = MathTex(r"\text{System}", color=BLACK).move_to(
            system.get_center()
        )
        arrow1 = Arrow(start=RIGHT, end=RIGHT * 2, color=BLACK)
        arrow2 = Arrow(start=LEFT * 2, end=LEFT, color=BLACK)

        in_text = MathTex(r"\text{Input } x(t)", color=BLACK).shift(
            LEFT * 4.5 + DOWN * 2
        )
        out_text = MathTex(r"\text{Output } y(t)", color=BLACK).shift(
            RIGHT * 4.5 + DOWN * 2
        )

        ax1 = Axes(
            x_range=[0, 2, 1],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(LEFT, buff=0.5)

        ax2 = Axes(
            x_range=[0, 2, 1],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(RIGHT, buff=0.5)

        self.add(system, system_text, arrow1, arrow2, in_text, out_text, ax1, ax2)

        vt = ValueTracker(1)
        vt2 = ValueTracker(0)

        input_sin = always_redraw(
            lambda: ax1.plot(
                lambda x: np.sin(2 * np.pi * vt.get_value() * x), x_range=[0, 2, 0.001]
            ).set_color(BLACK)
        )
        output_sin = always_redraw(
            lambda: ax2.plot(
                lambda x: np.sin(2 * np.pi * vt.get_value() * x + vt2.get_value()),
                x_range=[0, 2, 0.001],
            ).set_color(BLUE)
        )

        self.add(input_sin, output_sin)

        self.play(
            vt.animate.set_value(4),
            vt2.animate.set_value(-150 * np.pi / 180),
            run_time=5,
            rate_func=linear,
        )


class FourierTransform3D(ThreeDScene):
    def construct(self):
        # Set background to match the white background of the image
        self.camera.background_color = WHITE

        # Colors extracted from the source image
        c_sum = "#1d1d9b"  # Dark Blue for the summed square wave
        c_h1 = "#7b85d4"  # Light Purple/Blue for fundamental
        c_h3 = "#36a64f"  # Green
        c_h5 = "#d82b39"  # Red
        c_h7 = "#e7a731"  # Yellow/Orange
        c_h9 = "#8561a3"  # Purple
        c_h11 = "#50c8e7"  # Cyan

        h_colors = [c_h1, c_h3, c_h5, c_h7, c_h9, c_h11]
        n_vals = [1, 3, 5, 7, 9, 11]

        # Space mappings and dimensions
        x_max = 8.5  # Length of the time axis
        z_vals = [-1.5, -2.9, -4.3, -5.7, -7.1, -8.5]  # Depths for harmonics

        # Offset to center the entire object in the camera view
        shift_vec = RIGHT * (-4.25) + OUT * 4.25 + DOWN * 0.5

        # Match the isometric camera projection
        self.set_camera_orientation(phi=75 * DEGREES, theta=-55 * DEGREES)

        # --- VGroups for organization ---
        planes = VGroup()
        axes = VGroup()
        signals = VGroup()
        freq_stems = VGroup()
        labels = VGroup()

        # 1. Bounding Boxes / Planes
        time_box = Rectangle(width=10, height=5, color=LIGHT_GREY, stroke_width=1)
        time_box.move_to(RIGHT * 4.25 + UP * 0 + OUT * 0)

        freq_box = Rectangle(width=10, height=5, color=LIGHT_GREY, stroke_width=1)
        freq_box.rotate(PI / 2, UP)
        freq_box.move_to(RIGHT * x_max + UP * 0 + OUT * (-4.25))

        planes.add(time_box, freq_box)

        # 2. Main Axes (Time and Frequency Domains)
        t_axis = Line(LEFT * 0.5, RIGHT * 9.0, color=BLACK).add_tip()
        y_axis = Line(DOWN * 2, UP * 2, color=BLACK).add_tip()

        f_z_axis = Line(
            RIGHT * x_max + OUT * 0.5, RIGHT * x_max + OUT * (-9.5), color=BLACK
        ).add_tip()
        f_y_axis = Line(
            RIGHT * x_max + DOWN * 2, RIGHT * x_max + UP * 2, color=BLACK
        ).add_tip()

        axes.add(t_axis, y_axis, f_z_axis, f_y_axis)

        # 3. Harmonics Axes and Signals
        omega_0 = PI / 2  # Set base period T = 4

        for i, n in enumerate(n_vals):
            z = z_vals[i]
            c = h_colors[i]

            # Faint grey timeline for each harmonic
            h_axis = Line(
                OUT * z, RIGHT * x_max + OUT * z, color=LIGHT_GREY, stroke_width=1
            )
            axes.add(h_axis)

            # Harmonic sine wave curve
            curve = ParametricFunction(
                lambda t: np.array(
                    [t, (4 / PI) * (1 / n) * np.sin(n * omega_0 * t), z]
                ),
                t_range=[0, x_max, 0.05],
                color=c,
                stroke_width=2,
            )
            signals.add(curve)

            # Frequency stem and dots mapping to the frequency domain
            amp = (4 / PI) * (1 / n)
            base_pt = RIGHT * x_max + OUT * z
            top_pt = base_pt + UP * amp

            # The first harmonic stem is drawn dashed in the image
            if i == 0:
                stem = DashedLine(base_pt, top_pt, color=c, dash_length=0.1)
            else:
                stem = Line(base_pt, top_pt, color=c)

            dot = Dot3D(top_pt, color=c, radius=0.06)
            base_dot = Dot3D(base_pt, color=BLACK, radius=0.04)
            freq_stems.add(stem, dot, base_dot)

            # Label the fractions (1/T, 3/T, etc.)
            lbl = MathTex(f"\\frac{{{n}}}{{T}}", color=BLACK).scale(0.6)
            lbl.rotate(PI / 2, UP)
            lbl.move_to(base_pt + DOWN * 0.5 + RIGHT * 0.05)
            labels.add(lbl)

            # Small tick marks on the frequency z-axis
            tick = Line(base_pt + DOWN * 0.1, base_pt + UP * 0.1, color=BLACK)
            axes.add(tick)

        # Draw the dashed grey envelope connecting the peaks of the frequency stems
        env_continuous = ParametricFunction(
            lambda n: np.array([x_max, (4 / PI) * (1 / n), -1.5 - (n - 1) * 0.7]),
            t_range=[1, 11, 0.1],
        )
        envelope = DashedVMobject(env_continuous, num_dashes=20, color=LIGHT_GREY)
        freq_stems.add(envelope)

        # 4. Synthesized Sum Signal (Square Wave)
        def sum_func(t):
            return sum((4 / PI) * (1 / n) * np.sin(n * omega_0 * t) for n in n_vals)

        sum_curve = ParametricFunction(
            lambda t: np.array([t, sum_func(t), 0]),
            t_range=[0, x_max, 0.02],
            color=c_sum,
            stroke_width=3,
        )
        signals.add(sum_curve)

        # Ticks for T and 2T on the main time axis
        tick_T = Line(RIGHT * 4 + DOWN * 0.1, RIGHT * 4 + UP * 0.1, color=BLACK)
        tick_2T = Line(RIGHT * 8 + DOWN * 0.1, RIGHT * 8 + UP * 0.1, color=BLACK)
        axes.add(tick_T, tick_2T)

        # 5. Main Labels
        # Left plane labels (Time Domain)
        y_label = MathTex("y", color=BLACK).scale(0.8).move_to(UP * 2.2 + LEFT * 0.3)
        t_label = (
            Tex("$t$ [s]", color=BLACK).scale(0.8).move_to(RIGHT * 9.2 + DOWN * 0.4)
        )
        T_label = MathTex("T", color=BLACK).scale(0.6).move_to(RIGHT * 4 + DOWN * 0.4)
        T2_label = MathTex("2T", color=BLACK).scale(0.6).move_to(RIGHT * 8 + DOWN * 0.4)
        time_domain_label = (
            Tex("Time domain", color=BLACK).scale(0.8).move_to(RIGHT * 4 + DOWN * 2.0)
        )

        # Right plane labels (Frequency Domain)
        bn_label = (
            MathTex("b_n", color=BLACK)
            .scale(0.8)
            .rotate(PI / 2, UP)
            .move_to(RIGHT * x_max + UP * 2.2 + OUT * 0.3)
        )
        freq_domain_label = (
            Tex("Frequency domain", color=BLACK)
            .scale(0.8)
            .rotate(PI / 2, UP)
            .move_to(RIGHT * x_max + DOWN * 2.0 + OUT * (-4.5))
        )

        labels.add(
            y_label,
            t_label,
            T_label,
            T2_label,
            time_domain_label,
            bn_label,
            freq_domain_label,
        )

        # Shift all objects cleanly into the center of the camera
        all_mobjects = VGroup(planes, axes, signals, freq_stems, labels)
        all_mobjects.shift(shift_vec)

        # Add to the scene
        self.add(all_mobjects)
        self.wait(2)


class bodeplotandfouriersignals(Scene):
    def construct(self):
        system = Square(fill_color=BLUE, fill_opacity=0.5, color=BLACK)
        system_text = MathTex(r"\text{System}", color=BLACK).move_to(
            system.get_center()
        )
        arrow1 = Arrow(start=RIGHT, end=RIGHT * 2, color=BLACK)
        arrow2 = Arrow(start=LEFT * 2, end=LEFT, color=BLACK)

        in_text = MathTex(r"\text{Input } x(t)", color=BLACK).shift(
            LEFT * 4.5 + DOWN * 2
        )
        out_text = MathTex(r"\text{Output } y(t)", color=BLACK).shift(
            RIGHT * 4.5 + DOWN * 2
        )

        ax1 = Axes(
            x_range=[0, 0.01, 0.00001],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(LEFT, buff=0.5)

        ax2 = Axes(
            x_range=[0, 2, 1],
            y_range=[-10, 10, 1],
            x_length=4,
            y_length=4,
            axis_config={
                "color": BLACK,
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).to_corner(RIGHT, buff=0.5)

        self.add(system, system_text, arrow1, arrow2, in_text, out_text, ax1, ax2)

        wc = 10
        f1 = 2
        f1_2 = 300

        # gain = 10/(1 + (x/wc)**2)**0.5

        input_sin = ax1.plot(
            lambda x: np.sin(2 * np.pi * f1 * x) + np.sin(2 * np.pi * f1_2 * x),
            x_range=[0, 0.01, 0.00001],
        ).set_color(BLACK)
        output_sin = ax2.plot(
            lambda x: (
                10 / (1 + (2 / wc) ** 2) ** 0.5 * np.sin(2 * np.pi * f1 * x)
                + 10 / (1 + (300 / wc) ** 2) ** 0.5 * np.sin(2 * np.pi * f1_2 * x)
            ),
            x_range=[0, 2, 0.001],
        ).set_color(BLUE)

        self.add(input_sin, output_sin)


class rcoutput(Scene):
    def construct(self):

        f_n = ValueTracker(0.5)
        t_n = np.linspace(0, 5, 1000)

        x_max = 5

        ax_in = (
            Axes(
                x_range=np.array([0, x_max, 0.5]),
                y_range=np.array([-5.5, 5.5, 2]),
                x_length=13,
                y_length=3.5,
                axis_config={
                    "tip_shape": StealthTip,
                    "tip_width": 0.15,
                    "tip_height": 0.15,
                },
            )
            .set_color(BLACK)
            .to_corner(UL)
        )
        ax_in_labels = ax_in.get_axis_labels("t", "Vin(t)").set_color(BLACK)
        self.add(ax_in, ax_in_labels)

        ax_out = (
            Axes(
                x_range=np.array([0, x_max, 0.5]),
                y_range=np.array([-5.5, 5.5, 2]),
                x_length=13,
                y_length=3.5,
                axis_config={
                    "tip_shape": StealthTip,
                    "tip_width": 0.15,
                    "tip_height": 0.15,
                },
            )
            .set_color(BLACK)
            .to_corner(DL)
        )
        ax_out_labels = ax_out.get_axis_labels("t", "Vout(t)").set_color(BLACK)
        self.add(ax_out, ax_out_labels)

        sin_in = always_redraw(
            lambda: ax_in.plot(
                lambda x: 5 * np.sin(2 * np.pi * f_n.get_value() * x),
                color=BLACK,
                x_range=np.array([0, x_max, 0.01]),
            )
        )

        sin_out = always_redraw(
            lambda: ax_out.plot(
                lambda x: (
                    (
                        (
                            np.pi * f_n.get_value()
                            + (
                                -np.pi
                                * f_n.get_value()
                                * np.cos(2 * np.pi * f_n.get_value() * x)
                                + 5 * np.sin(2 * np.pi * f_n.get_value() * x)
                            )
                            * np.exp(10 * x)
                        )
                        * np.exp(-10 * x)
                    )
                    / (0.04 * np.pi**2 * f_n.get_value() ** 2 + 1)
                ),
                color=BLUE,
                x_range=np.array([0, x_max, 0.001]),
            )
        )

        self.add(sin_in)
        self.add(sin_out)

        self.play(f_n.animate.set_value(5), run_time=6, rate_func=linear)


class rcbode(Scene):
    def construct(self):

        f_n = [0.1, 0.2, 0.5, 1, 2, 3, 4]

        # in_signal = 5*np.sin(2 * np.pi * f_n * t_n)

        # out_signal = ( (np.pi *f_n + ( -np.pi * f_n * np.cos(2 * np.pi * f_n * t_n) + 5 * np.sin(2 * np.pi * f_n * t_n) )* np.exp(10*t_n) ) * np.exp(-10*t_n) )/(0.04 * np.pi **2 * f_n**2 +1)

        ax = (
            Axes(
                x_range=[0, 5],
                y_range=[0, 1.5],
                axis_config={
                    "tip_shape": StealthTip,
                    "tip_width": 0.15,
                    "tip_height": 0.15,
                },
            )
            .add_coordinates()
            .set_color(BLACK)
        )
        labels = ax.get_axis_labels("f (Hz)", "gain").set_color(BLACK)

        self.play(Create(ax), Create(labels))

        dots = VGroup()

        for i in range(len(f_n)):
            # out_signal = ( (np.pi *f_n[i] + ( -np.pi * f_n[i] * np.cos(2 * np.pi * f_n[i] * t_n) + 5 * np.sin(2 * np.pi * f_n[i] * t_n) )* np.exp(10*t_n) ) * np.exp(-10*t_n) )/(0.04 * np.pi **2 * f_n[i]**2 +1)
            t_n = 3.25 / f_n[i]

            in_signal = 5 * np.sin(2 * np.pi * f_n[i] * t_n)
            out_signal = (
                (
                    np.pi * f_n[i]
                    + (
                        -np.pi * f_n[i] * np.cos(2 * np.pi * f_n[i] * t_n)
                        + 5 * np.sin(2 * np.pi * f_n[i] * t_n)
                    )
                    * np.exp(10 * t_n)
                )
                * np.exp(-10 * t_n)
            ) / (0.04 * np.pi**2 * f_n[i] ** 2 + 1)
            dif = out_signal / in_signal

            dot = Dot(ax.c2p(np.array([f_n[i], dif, 0]))).set_color(BLUE)
            dots.add(dot)
            self.play(Create(dot))

        # curve = ax.plot(
        #     lambda x : 1/(1 + (x/(2*np.pi/10))**2)**0.5
        # ).set_color(BLACK)

        # self.add(ax,labels,dots)


class rcoutputimg(Scene):
    def construct(self):

        f_n = ValueTracker(5)
        t_n = np.linspace(0, 5, 1000)

        x_max = 15 / f_n.get_value()

        ax_in = Axes(
            x_range=np.array([0, x_max, 0.5]),
            y_range=np.array([-5.5, 5.5, 2]),
            x_length=13,
            y_length=6,
            axis_config={
                "tip_shape": StealthTip,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).set_color(BLACK)
        ax_in_labels = ax_in.get_axis_labels("t", "Vin(t), Vout(t)").set_color(BLACK)
        self.add(ax_in, ax_in_labels)

        ax_out = (
            Axes(
                x_range=np.array([0, x_max, 0.5]),
                y_range=np.array([-5.5, 5.5, 2]),
                x_length=13,
                y_length=3.5,
                axis_config={
                    "tip_shape": StealthTip,
                    "tip_width": 0.15,
                    "tip_height": 0.15,
                },
            )
            .set_color(BLACK)
            .to_corner(DL)
        )
        ax_out_labels = ax_out.get_axis_labels("t", "Vout(t)").set_color(BLACK)
        # self.add(ax_out,ax_out_labels)

        sin_in = always_redraw(
            lambda: ax_in.plot(
                lambda x: 5 * np.sin(2 * np.pi * f_n.get_value() * x),
                color=BLACK,
                x_range=np.array([0, x_max, 0.01]),
            )
        )

        sin_out = always_redraw(
            lambda: ax_in.plot(
                lambda x: (
                    (
                        (
                            np.pi * f_n.get_value()
                            + (
                                -np.pi
                                * f_n.get_value()
                                * np.cos(2 * np.pi * f_n.get_value() * x)
                                + 5 * np.sin(2 * np.pi * f_n.get_value() * x)
                            )
                            * np.exp(10 * x)
                        )
                        * np.exp(-10 * x)
                    )
                    / (0.04 * np.pi**2 * f_n.get_value() ** 2 + 1)
                ),
                color=BLUE,
                x_range=np.array([0, x_max, 0.001]),
            )
        )

        self.add(sin_in)
        self.add(sin_out)

        # self.play(f_n.animate.set_value(5),run_time=6,rate_func=linear)


class Asymptotes(Scene):
    def construct(self):

        axes = Axes(
            x_range=[0, 5],
            y_range=[0, 40],
            x_length=12,
            y_length=6,
            axis_config={"tip_shape": StealthTip, "tip_height": 0.2, "tip_width": 0.2},
        ).set_color(BLACK)

        eq1 = MathTex(r"H(s) = \frac{1}{s+1}")
        zeros_eq = Tex("No zeros")
        poles_eq = MathTex(r"p_1 = 1")

        dashline1 = DashedLine(start=axes.c2p(0, 1), end=axes.c2p(1, 1), color=RED)

        dashline2 = DashedLine(start=axes.c2p(1, 1), end=axes.c2p(5, 0), color=RED)
