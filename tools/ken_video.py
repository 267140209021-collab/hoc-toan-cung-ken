"""
Lớp nền cho video khớp giọng thu thật của kênh HỌC TOÁN CÙNG KEN.

Một video mới chỉ cần:

    from ken_video import *          # đã gồm manim, màu, chu(), tex(), ...

    class TenVideo(KenVideo):
        def noi_dung(self):
            self.den("s01")              # chờ tới lúc bắt đầu câu 1 của lời thu
            ...

Thời gian: moc.json (do workflow tự tạo từ giọng thu) cho mỗi câu "sNN" mốc
[bắt đầu, kết thúc] tính bằng giây. self.den("s05", 0.5) = chờ tới giữa câu 5.
"""

import json
import os
import re
import sys
from pathlib import Path

from manim import *
from ken_style import *          # NEN, TRANG, XANH, VANG, XAM, FONT, chu(), KenScene, dat_khung()

NHAP = dat_khung()
AM = Path(__file__).resolve().parent / "am"

DO = "#F07070"
LUC = "#6FD39A"
O_TOI = "#1A2A5C"

# Vùng an toàn của khung dọc 1080x1920 (đơn vị Manim): x trong [-4, 4], y trong [-6.5, 6.5]
X_LE = 4.0
Y_TREN = 6.5
Y_DUOI = -6.5


# ---------- LaTeX chống lỗi ----------
# Gemini hay viết tiếng Việt trong \text{} hoặc ký tự lạ (①, ⇔...) làm LaTeX báo lỗi và hỏng
# cả video. Hai lớp dưới đây thay cho MathTex/Tex gốc: lỗi thì tự bỏ dấu tiếng Việt, thay ký tự
# lạ rồi dựng lại, đồng thời ghi vào báo cáo thay vì làm dừng máy.
import unicodedata as _ud

_KY_TU_LA = {"⇔": r"\Leftrightarrow ", "⇒": r"\Rightarrow ", "→": r"\to ", "≤": r"\le ", "≥": r"\ge ",
             "≠": r"\ne ", "≈": r"\approx ", "×": r"\times ", "·": r"\cdot ", "−": "-", "∞": r"\infty ",
             "π": r"\pi ", "α": r"\alpha ", "β": r"\beta ", "°": r"^\circ ", "√": r"\sqrt "}
CANH_BAO_LATEX = []


def _lam_sach_tex(chuoi):
    for k, v in _KY_TU_LA.items():
        chuoi = chuoi.replace(k, v)
    chuoi = chuoi.replace("đ", "d").replace("Đ", "D")
    chuoi = "".join(c for c in _ud.normalize("NFD", chuoi) if _ud.category(c) != "Mn")
    return "".join(c if ord(c) < 128 else " " for c in chuoi)


class MathTex(MathTex):
    def __init__(self, *chuoi, **kw):
        try:
            super().__init__(*chuoi, **kw)
        except Exception as e:
            sach = [_lam_sach_tex(c) if isinstance(c, str) else c for c in chuoi]
            CANH_BAO_LATEX.append(f"LỖI LATEX (đã tự sửa, nên viết lại): {''.join(map(str, chuoi))[:70]}")
            print("[ken_video] LaTeX lỗi, dựng lại bản đã làm sạch:", e)
            super().__init__(*sach, **kw)


class Tex(Tex):
    def __init__(self, *chuoi, **kw):
        try:
            super().__init__(*chuoi, **kw)
        except Exception as e:
            sach = [_lam_sach_tex(c) if isinstance(c, str) else c for c in chuoi]
            CANH_BAO_LATEX.append(f"LỖI LATEX (đã tự sửa, nên viết lại): {''.join(map(str, chuoi))[:70]}")
            print("[ken_video] LaTeX lỗi, dựng lại bản đã làm sạch:", e)
            super().__init__(*sach, **kw)


def tex(s, co=60, mau=TRANG):
    """Công thức LaTeX (chỉ ký hiệu toán, KHÔNG viết tiếng Việt trong này).
    MathTex trông nhỏ hơn Text cùng cỡ ~2 lần nên nhân 1,9; tự thu nhỏ nếu quá rộng."""
    s = re.sub(r"(?<=\d),(?=\d)", "{,}", s)      # 4,5 -> 4{,}5 (dấu thập phân kiểu Việt)
    t = MathTex(s, font_size=co * 1.9, color=mau)
    if t.width > 7.8:
        t.scale_to_fit_width(7.8)
    return t


