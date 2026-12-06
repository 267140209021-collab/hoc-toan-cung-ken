"""Thử dựng 3D thật: hai ống trụ cắt nhau vuông góc, cắt lát hình vuông, xếp thành khối."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

R = 1.8


class Thu3D(ThreeDScene):
    def chu_co_dinh(self, m):
        self.add_fixed_in_frame_mobjects(m)
        return m

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES, zoom=1.0)
        tieu = khoi(["Hai ống trụ", "cắt nhau vuông góc"], co=52, dam=True).to_edge(UP, buff=1.0)
        self.chu_co_dinh(tieu)
        self.play(FadeIn(tieu), run_time=0.5)

        # ống 1: trục Ox, ống 2: trục Oy
        ong1 = Cylinder(radius=R, height=6, direction=RIGHT, resolution=(24, 24),
                        fill_color=XANH, fill_opacity=0.25, stroke_width=0.4, stroke_color=XANH,
                        checkerboard_colors=False)
        ong2 = Cylinder(radius=R, height=6, direction=UP, resolution=(24, 24),
                        fill_color="#FF9D5C", fill_opacity=0.25, stroke_width=0.4, stroke_color="#FF9D5C",
                        checkerboard_colors=False)
        self.play(Create(ong1), run_time=1.2)
        self.play(Create(ong2), run_time=1.2)
        self.begin_ambient_camera_rotation(rate=0.25)
        self.wait(2)

        # mặt phẳng cắt trượt theo Oz, thiết diện là hình vuông
        z = ValueTracker(-R + 0.01)

        def mat_cat():
            h = z.get_value()
            return Square(side_length=5.2, fill_color=TRANG, fill_opacity=0.08, stroke_color=TRANG,
                          stroke_width=1.5).move_to([0, 0, h])

        def thiet_dien():
            h = z.get_value()
            a = 2 * np.sqrt(max(R * R - h * h, 0))
            return Square(side_length=max(a, 0.01), fill_color=VANG, fill_opacity=0.85,
                          stroke_color=VANG, stroke_width=3).move_to([0, 0, h])

        mp = always_redraw(mat_cat)
        td = always_redraw(thiet_dien)
        nhan = chu("thiết diện: hình vuông", co=46, mau=VANG, dam=True).to_edge(DOWN, buff=1.6)
        self.chu_co_dinh(nhan)
        self.add(mp, td)
        self.play(FadeIn(nhan), z.animate.set_value(0), run_time=2.0)
        self.play(z.animate.set_value(R - 0.01), run_time=2.0)
        self.play(z.animate.set_value(-R + 0.01), run_time=3.0)
        self.remove(mp, td)

        # xếp các lát vuông thành khối
        n = 24
        lat = VGroup()
        for i in range(n):
            h = -R + (i + 0.5) * 2 * R / n
            a = 2 * np.sqrt(R * R - h * h)
            lat.add(Prism(dimensions=[a, a, 2 * R / n * 0.96], fill_color=VANG, fill_opacity=0.9,
                          stroke_width=0.5, stroke_color=NEN).move_to([0, 0, h]))
        self.play(FadeOut(nhan), run_time=0.3)
        nhan2 = chu("cộng các lát lại", co=46, mau=VANG, dam=True).to_edge(DOWN, buff=1.6)
        self.chu_co_dinh(nhan2)
        self.play(FadeIn(nhan2), LaggedStart(*[FadeIn(l, shift=OUT * 0.3) for l in lat], lag_ratio=0.08),
                  run_time=3.0)
        self.play(ong1.animate.set_fill(opacity=0.05).set_stroke(opacity=0.1),
                  ong2.animate.set_fill(opacity=0.05).set_stroke(opacity=0.1), run_time=1.0)
        ct = tex(r"V=\int_{-R}^{R}4(R^2-z^2)\,dz=\frac{16}{3}R^3", co=46, mau=VANG).to_edge(DOWN, buff=0.8)
        self.chu_co_dinh(ct)
        self.play(FadeOut(nhan2), Write(ct), run_time=1.2)
        self.wait(5)
