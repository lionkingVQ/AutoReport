# Chuyển kho mã từ GitLab sang GitHub — hướng dẫn cho team

> **Loại:** Vận hành | **Cập nhật:** 18/09/2026
> Dành cho mọi thành viên đang có kho mã này trên máy. Làm một lần, xong là quên.

---

## 0. Đọc 30 giây

Từ 18/08/2026 kho mã sống ở **GitHub**, không còn ở GitLab (quyền GitLab đã bị thu hồi). Ngày 18/09/2026 kho đổi tên thành **eUp-Marketing-Agents** — link cũ vẫn tự chuyển tiếp nên máy chưa đổi vẫn đẩy được, nhưng nên đổi cho đúng nhà. Máy nào vẫn trỏ về GitLab thì **lưu tiến độ lên sẽ hỏng ở bước cuối** — việc đã làm vẫn còn nguyên trên máy, chỉ là không đẩy lên được.

Ba điều cần biết trước khi lo:

1. **Không mất gì.** Bản trên GitHub là bản sao đúng nguyên của GitLab tại thời điểm chuyển — đã đối chiếu từng nhánh, không nhánh nào có phần chỉ tồn tại ở GitLab. Nhánh chính trùng khớp tuyệt đối.
2. **Không phải làm lại từ đầu.** Không cần tải lại kho, không cần copy file đi đâu. Chỉ là đổi địa chỉ.
3. **Việc của mỗi người chỉ có 2 thứ:** xin được mời vào kho GitHub, và tự tạo một chìa khoá riêng. Phần còn lại dán prompt cho Claude làm.

Thời gian thực tế khoảng 10 phút, phần lớn là chờ.

---

## 1. Hai việc cần làm TRƯỚC khi dán prompt

### 1.1 — Được mời vào kho mã trên GitHub

Kho là **private**, nên chỉ có chìa khoá thôi vẫn không vào được nếu tài khoản chưa được mời.

- Chưa có tài khoản GitHub → tạo tại `github.com` (miễn phí).
- **Gửi tên tài khoản GitHub của mình cho LuongTD** để được thêm vào kho.
- Nhận email mời từ GitHub → bấm **Accept invitation**. Chưa bấm là chưa vào được.

> Bước này phải xong trước, không thì mọi bước sau đều báo lỗi "không tìm thấy kho".

### 1.2 — Tự tạo chìa khoá riêng (Personal Access Token)

Đây là mật khẩu dùng riêng cho việc đồng bộ kho mã. **Mỗi người một chìa, không dùng chung, không gửi cho ai.**

Trên `github.com`, sau khi đăng nhập:

1. Bấm ảnh đại diện góc trên phải → **Settings**
2. Kéo xuống cuối menu bên trái → **Developer settings**
3. **Personal access tokens** → **Tokens (classic)**
4. Bấm **Generate new token** → chọn **Generate new token (classic)**
5. Điền:
   - **Note:** `mazii-strategy` (để sau này biết chìa này dùng vào việc gì)
   - **Expiration:** `90 days`
   - **Select scopes:** tick **duy nhất một ô `repo`**. Không tick thêm gì khác — càng ít quyền thì chìa bị lộ càng ít thiệt hại.
6. Bấm **Generate token** ở cuối trang
7. **Copy đoạn ký tự vừa hiện ra, dán tạm vào Notepad.** GitHub chỉ cho xem đúng một lần; đóng trang là mất, phải tạo lại.

> **Tuyệt đối không dán chìa khoá này vào cửa sổ chat với Claude**, không gửi qua Zalo/Slack, không lưu thành file trong kho mã. Chỉ dán vào đúng ô đăng nhập ở Mục 3.

---

## 2. Prompt dán cho Claude — copy trọn khối dưới đây

Mở Claude Code ngay trong thư mục kho mã, rồi dán **toàn bộ** khối này:

