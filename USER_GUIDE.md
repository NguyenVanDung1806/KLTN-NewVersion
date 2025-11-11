# Hướng dẫn sử dụng Nông Trí AI

## 📖 Mục lục

1. [Giới thiệu](#giới-thiệu)
2. [Bắt đầu](#bắt-đầu)
3. [Tính năng chính](#tính-năng-chính)
4. [Chatbot AI](#chatbot-ai)
5. [Phím tắt](#phím-tắt)
6. [Câu hỏi thường gặp](#câu-hỏi-thường-gặp)

---

## Giới thiệu

**Nông Trí AI** là trợ lý thông minh dành cho nông dân Việt Nam, cung cấp:

- 🤖 **Chatbot AI**: Tư vấn nông nghiệp 24/7
- 🔬 **Chẩn đoán bệnh**: Phát hiện bệnh cây qua ảnh
- 🌤️ **Dự báo thời tiết**: Thông tin thời tiết và khuyến nghị
- 💬 **Lưu lịch sử**: Quản lý cuộc trò chuyện

---

## Bắt đầu

### Truy cập ứng dụng

Mở trình duyệt và truy cập: **http://localhost:3000**

### Đăng ký tài khoản (Tùy chọn)

1. Nhấn nút **"Đăng ký"** ở góc trên phải
2. Điền thông tin:
   - Email
   - Tên đăng nhập
   - Mật khẩu (tối thiểu 6 ký tự)
   - Họ tên (tùy chọn)
   - Số điện thoại (tùy chọn)
3. Nhấn **"Đăng ký"**
4. Hệ thống tự động đăng nhập

### Đăng nhập

1. Nhấn nút **"Đăng nhập"**
2. Nhập email và mật khẩu
3. Nhấn **"Đăng nhập"**

**Lợi ích khi đăng nhập:**
- ✅ Lưu lịch sử trò chuyện
- ✅ Truy cập lại các câu hỏi cũ
- ✅ Quản lý nhiều cuộc trò chuyện

---

## Tính năng chính

### 1. Trang chủ (/)

Tổng quan các tính năng với giao diện trực quan:
- Các tính năng chính
- Liên kết nhanh
- Thông tin ứng dụng

### 2. Chatbot AI (/chatbot)

**Chatbot thông minh** hỗ trợ tư vấn nông nghiệp.

#### Người dùng khách (Không đăng nhập):
- ✅ Chat với AI
- ✅ Nhận tư vấn
- ❌ Không lưu lịch sử

#### Người dùng đã đăng nhập:
- ✅ Tất cả tính năng trên
- ✅ **Lưu lịch sử tự động**
- ✅ **Quản lý cuộc trò chuyện**
- ✅ **Tìm lại thông tin cũ**

### 3. Chẩn đoán bệnh (/diagnose)

Upload ảnh cây trồng để:
- Nhận diện bệnh
- Xem nguyên nhân
- Nhận phương pháp điều trị

### 4. Dự báo thời tiết (/weather)

Nhập địa điểm để:
- Xem dự báo 5 ngày
- Nhận khuyến nghị canh tác
- Lập kế hoạch nông nghiệp

---

## Chatbot AI

### Sử dụng cơ bản

#### 1. Mở Chatbot
- Nhấn **"🤖 Chatbot"** trên thanh điều hướng
- Hoặc truy cập: http://localhost:3000/chatbot

#### 2. Gửi tin nhắn
- Nhập câu hỏi vào ô nhập liệu
- Nhấn **Enter** hoặc nút **gửi** (✈️)

#### 3. Nhận câu trả lời
- AI phân tích câu hỏi
- Trả lời trong vài giây
- Kết quả hiển thị chi tiết

### Gợi ý câu hỏi nhanh

Nhấn vào các nút gợi ý:
- 🌾 "Phòng bệnh đạo ôn lúa"
- 🍅 "Bệnh héo vàng cà chua"
- 🌱 "Thời điểm bón phân"

### Lịch sử trò chuyện (Đã đăng nhập)

#### Thanh bên Lịch sử

Khi đăng nhập, thanh bên trái hiển thị:
- 📋 **Danh sách cuộc trò chuyện**
- ⏰ **Thời gian cập nhật**
- 💬 **Số tin nhắn**

#### Tạo cuộc trò chuyện mới

**Cách 1: Nút tạo mới**
1. Nhấn **"➕ Cuộc trò chuyện mới"**
2. Bắt đầu chat ngay

**Cách 2: Phím tắt**
- Nhấn **Ctrl + N** (Windows/Linux)
- Nhấn **Cmd + N** (Mac)

**Cách 3: Tự động**
- Gửi tin nhắn → Tự tạo cuộc trò chuyện

#### Chuyển đổi cuộc trò chuyện

1. Nhìn vào thanh bên trái
2. Nhấn vào cuộc trò chuyện muốn xem
3. Lịch sử tin nhắn hiển thị ngay

**Cuộc trò chuyện đang xem:**
- Có viền **xanh lá**
- Nền **màu xanh nhạt**

#### Xóa cuộc trò chuyện

1. Di chuột vào cuộc trò chuyện
2. Nút 🗑️ **đỏ** xuất hiện bên phải
3. Nhấn nút xóa
4. Xác nhận xóa

**⚠️ Lưu ý:** Xóa sẽ mất toàn bộ tin nhắn, không thể khôi phục!

### Ẩn/Hiện thanh bên

**Desktop:**
- Nhấn **Ctrl + B** để ẩn/hiện
- Thanh bên luôn hiển thị mặc định

**Mobile:**
- Nhấn nút **X** để đóng thanh bên
- Nhấn nút 💬 **nổi** (góc dưới trái) để mở lại

### Thông báo

Hệ thống hiển thị thông báo ở **góc trên bên phải**:

- ✅ **Xanh lá**: Thành công
  - "Đã tải cuộc trò chuyện"
  - "Đã xóa cuộc trò chuyện"

- ❌ **Đỏ**: Lỗi
  - "Không thể gửi tin nhắn"
  - "Không thể xóa cuộc trò chuyện"

- ℹ️ **Xanh dương**: Thông tin
  - "Cuộc trò chuyện mới"
  - "Hiện/Ẩn thanh bên"

- ⚠️ **Vàng**: Cảnh báo (nếu có)

**Đóng thông báo:**
- Tự động đóng sau 5 giây
- Hoặc nhấn nút **X** trên thông báo

---

## Phím tắt

Sử dụng bàn phím để làm việc nhanh hơn:

| Phím tắt | Chức năng | Windows/Linux | Mac |
|----------|-----------|---------------|-----|
| Tạo mới | Cuộc trò chuyện mới | Ctrl + N | Cmd + N |
| Focus | Ô nhập tin nhắn | Ctrl + K | Cmd + K |
| Sidebar | Ẩn/hiện thanh bên | Ctrl + B | Cmd + B |
| Tìm kiếm | Focus ô nhập | / | / |
| Escape | Xóa nhập liệu | Esc | Esc |
| Gửi | Gửi tin nhắn | Enter | Enter |

### Xem danh sách phím tắt

Nhấn nút **❓** ở góc phải tiêu đề chat → Hiện danh sách đầy đủ

---

## Câu hỏi thường gặp

### 1. Tôi có cần đăng nhập không?

**Không bắt buộc.** Bạn có thể:
- ✅ Chat với AI mà không cần đăng nhập
- ❌ Nhưng lịch sử sẽ không được lưu

**Khuyến nghị:** Đăng ký tài khoản để lưu lịch sử và truy cập lại sau.

### 2. Lịch sử có bị mất không?

**Không**, lịch sử được lưu trong cơ sở dữ liệu:
- ✅ An toàn khi đóng trình duyệt
- ✅ Truy cập từ bất kỳ thiết bị nào
- ✅ Không giới hạn số cuộc trò chuyện

**Chỉ mất khi:**
- ❌ Bạn tự xóa cuộc trò chuyện
- ❌ Quản trị viên xóa cơ sở dữ liệu

### 3. AI có thể trả lời những câu hỏi gì?

Chatbot AI có thể tư vấn về:
- 🌱 **Chẩn đoán bệnh**: Triệu chứng, nguyên nhân
- 💊 **Điều trị**: Thuốc, liều lượng, cách sử dụng
- 🛡️ **Phòng ngừa**: Biện pháp, chu kỳ phun thuốc
- 🌾 **Canh tác**: Gieo trồng, bón phân, chăm sóc
- 🌤️ **Thời tiết**: Ảnh hưởng, khuyến nghị

### 4. Tại sao AI trả lời chậm?

Thời gian phản hồi phụ thuộc:
- 🌐 Kết nối internet
- 🤖 Độ phức tạp câu hỏi
- ⚙️ Tải hệ thống

**Thường:** 2-5 giây

### 5. Tôi có thể chỉnh sửa tin nhắn đã gửi không?

**Hiện tại chưa hỗ trợ.** Bạn có thể:
- ✅ Gửi tin nhắn mới để sửa
- ✅ Tạo cuộc trò chuyện mới

### 6. Làm sao để đổi tên cuộc trò chuyện?

**Hiện tại:** Tên tự động từ tin nhắn đầu tiên (50 ký tự)

**Tương lai:** Sẽ hỗ trợ đổi tên thủ công

### 7. Có giới hạn số tin nhắn không?

**Không giới hạn:**
- ✅ Số cuộc trò chuyện
- ✅ Số tin nhắn mỗi cuộc
- ✅ Thời gian lưu trữ

### 8. Tôi quên mật khẩu, làm sao?

**Hiện tại:** Liên hệ quản trị viên để đặt lại

**Email hỗ trợ:** support@nongtri.vn

### 9. Dữ liệu của tôi có an toàn không?

**Có**, chúng tôi bảo vệ dữ liệu:
- 🔐 Mật khẩu được mã hóa (bcrypt)
- 🔑 Xác thực qua JWT token
- 🛡️ Chỉ bạn truy cập được lịch sử của mình

### 10. Ứng dụng có hoạt động offline không?

**Không**, cần kết nối internet để:
- Chat với AI (Gemini API)
- Lưu/Tải lịch sử
- Chẩn đoán bệnh
- Dự báo thời tiết

---

## Mẹo sử dụng hiệu quả

### 1. Đặt câu hỏi rõ ràng

**Tốt:**
> "Triệu chứng bệnh đạo ôn lúa là gì và cách điều trị?"

**Chưa tốt:**
> "Lúa bị bệnh"

### 2. Cung cấp chi tiết

Càng nhiều thông tin, AI càng tư vấn chính xác:
- Loại cây trồng
- Triệu chứng cụ thể
- Thời gian xuất hiện
- Diện tích ảnh hưởng

### 3. Sử dụng phím tắt

Tiết kiệm thời gian với:
- **Ctrl + N**: Cuộc trò chuyện mới
- **Ctrl + K**: Focus nhập tin nhắn
- **/**: Tìm kiếm nhanh

### 4. Quản lý cuộc trò chuyện

Đặt tên cuộc trò chuyện ngay từ tin nhắn đầu:
> "Tư vấn bệnh đạo ôn - Ruộng A - 10/11/2025"

### 5. Lưu thông tin quan trọng

**Mẹo:** Tóm tắt cuối cuộc trò chuyện:
> "Tóm lại: Phun thuốc X, liều lượng Y, mỗi 7 ngày"

---

## Hỗ trợ

### Liên hệ

- 📧 **Email:** support@nongtri.vn
- 🌐 **Website:** http://localhost:3000
- 📞 **Hotline:** (Đang cập nhật)

### Báo lỗi

Nếu gặp vấn đề:
1. Chụp ảnh màn hình
2. Mô tả chi tiết lỗi
3. Gửi email đến support@nongtri.vn

### Đóng góp ý kiến

Chúng tôi luôn lắng nghe ý kiến của bạn để cải thiện ứng dụng!

---

**Phiên bản:** 1.0 (Phase 6 Complete)
**Cập nhật:** 2025-11-11