def the(noi_dung, mau_nen, mau_chu=NEN, co=44):
    """Nhãn chữ trên nền màu bo góc."""
    t = chu(noi_dung, co=co, mau=mau_chu, dam=True)
    nen = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=t.height + 0.35,
                           fill_color=mau_nen, fill_opacity=1, stroke_width=0)
    return VGroup(nen, t.move_to(nen))


def khoi(dong, co=46, mau=TRANG, dam=False, buff=0.22):
    """Nhiều dòng chữ, mỗi dòng một Text. Dùng thay cho '\\n' (xuống dòng trong Text bị dính)."""
    return VGroup(*[chu(d, co=co, mau=mau, dam=dam) for d in dong]).arrange(DOWN, buff=buff)


def hang(*mobs, buff=0.2, rong=7.6):
    """Xếp nhiều đối tượng (chữ + công thức) thành một hàng ngang, tự thu nhỏ nếu rộng quá lề."""
    g = VGroup(*mobs).arrange(RIGHT, buff=buff)
    if g.width > rong:
        g.scale_to_fit_width(rong)
    return g


def so(x, le=2):
    """Số thập phân kiểu Việt cho chữ thường: so(2.5) -> '2,5'; so(76.528, 2) -> '76,53'."""
    return so_vn(x, le)


# ------------------------------------------------------------------ kiểm tra bố cục tự động
LOAI_CHU = (Text, MarkupText, SingleStringMathTex)
CO_TOI_THIEU = 30          # chữ thường nhỏ hơn cỡ này khó đọc trên điện thoại
CO_TOI_THIEU_TEX = 55      # MathTex (cỡ thật = co * 1.9)


def _ten(m):
    if isinstance(m, (Text, MarkupText)):
        s = getattr(m, "original_text", None) or m.text
    else:
        s = getattr(m, "tex_string", "") or "công thức"
    s = " ".join(str(s).split())
    return (s[:34] + "…") if len(s) > 35 else s


def _do_dam(m):
    ds = m.family_members_with_points()[:4] or [m]
    return max(max(x.get_fill_opacity(), x.get_stroke_opacity()) for x in ds)


def cung(a, b, nhan, mau=VANG, co=34):
    """Mũi tên cong có nhãn nối hai điểm (vd. '×2' giữa hai số)."""
    m = CurvedArrow(a + UP * 0.5, b + UP * 0.5, angle=-PI / 2.2, color=mau,
                    stroke_width=4, tip_length=0.18)
    t = chu(nhan, co=co, mau=mau, dam=True).next_to(m, UP, buff=0.05)
    return VGroup(m, t)


