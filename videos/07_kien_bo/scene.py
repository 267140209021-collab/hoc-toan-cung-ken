"""Video 7: Con kiến bò trên khối lập phương — đường ngắn nhất bằng cách trải phẳng."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

C = 3.0                          # cạnh hộp trên màn hình
TAM = np.array([0, 1.2, 0])      # tâm hình trên màn hình

A = np.array([0., 0., 0.])       # con kiến xuất phát
G = np.array([1., 1., 1.])       # góc đối diện
DINH = [np.array([x, y, z], dtype=float) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
MAT = {
    "duoi": [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)],
    "tren": [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
    "truoc": [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)],
    "sau": [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
    "trai": [(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)],
    "phai": [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
}

# Các đường đi (toạ độ trong hộp đơn vị)
CANH = [A, np.array([1., 0, 0]), np.array([1., 0, 1]), G]
CHEO = [A, np.array([1., 0, 1]), G]
NGAN = [A, np.array([0.5, 0, 1]), G]
# 6 đường ngắn nhất: qua trung điểm 6 cạnh không chứa A và không chứa G
TRUNG_DIEM = [np.array(p, dtype=float) for p in
              [(0.5, 0, 1), (1, 0, 0.5), (1, 0.5, 0), (0.5, 1, 0), (0, 1, 0.5), (0, 0.5, 1)]]


class KienBo(KenVideo):

    # ------------------------------------------------------------ chiếu 3D
    def chieu(self, p):
        """Điểm 3D (hộp đơn vị) -> (điểm màn hình, độ sâu). Mặt trên có thể đang lật lên."""
        p = np.array(p, dtype=float)
        b = self.mo.get_value() * PI / 2
        if p[2] > 1 - 1e-6:                      # mặt trên lật quanh cạnh y = 0, z = 1
            y = p[1]
            p = np.array([p[0], y * np.cos(b), 1 + y * np.sin(b)])
        q = (p - np.array([0.5, 0.5, 0.5 + 0.5 * self.mo.get_value()])) * C
        g, n = self.goc.get_value(), self.nghieng.get_value()
        x1 = q[0] * np.cos(g) - q[1] * np.sin(g)
        y1 = q[0] * np.sin(g) + q[1] * np.cos(g)
        man = np.array([x1, q[2] * np.cos(n) + y1 * np.sin(n), 0]) + TAM
        return man, y1 * np.cos(n) - q[2] * np.sin(n)

    def ve_hop(self):
        mat = []
        mo = self.an_khac.get_value()
        for ten, dinh in MAT.items():
            pts = [self.chieu(v) for v in dinh]
            sau = np.mean([s for _, s in pts])
            chinh = ten in ("truoc", "tren")
            do = 1.0 if chinh else 1 - mo
            if do < 0.02:
                continue
            nen = 0.22 if not chinh else 0.22 + 0.25 * mo
            mat.append((sau, Polygon(*[p for p, _ in pts], stroke_color=TRANG, stroke_width=3,
                                     stroke_opacity=do, fill_color=XANH, fill_opacity=nen * do)))
        mat.sort(key=lambda u: -u[0])
        g = VGroup(*[m for _, m in mat])
        g.add(Dot(self.chieu(A)[0], radius=0.14, color=LUC),
              Dot(self.chieu(G)[0], radius=0.14, color=DO))
        return g

    def duong(self, diem, mau, tien=None, rong=7):
        """Đường gấp khúc trên mặt hộp, luôn bám theo hình khi xoay/lật. tien: ValueTracker 0..1."""
        def ve():
            pts = []
            for a, b in zip(diem[:-1], diem[1:]):
                for s in np.linspace(0, 1, 12):
                    pts.append(self.chieu(a + (b - a) * s)[0])
            m = VMobject(stroke_color=mau, stroke_width=rong).set_points_as_corners(pts)
            if tien is not None:
                k = tien.get_value()
                if k < 1:
                    m.pointwise_become_partial(m.copy(), 0, max(k, 1e-3))
            return m
        return always_redraw(ve)

    def chay(self, diem, mau, run_time):
        t = ValueTracker(0.0)
        m = self.duong(diem, mau, t)
        self.add(m)
        self.am("tick")
        self.play(t.animate.set_value(1.0), run_time=run_time, rate_func=linear)
        return m

    # ------------------------------------------------------------ nội dung
    def noi_dung(self):
        self.goc = ValueTracker(-0.55)
        self.nghieng = ValueTracker(0.45)
        self.mo = ValueTracker(0.0)
        self.an_khac = ValueTracker(0.0)
        hop = always_redraw(self.ve_hop)

        tieu = khoi(["Con kiến muốn bò", "tới góc đối diện"], co=52, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am=None)
        self.play(FadeIn(hop), self.goc.animate.set_value(-0.45), run_time=0.6)
        self.play(self.goc.animate.set_value(-0.35), run_time=1.6, rate_func=linear)

        self.den("s02")
        self.play(FadeOut(tieu, shift=UP * 0.2), run_time=0.2)
        tieu = chu("Đường nào ngắn nhất?", co=56, mau=VANG, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am="bup", run_time=0.3)

        self.den("s03")
        canh = chu("cạnh = 1 m", co=44, mau=XAM).move_to(DOWN * 3.3)
        self.hien(canh, am=None, run_time=0.3)

        # Cách 1: theo cạnh
        self.den("s04")
        d1 = self.chay(CANH, XAM, 1.8)
        self.den("s05")
        k1 = VGroup(chu("Theo cạnh:", co=44), tex("3", co=52)).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.3)
        self.play(FadeOut(canh), run_time=0.2)
        self.hien(k1, am="pop", run_time=0.3)

        # Cách 2: chéo một mặt + một cạnh
        self.den("s07")
        d2 = self.chay(CHEO, XANH, 1.6)
        self.den("s08")
        k2 = VGroup(chu("Chéo + cạnh:", co=44, mau=XANH), tex(r"\sqrt2+1\approx 2{,}41", co=46, mau=XANH)
                    ).arrange(RIGHT, buff=0.25)
        k2.scale_to_fit_width(min(k2.width, 7.6)).move_to(DOWN * 4.4)
        self.hien(k2, am="ding", run_time=0.3)

        self.den("s10")
        self.play(FadeOut(tieu), run_time=0.2)
        tieu = chu("Vẫn còn ngắn hơn!", co=58, mau=DO, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am="bup", run_time=0.3)

        # Trải hai mặt ra
        self.den("s11")
        self.play(FadeOut(VGroup(k1, k2, tieu)), FadeOut(d1), FadeOut(d2), run_time=0.3)
        tieu = chu("Trải 2 mặt ra phẳng", co=54, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am=None, run_time=0.3)
        self.den("s11", 0.4)
        self.am("sot")
        self.play(self.an_khac.animate.set_value(1.0), run_time=0.6)
        self.play(self.mo.animate.set_value(1.0), self.goc.animate.set_value(0.0),
                  self.nghieng.animate.set_value(0.0), run_time=1.8, rate_func=smooth)

        self.den("s12")
        day = Line(self.chieu(A)[0], self.chieu([1, 0, 0])[0])
        cao = Line(self.chieu(A)[0], self.chieu([0, 1, 1])[0])   # (0,1,1) đã lật thành (0,0,2)
        b1 = Brace(day, DOWN, color=TRANG)
        b2 = Brace(cao, LEFT, color=TRANG)
        t1 = tex("1", co=44).next_to(b1, DOWN, buff=0.1)
        t2 = tex("2", co=44).next_to(b2, LEFT, buff=0.1)
        self.play(GrowFromCenter(b1), GrowFromCenter(b2), FadeIn(t1), FadeIn(t2), run_time=0.6)

        self.den("s14")
        d3 = self.chay(NGAN, VANG, 1.0)
        self.den("s15")
        pt = tex(r"\sqrt{2^2+1^2}=\sqrt5\approx 2{,}24", co=50, mau=VANG).move_to(DOWN * 4.1)
        self.am("ding")
        self.play(Write(pt), run_time=0.9)

        # Gấp lại
        self.den("s16")
        self.play(FadeOut(VGroup(b1, b2, t1, t2, tieu)), run_time=0.3)
        self.am("lach_cach")
        self.play(self.mo.animate.set_value(0.0), self.goc.animate.set_value(-0.4),
                  self.nghieng.animate.set_value(0.45), self.an_khac.animate.set_value(0.0),
                  pt.animate.scale(0.7).move_to(DOWN * 4.6), run_time=1.4, rate_func=smooth)

        self.den("s17")
        td = always_redraw(lambda: Dot(self.chieu(NGAN[1])[0], radius=0.15, color=TRANG))
        self.hien(td, am="pop", run_time=0.3)
        nhan = chu("trung điểm cạnh", co=44, mau=VANG, dam=True).move_to(UP * 5.7)
        self.hien(nhan, am=None, run_time=0.3)

        self.den("s18")
        y_ = khoi(["Nhắm vào giữa cạnh,", "không nhắm vào đỉnh"], co=44).move_to(DOWN * 3.0)
        self.hien(y_, am="pop", run_time=0.3)

        # Đường chéo lúc nãy khi trải ra là đường gãy
        self.den("s19")
        self.play(FadeOut(VGroup(y_, nhan, td)), run_time=0.3)
        d2 = self.duong(CHEO, XANH)
        self.play(FadeIn(d2), run_time=0.3)
        self.play(self.an_khac.animate.set_value(1.0), self.mo.animate.set_value(1.0),
                  self.goc.animate.set_value(0.0), self.nghieng.animate.set_value(0.0),
                  run_time=1.4, rate_func=smooth)
        gay = chu("đường gãy", co=46, mau=XANH, dam=True).move_to(UP * 5.7)
        self.hien(gay, am="pop", run_time=0.3)
        self.den("s20")
        ss = VGroup(chu("đường gãy", co=46, mau=XANH), tex(">", co=50), chu("đoạn thẳng", co=46, mau=VANG)
                    ).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.2)
        self.hien(ss, am="bup", run_time=0.3)

        # 6 đường ngắn nhất
        self.den("s22")
        self.play(FadeOut(VGroup(ss, gay, d2)), run_time=0.3)
        self.play(self.mo.animate.set_value(0.0), self.an_khac.animate.set_value(0.0),
                  self.goc.animate.set_value(-0.5), self.nghieng.animate.set_value(0.5), run_time=1.0)
        hoi = chu("Có bao nhiêu đường như vậy?", co=46, dam=True).move_to(UP * 5.7)
        self.hien(hoi, am=None, run_time=0.3)
        self.den("s23")
        mau6 = [VANG, LUC, XANH, DO, "#C59BFF", "#FF9D5C"]
        cac = []
        for m, mau in zip(TRUNG_DIEM[1:], mau6[1:]):
            cac.append(self.chay([A, m, G], mau, 0.45))
        self.den("s24")
        self.play(FadeOut(hoi), run_time=0.2)
        sau = VGroup(chu("6 đường, đều dài", co=46, dam=True), tex(r"\sqrt5", co=54, mau=VANG)
                     ).arrange(RIGHT, buff=0.3).move_to(UP * 5.7)
        self.hien(sau, am="ding", run_time=0.3)
        self.play(self.goc.animate.set_value(0.6), run_time=2.0, rate_func=linear)

        # Bài học
        self.den("s25")
        hop.clear_updaters()
        for m in cac + [d3]:
            m.clear_updaters()
        self.sang()
        bai = khoi(["Đường ngắn nhất", "trên bề mặt một vật?"], co=52, dam=True).move_to(UP * 3.2)
        self.hien(bai, am="pop")
        self.den("s26", 0.45)
        b2_ = chu("Trải bề mặt ra phẳng", co=52, mau=VANG, dam=True).move_to(UP * 0.8)
        self.hien(b2_, am="ding")
        self.den("s27")
        b3 = chu("→ chỉ còn là một đoạn thẳng", co=46).move_to(DOWN * 0.6)
        self.hien(b3, am="pop")
        self.den("s28")
        b4 = khoi(["Áp dụng cho cả bài", "đường ngắn nhất quanh trụ, nón"], co=42, mau=XAM).move_to(DOWN * 2.6)
        self.hien(b4, am=None)

        self.den("s29")
        self.sang()
        can = chu("Cẩn thận!", co=64, mau=DO, dam=True).move_to(UP * 2.8)
        self.hien(can, am="bup")
        self.den("s30")
        c2 = khoi(["Hộp chữ nhật: nhiều cách trải,", "mỗi cách một độ dài.", "Phải so sánh!"],
                  co=46).move_to(UP * 0.2)
        self.hien(c2, am="pop")

        # Câu hỏi
        self.den("s31")
        self.sang()
        o = np.array([-3.1, -1.6, 0])
        ux, uy, uz = np.array([1.35, 0, 0]), np.array([0.55, 0.35, 0]), np.array([0, 1.35, 0])
        a, b, c = 3, 2, 1
        def p(x, y, z):
            return o + ux * x * 1.12 + uy * y * 0.9 + uz * z * 0.9
        canh_hop = VGroup()
        for (x1, y1, z1), (x2, y2, z2) in [((0, 0, 0), (a, 0, 0)), ((0, 0, 0), (0, b, 0)), ((0, 0, 0), (0, 0, c)),
                                           ((a, 0, 0), (a, b, 0)), ((a, 0, 0), (a, 0, c)), ((0, b, 0), (a, b, 0)),
                                           ((0, b, 0), (0, b, c)), ((0, 0, c), (a, 0, c)), ((0, 0, c), (0, b, c)),
                                           ((a, b, 0), (a, b, c)), ((a, 0, c), (a, b, c)), ((0, b, c), (a, b, c))]:
            canh_hop.add(Line(p(x1, y1, z1), p(x2, y2, z2), color=TRANG, stroke_width=3))
        nhan_hop = VGroup(tex("3", co=40).next_to(Line(p(0, 0, 0), p(a, 0, 0)), DOWN, buff=0.15),
                          tex("2", co=40).move_to((p(a, 0, 0) + p(a, b, 0)) / 2 + RIGHT * 0.35 + DOWN * 0.1),
                          tex("1", co=40).next_to(Line(p(0, 0, 0), p(0, 0, c)), LEFT, buff=0.15))
        hinh = VGroup(canh_hop, nhan_hop, Dot(p(0, 0, 0), radius=0.13, color=LUC),
                      Dot(p(a, b, c), radius=0.13, color=DO))
        hoi = khoi(["Hộp 3 m × 2 m × 1 m.", "Đường ngắn nhất", "dài bao nhiêu?"], co=52, dam=True
                   ).move_to(UP * 3.6)
        self.hien(hoi)
        self.play(Create(canh_hop), FadeIn(nhan_hop), FadeIn(hinh[2:]), run_time=0.8)
        self.den("s34")
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 3.9), am="ding")