```text
Kho mã này vừa chuyển nhà từ GitLab sang GitHub. Hãy chuyển kết nối trên máy tôi sang GitHub và tự làm hết — đừng bắt tôi gõ lệnh, đừng hỏi lại những gì đã ghi rõ dưới đây.

THÔNG TIN ĐÃ XÁC MINH (tin được, không cần kiểm lại từ đầu):
- Kho mã mới: https://github.com/eup-repo/eUp-Marketing-Agents.git (private; tên cũ `mazii_strategy` vẫn tự chuyển tiếp)
- GitHub là bản sao đúng nguyên của GitLab tại thời điểm chuyển: đã đối chiếu từng nhánh, KHÔNG nhánh nào có commit chỉ-tồn-tại-ở-GitLab. Nhánh main trùng khớp tuyệt đối. Vì vậy đổi remote không làm mất lịch sử và KHÔNG cần rebase, KHÔNG cần force.
- Các nhánh có trên GitHub: main, luongtd, tamvtm, trungdt, trangttq, milanbui, ducnd, Cuongdq, sandk, architecture, và nhóm work/*.
- GitLab đã bị thu hồi quyền, không push được nữa — chỉ giữ lại để tra lịch sử.

LÀM THEO THỨ TỰ:

1. BẢO TOÀN VIỆC ĐANG LÀM TRƯỚC TIÊN. Chạy git status.
   - Còn thay đổi chưa lưu → commit vào nhánh cá nhân của tôi, message đúng chuẩn repo (dòng đầu "type(scope): mô tả", dòng trống, phần thân nói đã đổi gì và vì sao).
   - Có commit ở local chưa từng đẩy lên đâu → GIỮ NGUYÊN, sẽ đẩy lên GitHub ở bước 8.
   - Tuyệt đối KHÔNG dùng: reset --hard, push --force, rebase, --no-verify.

2. ĐỔI ĐỊA CHỈ KHO:
   - Nếu remote "origin" đang trỏ về gitlab.com → đổi tên nó thành "gitlab-old", rồi thêm "origin" mới trỏ về URL GitHub ở trên.
   - Nếu máy chưa có kho → clone từ URL GitHub.
   - GIỮ LẠI "gitlab-old", đừng xoá.

3. TRỎ LẠI NHÁNH: nhánh local nào đang theo gitlab-old/<tên> mà GitHub có origin/<tên> tương ứng thì chuyển sang theo origin/<tên>.

4. BẬT LẠI CỔNG KIỂM TRA CỦA KHO: git config core.hooksPath .githooks

5. Chạy git fetch origin, rồi xem nhánh của tôi lệch bao nhiêu so với GitHub. GitHub đi trước → pull bằng MERGE, không rebase.

6. NẾU GẶP XUNG ĐỘT, xử lý theo đúng 3 quy tắc đã biết, không hỏi lại tôi:
   - Raw Data/Market Metrics/2026/AppTweak/_raw/*.json — đây chỉ là bộ nhớ tạm của lần kéo gần nhất, tên file không mang kỳ nên hai máy kéo hai kỳ khác nhau sẽ đụng nhau. Số liệu chính thức nằm ở file CSV có kỳ trong tên, nên cứ lấy bản mới hơn, không mất gì.
   - scripts/apptweak_pull.py — lấy bản trên GitHub (bản đủ hơn).
   - .claude/settings.json — có hai cổng kiểm tra dễ đụng nhau (commit_message_guard.py và git_pull_before_push_guard.py). GIỮ CẢ HAI, chúng là hai phần tử khác nhau trong cùng một danh sách, không phải hai bản của cùng một thứ.

7. Chạy python setup.py để tự cài lại những thứ còn thiếu trên máy này.

8. Thử đẩy nhánh của tôi lên GitHub. Lần đầu sẽ hỏi đăng nhập:
   - Hiện cửa sổ đăng nhập GitHub → DỪNG LẠI, nói tôi biết để tôi tự bấm và tự dán chìa khoá. KHÔNG nhận chìa khoá từ tôi qua chat, không tự ghi nó vào file hay vào lệnh git.
   - Báo lỗi xác thực mà không hiện cửa sổ nào → chạy: git config --global credential.helper manager, rồi thử đẩy lại.

9. XONG THÌ BÁO GỌN bằng tiếng Việt, ngôn ngữ người làm marketing: đang ở nhánh nào, đã đẩy lên được chưa, còn gì cần tôi tự làm. Không kể chi tiết kỹ thuật, không dán log.
```

