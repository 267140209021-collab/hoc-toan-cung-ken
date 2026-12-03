"""Video không lời: tổng các lập phương bằng bình phương của tổng (chứng minh bằng hình)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

U = 0.66                         # 1 ô = 0,66 đơn vị màn hình; hình vuông 10 ô rộng 6,6
GOC = np.array([-3.0, -2.6, 0])  # góc dưới trái của hình vuông lớn
MAU_K = {1: VANG, 2: XANH, 3: LUC, 4: DO}


def o(x, y):
    return GOC + np.array([x * U, y * U, 0])


def hcn(x0, y0, x1, y1, mau):
    """Hình chữ nhật [x0,x1]×[y0,y1] tính theo ô."""
    r = Rectangle(width=(x1 - x0) * U, height=(y1 - y0) * U,
                  fill_color=mau, fill_opacity=0.82, stroke_color=NEN, stroke_width=3)
    return r.move_to(o((x0 + x1) / 2, (y0 + y1) / 2))


def tam_cua_k(k):
    """k tấm k×k xếp thành dải chữ L bao quanh hình vuông cạnh T(k-1).
    Tấm cuối mỗi cánh có thể bị cắt đôi (khi k chẵn). Trả về danh sách nhóm, mỗi nhóm = 1 tấm."""
    a = k * (k - 1) // 2      # cạnh hình vuông bên trong
    b = a + k                  # cạnh hình vuông sau khi thêm dải
    mau = MAU_K[k]
    tam = [VGroup(hcn(a, a, b, b, mau))]       # tấm ở góc
    ngang, doc = [], []
    x = a
    while x > 0:                               # cánh nằm ngang (phía trên) đi về bên trái
        x0 = max(0, x - k)
        ngang.append(hcn(x0, a, x, b, mau))
        x = x0
    y = a
    while y > 0:                               # cánh đứng (bên phải) đi xuống dưới
        y0 = max(0, y - k)
        doc.append(hcn(a, y0, b, y, mau))
        y = y0
    # ghép cặp: tấm nguyên ở mỗi cánh là 1 tấm; hai nửa tấm ở cuối hai cánh ghép thành 1 tấm
    nua_n = [r for r in ngang if abs(r.width - k * U) > 1e-6]
    nua_d = [r for r in doc if abs(r.height - k * U) > 1e-6]
    for r in ngang + doc:
        if r not in nua_n and r not in nua_d:
            tam.append(VGroup(r))
    if nua_n:
        tam.append(VGroup(nua_n[0], nua_d[0]))
    return tam


class TongLapPhuong(KenKhongLoi):

    def noi_dung(self):
        # ---------- Câu đố mở đầu ----------
        de = tex(r"1^3+2^3+3^3+4^3=\,?", co=62).move_to(UP * 4.2)
        self.play(Write(de), run_time=0.8)
        so = tex(r"1+8+27+64", co=54, mau=XANH).move_to(UP * 2.4)
        self.hien(so)
        self.dem_nguoc(3, vi_tri=DOWN * 0.3)
        kq = tex(r"=100=10^2", co=62, mau=VANG).next_to(so, DOWN, buff=0.5)
        self.am("ding")
        self.play(Write(kq), run_time=0.6)
        nghi = khoi(["Trùng hợp?", "Hay có lý do?"], co=56, dam=True).move_to(DOWN * 1.9)
        self.hien(nghi, am="bup")
        self.cho(1.6)

        # ---------- Xếp hình ----------
        self.sang()
        nhan = chu("k³ = k tấm vuông cạnh k", co=46, mau=TRANG).move_to(UP * 6.0)
        self.hien(nhan, am=None)
        khung = Square(side_length=10 * U, color=XAM, stroke_width=2).move_to(o(5, 5))
        self.play(Create(khung), run_time=0.6)

        for k in range(1, 5):
            ten = tex(rf"{k}^3 = {k}\times {k}^2", co=50, mau=MAU_K[k]).move_to(UP * 4.8)
            if k == 1:
                self.hien(ten, am=None)
            else:
                self.play(FadeOut(self._ten, shift=UP * 0.2), FadeIn(ten, shift=UP * 0.2), run_time=0.35)
            self._ten = ten
            nhom = tam_cua_k(k)
            for tam in nhom:
                self.am("pop")
                self.play(FadeIn(tam, scale=0.4), run_time=0.32 if k < 4 else 0.24)
            if k == 2:
                ghi = chu("1 tấm bị cắt đôi", co=40, mau=XANH).move_to(DOWN * 3.5)
                self.hien(ghi, am=None, run_time=0.35)
                self.play(*[Indicate(r, color=TRANG, scale_factor=1.08) for r in nhom[-1]], run_time=0.7)
                self.play(FadeOut(ghi), run_time=0.25)
            self.cho(0.5 if k < 4 else 0.8)

        # ---------- Hình vuông cạnh 1 + 2 + 3 + 4 ----------
        self.play(FadeOut(self._ten), run_time=0.3)
        vien = Square(side_length=10 * U, color=VANG, stroke_width=7).move_to(o(5, 5))
        self.am("ding")
        self.play(Create(vien), run_time=0.8)
        ngoac = Brace(vien, UP, color=VANG, buff=0.12)
        canh = tex(r"1+2+3+4=10", co=46, mau=VANG).next_to(ngoac, UP, buff=0.12)
        self.play(GrowFromCenter(ngoac), Write(canh), run_time=0.7)
        self.cho(1.4)

        ket = VGroup(tex(r"1^3+2^3+3^3+4^3", co=50),
                     tex(r"=(1+2+3+4)^2", co=50, mau=VANG)).arrange(DOWN, buff=0.3).move_to(DOWN * 4.0)
        self.am("bup")
        self.play(Write(ket), run_time=1.0)
        self.cho(2.2)

        # ---------- Tổng quát ----------
        self.sang()
        tq1 = chu("Đúng với mọi n", co=56, dam=True).move_to(UP * 3.4)
        tq2 = tex(r"1^3+2^3+\dots+n^3", co=56).move_to(UP * 1.6)
        tq3 = tex(r"=(1+2+\dots+n)^2", co=56, mau=VANG).move_to(UP * 0.1)
        self.hien(tq1, am=None)
        self.play(Write(tq2), run_time=0.7)
        self.am("ding")
        self.play(Write(tq3), run_time=0.7)
        mo_rong = khoi(["Mỗi dải chữ L luôn có", "diện tích đúng bằng k³"], co=42, mau=XAM).move_to(DOWN * 2.0)
        self.hien(mo_rong, am=None)
        self.cho(2.6)

        self.ket_hoi(["Vậy tổng này", "bằng bao nhiêu?"], r"1^3+2^3+\dots+10^3")
