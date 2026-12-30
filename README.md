# whisperloop-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
các con số trong abstract [arXiv:2612.44174](https://arxiv.org/abs/2612.44174)
— *Bytes Are Not Loops: Detecting Repetition in Whisper by Compressing
Character Patterns* (Xinyi Shi; nộp 28/12/2026), kèm cài đặt lại hai
kiểm tra lặp (nén byte và nén mẫu ký tự chuẩn hóa) để kiểm chứng tính
bất biến. Chỉ đọc abstract; không tái lập thí nghiệm gốc trên Whisper.

## Abstract công bố gì

- **Vấn đề**: Whisper kiểm tra lặp bằng cách nén transcript đề xuất; nén
  đủ mạnh thì loại bỏ và thử lại. Hoán đổi hai chữ cái xuất hiện bằng
  nhau có thể đảo quyết định đó dù mọi vòng lặp giữ nguyên vị trí.
- **Cách sửa**: đánh số mỗi ký tự phân biệt theo thứ tự xuất hiện đầu
  tiên rồi nén dãy số — hai văn bản hoán đổi nhãn cho cùng một điểm.
  Kiểm tra thêm từng nửa để bắt vòng lặp ngắn.
- **Thí nghiệm**: giọng đọc ở **17 ngôn ngữ**; cả hai lần chạy đều tắt
  việc đưa từ trước vào dự đoán sau (không condition trên văn bản
  trước). Đổi kiểm tra: lần thử giải mã **682 → 488**, CER trung bình
  **30,60% → 27,33%**. **6 ngôn ngữ cải thiện, 8 hòa, 3 xấu đi**. Cả 8
  trường hợp hòa dự đoán được từ một lần chạy: ở đó hai kiểm tra trùng
  khớp trên mọi lần thử, kể cả lần bị loại.

Abstract không nêu: CER từng ngôn ngữ, CER trung bình tính trên ngôn
ngữ hay trên câu, số câu/mẫu mỗi ngôn ngữ, ngưỡng tỉ lệ nén, model
Whisper nào, hay kết quả khi bật condition trên văn bản trước như vận
hành thật.

## Phát hiện kiểm chứng (Fraction chính xác)

1. **Tiết kiệm tập trung toàn bộ vào 9 ngôn ngữ.** Lần thử giảm 194
   (97/341 ≈ 28,45%). Nhưng 8 ngôn ngữ hòa có hai kiểm tra trùng khớp
   mọi lần thử nên số lần thử ở đó không đổi — toàn bộ 194 lần thử tiết
   kiệm nằm ở 9 ngôn ngữ còn lại, trung bình 194/9 ≈ 21,56 lần/ngôn
   ngữ, gần gấp đôi trung bình toàn cục 11,41. Con số gộp che mức tập
   trung này.
2. **CER giảm 3,27 điểm là giảm tương đối 10,69%** (109/1020), và nếu
   trung bình tính trên 17 ngôn ngữ với 8 ngôn ngữ hòa không đổi, tổng
   cải thiện ròng 17 × 3,27 = 55,59 điểm nằm ở 9 ngôn ngữ; vì 3 ngôn
   ngữ xấu đi, 6 ngôn ngữ cải thiện phải gánh hơn 55,59 điểm, tức trung
   bình **hơn 9,27 điểm mỗi ngôn ngữ thắng**. Abstract không nói trung
   bình tính thế nào nên đây là cận có điều kiện — nhưng nó cho thấy
   hiệu ứng, nếu có, lớn ở ít ngôn ngữ chứ không đều.
3. **Đếm thắng/thua không tự nó có ý nghĩa.** 6 thắng / 3 thua trên 9
   ngôn ngữ không hòa: sign test một phía p = 65/256 ≈ 0,254. Bằng
   chứng nằm ở độ lớn CER và số lần thử, không nằm ở tỉ lệ ngôn ngữ
   thắng; 47,06% ngôn ngữ (8/17) hòa hoàn toàn.
4. **Bất biến đổi nhãn kiểm chứng được trực tiếp.** Mẫu chuẩn hóa
   (đánh số theo lần xuất hiện đầu) bất biến dưới mọi hoán đổi nhãn;
   tỉ lệ nén byte thì không khi hai chữ khác độ rộng UTF-8. Ví dụ trong
   repo: 'a' và 'à' mỗi chữ 56 lần, hoán đổi cho tỉ lệ nén byte 8,00
   vs 84/13 ≈ 6,46 — một ngưỡng nằm giữa hai giá trị đảo quyết định —
   trong khi tỉ lệ mẫu chuẩn hóa bằng nhau đúng 28/5. Đây là cơ chế
   abstract mô tả, tái hiện bằng zlib thư viện chuẩn.
5. **Điều kiện thí nghiệm khác vận hành thật.** Cả hai lần chạy tắt
   condition trên văn bản trước; vòng lặp trong Whisper thật thường
   gắn với condition đó, nên mức giảm 28,45% lần thử chưa suy ra được
   cho cấu hình mặc định. Abstract cũng không nêu ngưỡng nén nên không
   kiểm tra được độ nhạy theo ngưỡng.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 11 test
python3 -m benchmarks.census               # bảng kiểm chứng
```

## English summary

Exact-arithmetic audit of arXiv:2612.44174 (Whisper repetition
detection by character-pattern compression): attempts 682→488
(−97/341 ≈ 28.45%, all savings concentrated in the 9 non-tied of 17
languages), mean CER 30.60%→27.33% (−3.27 pp, −109/1020 relative),
6 improved / 8 tied / 3 worsened (sign-test p = 65/256). Includes a
stdlib reimplementation showing byte compression ratios flip under
equal-frequency letter swaps (8.00 vs 84/13) while first-appearance
pattern ratios are exactly invariant.
