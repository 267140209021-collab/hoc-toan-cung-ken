import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *


class ThuChongLoi(KenVideo):
    def noi_dung(self):
        self.den("s01")
        t = ValueTracker(0.45)
        nhan = always_redraw(lambda: chu(f"Tốc độ {so(2/(PI*t.get_value()**2), 2)} m/phút", co=40).move_to(DOWN))
        t.set_value(0.65)
        self.play(FadeIn(nhan), run_time=0.5)           # lỗi zip cũ
        self.play(t.animate.set_value(3.5), run_time=1)
        self.den("s02")
        a = MathTex(r"\text{Diện tích} = ① \Leftrightarrow x", font_size=80)   # lỗi LaTeX
        self.play(Write(a), run_time=0.5)
        self.den("s03")
        b = tex(r"\text{thể tích} ⇔ V", co=50).next_to(a, DOWN)
        self.play(FadeIn(b), run_time=0.5)
