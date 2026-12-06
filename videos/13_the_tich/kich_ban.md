# Video 13 — Thể tích: 4 mô hình hay gặp (kỹ năng giải, dựng 3D thật)

Định hướng: dạy KỸ NĂNG chọn hướng cắt + tính diện tích thiết diện S(x), rồi V = ∫S(x)dx.
Dựng bằng ThreeDScene (khối có bóng, camera xoay, mặt phẳng cắt trượt). Mẫu kỹ thuật 3D: videos/_thu_3d/scene.py.
Lời thu: loi.txt (chưa thu giọng). Dài dự kiến ~3 phút.

## Mở đầu
- Ba vật thể xoay chậm: khối đáy tròn, cái bình, cái nêm; chữ "Cắt hướng nào?".
- Hiện V = ∫ S(x) dx, đóng khung.

## Mô hình 1 — Thiết diện cho trước (kỹ năng: tính S(x))
- Đáy là hình tròn bán kính 2 nằm trên mặt phẳng; mặt phẳng cắt vuông góc Ox trượt qua.
- Thiết diện tam giác đều dựng đứng trên dây cung, sáng vàng; dây cung dài 2√(4 − x²).
- S(x) = √3(4 − x²); các lát xếp lại thành vật thể (mái nhà cong).
- V = ∫₋₂² √3(4 − x²) dx = 32√3/3 ≈ 18,48.

## Mô hình 2 — Bình quay quanh Oy (kỹ năng: bán kính theo y)
- Parabol y = x² (0 ≤ y ≤ 4) quay quanh Oy thành bình 3D trong suốt.
- Lát cắt ngang là hình tròn, r² = y → V = π∫₀⁴ y dy = 8π.
- Nước dâng tới y = 2, thanh dung tích chỉ 2π = 1/4 bình (bất ngờ: miệng bình loe).

## Mô hình 3 — Cái nêm từ khúc gỗ trụ (kỹ năng: chọn hướng cắt)
- Khúc gỗ trụ bán kính R; mặt phẳng qua đường kính đáy, nghiêng 45° cắt ra cái nêm.
- Mặt cắt vuông góc đường kính đó trượt qua: thiết diện tam giác vuông cân, cạnh √(R² − x²).
- S(x) = (R² − x²)/2 → V = 2R³/3; R = 10 cm → ≈ 666,7 cm³.

## Mô hình 4 — Hai ống trụ cắt nhau vuông góc (kỹ năng: tìm thiết diện đơn giản)
- Hai ống cùng bán kính R, trục vuông góc (một ống xanh, một ống cam, trong suốt).
- Mặt phẳng song song cả hai trục trượt theo z: phần chung là hình vuông cạnh 2√(R² − z²).
- Các lát vuông xếp chồng thành khối chung, hai ống mờ đi.
- V = ∫₋ᵣᴿ 4(R² − z²) dz = 16R³/3.

## Kết
- 3 câu hỏi tự đặt: cắt hướng nào? thiết diện hình gì? S theo vị trí cắt?
- Câu hỏi: bình ở mô hình 2, đổ nước cao bao nhiêu thì đúng nửa bình? Đáp án πh²/2 = 4π → h = 2√2 ≈ 2,83.