class KenVideo(KenScene):
    """Lớp nền: đọc moc.json cạnh file scene, cung cấp den/am/hien/sang/don."""

    def setup(self):
        super().setup()
        thu_muc = Path(sys.modules[self.__class__.__module__].__file__).resolve().parent
        self.THU_MUC = thu_muc
        self.MOC = json.loads((thu_muc / "moc.json").read_text(encoding="utf-8"))
        self._khoi_tao_bao_cao()

    # ---------- báo cáo bố cục ----------
    def _khoi_tao_bao_cao(self):
        self._cau_hien = "mở đầu"
        self._loi = []
        self._da_bao = set()

    def _bao(self, khoa, dong):
        if khoa in self._da_bao:
            return
        self._da_bao.add(khoa)
        self._loi.append(f"{self._cau_hien} ({self.renderer.time:.1f}s) {dong}")

    def _gom_chu(self, mob, out):
        if isinstance(mob, LOAI_CHU):
            out.append(mob)
            return
        for c in mob.submobjects:
            self._gom_chu(c, out)

    def kiem_tra_bo_cuc(self):
        """Tự soát chữ/công thức đang hiện: tràn mép, đè nhau, quá nhỏ. Ghi vào báo cáo."""
        ds = []
        for m in self.mobjects:
            self._gom_chu(m, ds)
        ds = [m for m in ds if m.has_points() or m.family_members_with_points()]
        ds = [m for m in ds if _do_dam(m) > 0.3 and m.width > 0.05]
        tam = self.camera.frame.get_center()
        k = self.camera.frame.width / config.frame_width
        hop = []
        for m in ds:
            l, r = m.get_left()[0], m.get_right()[0]
            d, t = m.get_bottom()[1], m.get_top()[1]
            hop.append((m, l, r, d, t))
            ten = _ten(m)
            # tràn
            lx, ly = (X_LE + 0.15) * k, (Y_TREN + 0.2) * k
            ra = []
            if l < tam[0] - lx: ra.append(f"trái {tam[0] - lx - l:.2f}")
            if r > tam[0] + lx: ra.append(f"phải {r - tam[0] - lx:.2f}")
            if t > tam[1] + ly: ra.append(f"trên {t - tam[1] - ly:.2f}")
            if d < tam[1] - ly: ra.append(f"dưới {tam[1] - ly - d:.2f}")
            if ra:
                self._bao(("tran", ten), f"TRÀN VÙNG AN TOÀN ({', '.join(ra)}): \"{ten}\" — x[{l:.2f};{r:.2f}] y[{d:.2f};{t:.2f}]")
            # quá nhỏ
            co = getattr(m, "font_size", None)
            if co:
                co = co / k
                toi_thieu = CO_TOI_THIEU if isinstance(m, (Text, MarkupText)) else CO_TOI_THIEU_TEX
                if co < toi_thieu and m.width > 0.6:
                    goc = co if isinstance(m, (Text, MarkupText)) else co / 1.9
                    self._bao(("nho", ten), f"CHỮ NHỎ (cỡ ~{goc:.0f}): \"{ten}\"")
        # đè nhau
        for i in range(len(hop)):
            a, al, ar, ad, at = hop[i]
            for j in range(i + 1, len(hop)):
                b, bl, br, bd, bt = hop[j]
                w = min(ar, br) - max(al, bl) - 0.04
                h = min(at, bt) - max(ad, bd) - 0.04
                if w > 0.02 and h > 0.02:
                    nho = min((ar - al) * (at - ad), (br - bl) * (bt - bd)) or 1
                    if w * h > 0.03 * nho:
                        ta, tb = _ten(a), _ten(b)
                        khoa = ("de",) + tuple(sorted((ta, tb)))
                        self._bao(khoa, f"ĐÈ NHAU (chồng {w:.2f}×{h:.2f}): \"{ta}\" y[{ad:.2f};{at:.2f}]  với  \"{tb}\" y[{bd:.2f};{bt:.2f}]")

    # Hiệu ứng hiện/ẩn mà áp lên hình tự vẽ lại (always_redraw, có updater) dễ làm Manim
    # dừng với lỗi "zip() argument ... shorter". Tạm dừng updater trong lúc hiệu ứng chạy.
    _HIEN_AN = (FadeIn, FadeOut, Create, Uncreate, Write, Unwrite, DrawBorderThenFill,
                GrowFromCenter, GrowFromPoint, GrowFromEdge, SpinInFromNothing, ShowIncreasingSubsets)

    def play(self, *args, **kwargs):
        tam_dung = []
        for an in args:
            if isinstance(an, self._HIEN_AN):
                m = getattr(an, "mobject", None)
                if m is not None and any(x.updaters for x in m.get_family()):
                    m.suspend_updating()
                    tam_dung.append(m)
        try:
            super().play(*args, **kwargs)
        except Exception as e:
            # Không để một hiệu ứng lỗi làm hỏng cả video: hiện/ẩn ngay rồi chờ đúng thời lượng.
            self._bao(("loi_play", self._cau_hien, type(e).__name__),
                      f"HIỆU ỨNG LỖI (đã bỏ qua, nên sửa): {type(e).__name__}: {str(e)[:80]}")
            print("[ken_video] hiệu ứng lỗi, bỏ qua:", repr(e))
            for an in args:
                m = getattr(an, "mobject", None)
                if m is None:
                    continue
                if isinstance(an, (FadeOut, Uncreate, Unwrite)) or getattr(an, "remover", False):
                    self.remove(m)
                elif m not in self.mobjects:
                    self.add(m)
            rt = kwargs.get("run_time")
            if not rt:
                rt = max([getattr(a, "run_time", 0) or 0 for a in args] + [0.3])
            try:
                self.wait(max(0.05, float(rt)))
            except Exception:
                pass
        finally:
            for m in tam_dung:
                m.resume_updating()
        try:
            self.kiem_tra_bo_cuc()
        except Exception as e:      # không bao giờ để việc soát làm hỏng video
            print("[bao cao] lỗi khi soát:", e)

    def ghi_bao_cao(self):
        ten = self.THU_MUC.name
        cl = "draft" if NHAP else "final"
        dist = self.THU_MUC.parents[1] / "dist"
        dist.mkdir(exist_ok=True)
        dong = [f"BÁO CÁO BỐ CỤC: {ten} ({cl})",
                "Vùng an toàn: x trong [-4; 4], y trong [-6,5; 6,5]. Mỗi dòng: câu đang đọc (giây) — lỗi.", ""]
        dong += CANH_BAO_LATEX + (self._loi or ([] if CANH_BAO_LATEX else ["Không phát hiện lỗi bố cục."]))
        (dist / f"{ten}_{cl}_bao_cao.txt").write_text("\n".join(dong) + "\n", encoding="utf-8")
        print("\n".join(dong))

    # ---------- thời gian ----------
    def gio(self, k, phan=0.0):
        """Giây (tuyệt đối) của câu k, phan=0 đầu câu, 1 cuối câu."""
        bd, kt = self.MOC["cau"][k]
        return bd + phan * (kt - bd)

    def den(self, k, phan=0.0):
        """Chờ tới đầu câu k (hoặc một phần câu). Nếu đã trễ thì in cảnh báo [tre nhip]."""
        t = self.gio(k, phan) if isinstance(k, str) else k
        dt = t - self.renderer.time
        if dt > 1 / 30:
            self.wait(dt)
        elif dt < -0.05:
            print(f"[tre nhip] {k} {phan}: mốc {t:.1f}s nhưng đã ở {self.renderer.time:.2f}s")
            if -dt > 0.3:
                self._loi.append(f"{k} TRỄ NHỊP {-dt:.1f}s: hình của câu {k} (phần {phan}) xuất hiện muộn hơn lời — rút ngắn run_time các hiệu ứng trước đó")
        if isinstance(k, str):
            self._cau_hien = k if not phan else f"{k}+{phan:g}"

    # ---------- âm thanh ----------
    def am(self, ten, tre=0.0):
        """Hiệu ứng âm thanh: pop, tick, ding, vut, bup, sot, cao_trao, lach_cach, cach."""
        duong = AM / f"{ten}.wav"
        if duong.exists():
            self.add_sound(str(duong), time_offset=tre)

    # ---------- tiện ích ----------
    def don(self, run_time=0.5):
        """Xoá toàn bộ màn hình."""
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def sang(self):
        """Sang phần mới: xoá màn hình kèm tiếng 'vút'."""
        self.am("vut")
        self.don(0.45)

    def hien(self, mob, am="pop", run_time=0.5, **kw):
        """Hiện một đối tượng (trượt nhẹ lên) kèm tiếng 'pop' (am=None để im lặng)."""
        if am:
            self.am(am)
        self.play(FadeIn(mob, shift=UP * 0.2, **kw), run_time=run_time)
        return mob

    # ---------- khung chạy ----------
    def construct(self):
        try:
            self.noi_dung()
            self.wait(max(0.1, self.MOC["het"] - self.renderer.time))
        finally:
            self.ghi_bao_cao()

    def noi_dung(self):
        raise NotImplementedError("Viết nội dung video trong hàm noi_dung()")