---

## 3. Bước duy nhất phải tự bấm: đăng nhập lần đầu

Đến bước 8, Claude sẽ dừng và báo có cửa sổ đăng nhập. Cửa sổ đó tên **Git Credential Manager**:

1. Chọn thẻ **Token**
2. Dán chìa khoá đã copy ở Mục 1.2
3. Bấm **Sign in**

Windows sẽ tự nhớ chìa khoá (lưu mã hoá trong Windows Credential Manager). **Chỉ phải làm đúng một lần** — các lần sau đồng bộ chạy im lặng.

Xong thì **xoá đoạn chìa khoá trong Notepad** đi.

> Nếu quen dùng thẻ **Browser** (đăng nhập qua trình duyệt) thì cũng được và còn gọn hơn — khi đó không cần tạo chìa khoá ở Mục 1.2 nữa. Chuẩn bị chìa là để chắc chắn có đường vào khi máy không mở được trình duyệt.

---

## 4. Kiểm tra đã xong chưa

Nhờ Claude một câu: *"kiểm tra giúp em kho mã đã trỏ về GitHub chưa và đẩy lên được chưa"*.

Đạt yêu cầu khi thấy đủ 3 dấu hiệu:

| Dấu hiệu | Nghĩa là |
|---|---|
| `origin` trỏ về `github.com/eup-repo/eUp-Marketing-Agents` | Đã đổi nhà xong |
| Nhánh cá nhân đang theo `origin/<tên mình>` | Lần sau đồng bộ không phải chỉ tay |
| Đẩy thử thành công, không hỏi mật khẩu nữa | Chìa khoá đã được nhớ |

---

## 5. Gặp lỗi thì làm gì

Ba lỗi này gặp nhiều nhất. Cứ **dán nguyên câu mô tả cho Claude**, đừng tự sửa tay.

| Hiện tượng | Nguyên nhân thật | Cách gỡ |
|---|---|---|
| Báo không tìm thấy kho, hoặc đòi đăng nhập mãi không xong | Tài khoản chưa được mời vào kho, hoặc chưa bấm Accept trong email mời | Làm lại Mục 1.1. Chìa khoá không cứu được lỗi này |
| Đăng nhập đúng chìa nhưng vẫn bị chối | Chìa thiếu quyền `repo`, hoặc đã hết hạn | Tạo chìa mới, tick đúng ô `repo` |
| Windows cứ đưa chìa cũ của GitLab ra | Windows còn nhớ đăng nhập cũ | Mở **Windows Credential Manager** → **Windows Credentials** → xoá các dòng có `git:https://gitlab.com` và `git:https://github.com` → đẩy lại để nhập chìa mới |

**Còn kẹt** → nói với Claude: *"em xử lý nốt giúp anh, đừng để anh phải gõ lệnh"*. Chỉ nhờ người khác khi Claude báo rõ là cần quyền mà máy mình không có.

---

## 6. Ba điều tuyệt đối không làm

1. **Không gửi chìa khoá cho ai, không dán vào chat, không lưu thành file trong kho.** Kho mã là nơi cả team đọc — chìa lọt vào đó là lọt cho tất cả.
2. **Không dùng `--force` hoặc `--no-verify` để "cho qua"** khi bị chặn. Kho có cổng kiểm tra riêng, bị chặn là có lý do. Đưa nguyên thông báo lỗi cho Claude xử lý.
3. **Không xoá remote `gitlab-old`.** Nó không gây hại và còn cần để tra lịch sử cũ.
