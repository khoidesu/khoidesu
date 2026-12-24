# Hướng dẫn cài đặt & cá nhân hóa GitHub Profile Portfolio

Bộ repo này được thiết kế dựa trên cấu trúc Bento gọn gàng của `Simon-He95`, kết hợp tinh thần tối giản, thực chất từ nhóm **Top 100 Contributors (`committers.top/china_public`)** như `onevcat`, `drmingdrmer`, `DefTruth`, `EndlessCheng`, `1c7`, `he-yufeng` — nhưng được **tái thiết kế hoàn toàn theo phong cách Editorial Research Lab** dành riêng cho sinh viên theo đuổi **Deep Learning Research & AI** có nền tảng đa năng (LLM/Agents, Systems/C++, Competitive Programming, Full-Stack).

---

## 1. Điểm khác biệt giúp Profile của bạn không bị "đại trà"

1. **Không dùng `capsule-render` lượn sóng tím/hồng đại trà**: Thay bằng **Custom Vector SVG Hero (`assets/hero-dark.svg` & `assets/hero-light.svg`)** có sơ đồ đồ thị Attention/Tensor động nhẹ nhàng và tự động chuyển đổi giữa **GitHub Dark Mode & Light Mode** qua thẻ `<picture>`.
2. **Không bao giờ bị lỗi ảnh hỏng (`503 Rate Limit`) từ Vercel/Heroku**: Toàn bộ thẻ thống kê (`telemetry-*.svg`, `languages-*.svg`), biểu đồ Snake và biểu đồ 3D đều là file SVG lưu trực tiếp trong repo và tự động cập nhật mỗi ngày bằng GitHub Actions.
3. **Không cần tạo Personal Access Token (`PAT`) rắc rối**: Khác với `Simon-He95` phải tự tạo và gia hạn `METRICS_TOKEN`, script `scripts/generate_telemetry.py` sử dụng sẵn `GITHUB_TOKEN` mặc định của GitHub Actions (0 thư viện ngoài, chạy trong 2 giây).
4. **Thay mục "Kinh nghiệm làm việc" bằng `Research Lab & Study Vault`**: Biến lợi thế lớn nhất của sinh viên (tái hiện paper PyTorch từ gốc, ghi chú toán/ML, thành tích thuật toán Competitive Programming & đồ án Systems) thành bằng chứng năng lực thuyết phục với các Lab nghiên cứu và nhà tuyển dụng.

---

## 2. Cá nhân hóa thông tin chỉ với 1 câu lệnh

Mở terminal tại thư mục dự án và chạy:

```bash
python3 scripts/customize.py \
  --name "Tên Của Bạn" \
  --username "github-username-cua-ban" \
  --university "Tên Trường Đại Học" \
  --email "email.cua.ban@gmail.com" \
  --domain "ten-blog-cua-ban.dev"
```

Lệnh này sẽ tự động:
- Cập nhật tên & `@username` bên trong cả 2 banner SVG (`assets/hero-dark.svg` và `assets/hero-light.svg`).
- Thay toàn bộ thông tin liên hệ, trường học và đường dẫn trong `README.md`.
- Gọi GitHub API tải trực tiếp thống kê thật của tài khoản bạn để vẽ lại 4 thẻ SVG trong `assets/generated/`.

Sau đó, bạn chỉ cần mở `README.md` để sửa lại **4 thẻ dự án chính (Bento 2x2)** và bảng **More Open Source** khớp với các repository tiêu biểu nhất của bạn.

---

## 3. Đưa lên GitHub để hiển thị ngoài trang cá nhân

1. Trên GitHub, tạo một repository **Public** trùng chính xác với username của bạn:
   - Ví dụ username là `minh-ai` → tạo repo tên `minh-ai` (GitHub sẽ hiện thông báo *"You found a secret! minh-ai/minh-ai is a special repository"*).
2. Push toàn bộ thư mục này lên nhánh `main`:
   ```bash
   git init
   git add .
   git commit -m "feat: initialize editorial bento profile portfolio"
   git branch -M main
   git remote add origin https://github.com/<username>/<username>.git
   git push -u origin main
   ```
3. Vào tab **Actions** trên repo GitHub của bạn:
   - Bấm bật Workflows (nếu GitHub hỏi xác nhận lần đầu).
   - Chọn từng workflow (`Profile Telemetry Cards`, `Contribution Snake`, `3D Contribution Landscape`) → bấm **Run workflow** để cập nhật dữ liệu thật ngay lập tức (về sau hệ thống tự chạy ngầm mỗi ngày).
   - *(Lưu ý nhỏ)*: Vì toàn bộ workflow đã khai báo sẵn `permissions: contents: write`, bạn hầu như không cần chỉnh quyền thủ công. Nếu tài khoản của bạn khóa mặc định, hãy vào `Settings` → `Actions` → `General` → mục `Workflow permissions` → chọn **Read and write permissions**.