class KenKhongLoi(KenVideo):
    """Lớp nền cho video KHÔNG LỜI (không thu giọng): chỉ hình, chữ ngắn và hiệu ứng âm thanh.
    Không có moc.json; nhịp do self.cho(giay) quyết định. Nhạc nền chọn khi đăng trên Facebook."""

    def setup(self):
        KenScene.setup(self)
        self.THU_MUC = Path(sys.modules[self.__class__.__module__].__file__).resolve().parent
        self.MOC = {"cau": {}, "het": 0}
        self._khoi_tao_bao_cao()

    def cho(self, giay):
        """Dừng cho người xem đọc/nhìn. Quy ước: khoảng 1 giây cho mỗi 4 chữ trên màn hình."""
        if giay > 1 / 30:
            self.wait(giay)

    def dem_nguoc(self, n=3, vi_tri=ORIGIN, mau=VANG):
        """Đồng hồ đếm ngược n giây có tiếng tick (cho người xem tự nghĩ trước khi ra đáp án)."""
        vong = Circle(radius=0.62, color=mau, stroke_width=7).move_to(vi_tri)
        so = chu(str(n), co=64, mau=mau, dam=True).move_to(vi_tri)
        self.play(Create(vong), FadeIn(so), run_time=0.25)
        for i in range(n, 0, -1):
            self.am("tick")
            moi = chu(str(i), co=64, mau=mau, dam=True).move_to(vi_tri)
            self.remove(so)
            so = moi
            self.add(so)
            self.wait(0.92)
        self.play(FadeOut(vong), FadeOut(so), run_time=0.2)

    def ket_hoi(self, dong, cong_thuc=None):
        """Màn kết: câu hỏi cho người xem + nhãn 'Bình luận nhé!'."""
        self.sang()
        hoi = khoi(dong, co=58, dam=True).move_to(UP * 2.6)
        self.hien(hoi)
        y = 0.2
        if cong_thuc is not None:
            ct = tex(cong_thuc, co=60, mau=VANG).move_to(UP * 0.2)
            self.play(Write(ct), run_time=0.8)
            y = -1.8
        self.cho(0.6)
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(UP * y), am="ding")
        self.cho(2.5)

    def construct(self):
        try:
            self.noi_dung()
            self.wait(0.8)
        finally:
            self.ghi_bao_cao()
