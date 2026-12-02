"""
MẪU video khớp giọng thu — chép thư mục này thành videos/NN_ten rồi sửa.

Quy ước:
- Lời thu nằm trong loi.txt (viết liền một đoạn). Máy tự tách câu theo dấu . ? !
  Câu thứ 1 là "s01", câu thứ 2 là "s02", ... (đếm đúng thứ tự trong loi.txt).
- self.den("s05")       chờ tới lúc người đọc BẮT ĐẦU câu 5
- self.den("s05", 0.5)  chờ tới GIỮA câu 5
- Mỗi lần gọi den() phải theo đúng thứ tự thời gian tăng dần.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403


class Mau(KenVideo):

    def noi_dung(self):
        self.mo_dau()
        self.phan_1()
        self.ket()

    # ---------- Mở đầu: câu hỏi gây tò mò ----------
    def mo_dau(self):
        hoi = khoi(["Gửi 1 triệu", "lãi 100% mỗi năm"], co=58, dam=True).move_to(UP * 5.4)
        self.hien(hoi)                                   # hiện ngay từ giây 0

        self.den("s02")                                  # câu 2 bắt đầu
        so = chu("2 triệu", co=72, mau=VANG, dam=True).move_to(UP * 2.0)
        self.hien(so, am="ding")

    # ---------- Một phần nội dung có công thức và đồ thị ----------
    def phan_1(self):
        self.den("s16")
        self.sang()                                      # xoá màn hình + tiếng 'vút'
        tieu = chu("Vì sao lại có giới hạn?", co=56, dam=True).move_to(UP * 6.0)
        self.hien(tieu, am=None)

        self.den("s18")
        ct = tex(r"\left(1+\frac{1}{n}\right)^{n}", co=70).move_to(UP * 2.5)
        self.play(Write(ct), run_time=0.9)

        self.den("s20")
        ax = Axes(x_range=[0, 10, 2], y_range=[1.8, 2.8, 0.2], x_length=7.6, y_length=4.2,
                  tips=False, axis_config={"color": XAM}).move_to(DOWN * 2.2)
        do_thi = ax.plot(lambda n: (1 + 1 / n) ** n, x_range=[1, 10], color=XANH, stroke_width=5)
        e = DashedLine(ax.c2p(0, np.e), ax.c2p(10, np.e), color=VANG)
        self.play(Create(ax), run_time=0.5)
        self.play(Create(do_thi), Create(e), run_time=1.2)
        self.hien(tex("e", co=60, mau=VANG).next_to(e, RIGHT, buff=0.1), am="ding")

    # ---------- Kết: câu hỏi cho người xem bình luận (KHÔNG hứa video sau) ----------
    def ket(self):
        cuoi = len(self.MOC["cau"])
        self.den(f"s{cuoi - 1:02d}")
        self.sang()
        hoi = khoi(["Bạn chọn tính lãi", "theo năm hay liên tục?"], co=60, dam=True).move_to(UP * 2.4)
        self.hien(hoi)
        self.den(f"s{cuoi:02d}")
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 1.2), am="ding")
