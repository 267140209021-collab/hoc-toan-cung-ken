"""Video không lời: khối lập phương = 3 hình chóp bằng nhau  =>  V chóp = 1/3 S h.
Hình 3D tự chiếu bằng numpy (xoay quanh trục đứng), không cần ThreeDScene nên dựng nhanh."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

S = 1.95                       # nửa cạnh hộp
NGHIENG = 0.42                 # góc nhìn từ trên xuống (rad)
TAM = UP * 0.6                 # tâm hình trên màn hình
P = np.array([S, S, S])        # đỉnh chung của 3 hình chóp

# Đáy của 3 chóp = 3 mặt hộp KHÔNG chứa đỉnh P (x = -S, y = -S, z = -S)
DAY = {
    "x": [(-S, -S, -S), (-S, S, -S), (-S, S, S), (-S, -S, S)],
    "y": [(-S, -S, -S), (S, -S, -S), (S, -S, S), (-S, -S, S)],
    "z": [(-S, -S, -S), (S, -S, -S), (S, S, -S), (-S, S, -S)],
}
HUONG = {"x": np.array([-1, 0, 0]), "y": np.array([0, -1, 0]), "z": np.array([0, 0, -1])}
MAU = {"x": XANH, "y": VANG, "z": LUC}

DINH_HOP = [np.array([x, y, z]) for x in (-S, S) for y in (-S, S) for z in (-S, S)]
MAT_HOP = [
    [(-S, -S, -S), (S, -S, -S), (S, S, -S), (-S, S, -S)],
    [(-S, -S, S), (S, -S, S), (S, S, S), (-S, S, S)],
    DAY["x"], [(S, -S, -S), (S, S, -S), (S, S, S), (S, -S, S)],
    DAY["y"], [(-S, S, -S), (S, S, -S), (S, S, S), (-S, S, S)],
]


def chieu(p, goc):
    """Xoay quanh trục z một góc 'goc', nghiêng camera, trả về (điểm màn hình, độ sâu)."""
    x, y, z = p
    x1 = x * np.cos(goc) - y * np.sin(goc)
    y1 = x * np.sin(goc) + y * np.cos(goc)
    man = np.array([x1, z * np.cos(NGHIENG) + y1 * np.sin(NGHIENG), 0]) + TAM
    sau = y1 * np.cos(NGHIENG) - z * np.sin(NGHIENG)
    return man, sau


def mat_chop(k):
    """5 mặt của chóp k: đáy + 4 mặt bên (tam giác)."""
    d = [np.array(v, dtype=float) for v in DAY[k]]
    return [("day", d)] + [("ben", [P, d[i], d[(i + 1) % 4]]) for i in range(4)]


class TheTichChop(KenKhongLoi):

    def noi_dung(self):
        self.goc = ValueTracker(-0.6)
        self.tach = ValueTracker(0.0)      # 0 = ba chóp ghép khít, 1 = tách xa
        self.hop = ValueTracker(1.0)       # độ đậm khung hộp
        self.chop = ValueTracker(0.0)      # độ đậm 3 chóp
        self.sang_day = ValueTracker(0.0)  # làm sáng các đáy

        # ---------- Câu hỏi mở đầu ----------
        ct = tex(r"V=\tfrac{1}{3}\,S\cdot h", co=70).move_to(UP * 2.0)
        self.play(Write(ct), run_time=0.9)
        hoi = chu("1/3 ở đâu ra?", co=64, mau=VANG, dam=True).move_to(DOWN * 0.4)
        self.hien(hoi, am="bup")
        self.cho(2.0)
        self.sang()

        # ---------- Khối lập phương xoay ----------
        hinh = always_redraw(self.ve)
        self.add(hinh)
        tieu = chu("Một khối lập phương", co=52, dam=True).move_to(UP * 5.6)
        self.hien(tieu, am="pop")
        self.play(self.goc.animate.set_value(0.3), run_time=2.2, rate_func=linear)

        diem = always_redraw(lambda: Dot(chieu(P, self.goc.get_value())[0], radius=0.13, color=VANG))
        self.play(FadeOut(tieu, shift=UP * 0.2), run_time=0.3)
        tieu = chu("Chọn một đỉnh", co=52, dam=True).move_to(UP * 5.6)
        self.am("pop")
        self.play(FadeIn(tieu, shift=UP * 0.2), FadeIn(diem, scale=2), run_time=0.5)
        self.play(self.goc.animate.set_value(0.7), run_time=1.4, rate_func=linear)

        # ---------- Nối đỉnh với 3 mặt đối diện ----------
        self.play(FadeOut(tieu, shift=UP * 0.2), run_time=0.3)
        tieu = khoi(["Nối đỉnh đó với", "3 mặt không chứa nó"], co=48, dam=True).move_to(UP * 5.4)
        self.am("sot")
        self.play(FadeIn(tieu, shift=UP * 0.2), self.chop.animate.set_value(1.0),
                  self.hop.animate.set_value(0.35),
                  self.goc.animate.set_value(1.2), run_time=1.6, rate_func=linear)
        self.play(self.goc.animate.set_value(1.6), run_time=1.2, rate_func=linear)

        # ---------- Tách ra ----------
        self.play(FadeOut(tieu, shift=UP * 0.2), run_time=0.3)
        tieu = chu("Được 3 hình chóp", co=54, mau=VANG, dam=True).move_to(UP * 5.6)
        self.am("vut")
        self.play(FadeIn(tieu, shift=UP * 0.2), FadeOut(diem), self.hop.animate.set_value(0.0),
                  self.tach.animate.set_value(1.0), self.goc.animate.set_value(2.3),
                  run_time=1.6, rate_func=smooth)
        self.play(self.goc.animate.set_value(3.3), run_time=2.2, rate_func=linear)

        # ---------- Vì sao giống hệt nhau ----------
        y1 = chu("Đáy: một mặt của hộp", co=44).move_to(DOWN * 3.6)
        y2 = chu("Chiều cao: đúng bằng cạnh hộp", co=44).move_to(DOWN * 4.5)
        self.am("pop")
        self.play(FadeIn(y1, shift=UP * 0.2), self.sang_day.animate.set_value(1.0),
                  self.goc.animate.set_value(3.8), run_time=1.0, rate_func=linear)
        self.am("pop")
        self.play(FadeIn(y2, shift=UP * 0.2), self.sang_day.animate.set_value(0.0),
                  self.goc.animate.set_value(4.4), run_time=1.2, rate_func=linear)
        self.play(self.goc.animate.set_value(5.0), run_time=1.3, rate_func=linear)
        self.play(FadeOut(tieu, shift=UP * 0.2), run_time=0.3)
        tieu = chu("3 chóp giống hệt nhau", co=54, mau=VANG, dam=True).move_to(UP * 5.6)
        self.am("ding")
        self.play(FadeIn(tieu, shift=UP * 0.2), self.goc.animate.set_value(5.4), run_time=0.8,
                  rate_func=linear)
        self.play(self.goc.animate.set_value(6.0), run_time=1.4, rate_func=linear)

        # ---------- Ghép lại ----------
        self.play(FadeOut(y1), FadeOut(y2), FadeOut(tieu, shift=UP * 0.2), run_time=0.3)
        tieu = chu("Ghép lại: vừa khít 1 hộp", co=52, dam=True).move_to(UP * 5.6)
        self.am("lach_cach")
        self.play(FadeIn(tieu, shift=UP * 0.2), self.tach.animate.set_value(0.0),
                  self.hop.animate.set_value(1.0), self.goc.animate.set_value(6.8),
                  run_time=1.6, rate_func=smooth)
        self.play(self.goc.animate.set_value(7.4), run_time=1.0, rate_func=linear)

        pt1 = tex(r"3\,V_{\text{1}}=V_{\text{h}}=S\cdot h", co=50).move_to(DOWN * 3.0)
        self.play(Write(pt1), self.goc.animate.set_value(7.9), run_time=1.0, rate_func=linear)
        pt2 = tex(r"V_{\text{1}}=\tfrac{1}{3}\,S\cdot h", co=62, mau=VANG).move_to(DOWN * 4.4)
        self.am("ding")
        self.play(Write(pt2), self.goc.animate.set_value(8.5), run_time=1.0, rate_func=linear)
        khung = SurroundingRectangle(pt2, color=VANG, buff=0.2, corner_radius=0.1)
        self.play(Create(khung), self.goc.animate.set_value(9.1), run_time=0.8, rate_func=linear)
        self.play(self.goc.animate.set_value(10.0), run_time=2.2, rate_func=linear)

        hinh.clear_updaters()
        self.ket_hoi(["Thể tích hình nón", "có 1/3 không?", "Vì sao?"])

    # ---------- vẽ một khung hình 3D ----------
    def ve(self):
        goc = self.goc.get_value()
        tach = self.tach.get_value()
        do_hop = self.hop.get_value()
        do_chop = self.chop.get_value()
        sang = self.sang_day.get_value()
        mat = []   # (độ sâu, mobject)

        if do_chop > 0.01:
            for k in ("x", "y", "z"):
                dich = HUONG[k] * 1.1 * tach
                for loai, dinh in mat_chop(k):
                    pts = [chieu(np.array(v) + dich, goc) for v in dinh]
                    sau = np.mean([s for _, s in pts])
                    do = 0.55 if loai == "ben" else 0.7 + 0.25 * sang
                    m = Polygon(*[p for p, _ in pts], stroke_color=TRANG, stroke_width=2.2,
                                stroke_opacity=do_chop, fill_color=MAU[k],
                                fill_opacity=do * do_chop)
                    mat.append((sau, m))
        if do_hop > 0.01:
            for dinh in MAT_HOP:
                pts = [chieu(np.array(v, dtype=float), goc) for v in dinh]
                sau = np.mean([s for _, s in pts])
                m = Polygon(*[p for p, _ in pts], stroke_color=TRANG, stroke_width=3,
                            stroke_opacity=do_hop, fill_color=XANH,
                            fill_opacity=0.10 * do_hop * (1 - do_chop))
                mat.append((sau + 0.001, m))
        mat.sort(key=lambda t: -t[0])          # vẽ mặt xa trước
        return VGroup(*[m for _, m in mat])
