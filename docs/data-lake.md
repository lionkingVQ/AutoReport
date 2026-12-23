# Kho dữ liệu ngoài git — sổ tay + đẩy/kéo

> **Loại:** Vận hành
> **Cập nhật:** 21/08/2026
> Vì sao cần, dùng thế nào, và việc gì PHẢI có người quyết. Khai báo: [`config/data_lake.json`](../config/data_lake.json) · Công cụ: `scripts/data_manifest.py` + `scripts/data_sync.py`.

---

## 1. Vấn đề

Dữ liệu thô nằm trong git. Với một sản phẩm thì còn chịu được (cây làm việc hiện **1,61 GB**). Với một danh mục thì mỗi sản phẩm thêm vào là repo phồng thêm — và **git không bao giờ quên**: người mới clone tải cả lịch sử, kể cả file đã xoá từ lâu.

Nhưng gỡ dữ liệu ra mà **không để lại gì** thì sinh lỗi ngược, còn tệ hơn dung lượng: skill quét thư mục, không thấy file, kết luận **"chưa có data"** rồi đi kéo lại thứ đang có sẵn ở kho ngoài. Cả kiến trúc này được dựng để diệt đúng lớp lỗi "sai mà không báo" đó.

## 2. Cách làm: git giữ SỔ TAY, kho ngoài giữ BYTE

| Ở trong git | Ở kho ngoài |
|---|---|
| `manifests/data-lake.jsonl` — mỗi dòng một file: đường dẫn, kích thước, mã băm, thuộc sản phẩm/ngành nào, địa chỉ object | Byte thật, đặt tên theo **mã băm nội dung** (`<2 ký tự>/<sha256>`) |

Nhờ vậy repo **vẫn biết** dữ liệu tồn tại (không sinh "thiếu data" giả), biết chính xác phải kéo gì về, và kéo về kiểm được đúng byte.

Nội dung định địa chỉ bằng mã băm ⇒ cùng nội dung chỉ một bản trên kho, đổi tên file không sinh bản mới.

## 3. Dùng

```bash
# Sổ tay
python scripts/data_manifest.py --build          # quét nhánh đã khai → ghi sổ
python scripts/data_manifest.py --verify --deep   # so sổ với đĩa (kèm mã băm)
python scripts/data_manifest.py --list --missing   # file trong sổ mà máy này chưa có

# Đẩy / kéo (mặc định DIỄN TẬP, thêm --apply mới chạy thật)
python scripts/data_sync.py --status
python scripts/data_sync.py --push --apply
python scripts/data_sync.py --pull --apply                  # kéo phần máy này còn thiếu
python scripts/data_sync.py --push --apply --prune           # đẩy xong xoá bản local
python scripts/data_sync.py --roundtrip                      # tự kiểm đẩy → xoá → kéo → so băm
```

**Ba luật cứng trong công cụ:**

1. **Chỉ nhánh đã khai** trong `config/data_lake.json` → `managed` mới được đẩy ra ngoài. Ngoài danh sách thì **từ chối kèm lý do** — để không ai lỡ đẩy dữ liệu trên đường đọc hằng ngày ra chỗ phải chờ tải.
2. **Không ghi đè im lặng.** Kéo về mà file local khác mã băm → báo và giữ nguyên; chỉ ghi đè với `--force`.
3. **Kéo về sai mã băm ⇒ xoá bản vừa tải**, không để lại file hỏng cho phân tích dùng.

## 4. Kho — đổi một trường là xong

| Kho | Khai gì | Ghi chú |
|---|---|---|
| `local_dir` | `path` | Thư mục trên máy / ổ mạng. Dùng để kiểm chứng vòng đẩy-kéo. |
| `gdrive_shared` | `root_folder_id` | Tài khoản dịch vụ **chỉ ghi được Shared Drive**, KHÔNG ghi My Drive (lỗi 403 quota). |
| `gcs` | `bucket` | Tài khoản dịch vụ phải có quyền ghi object. |

Kho chưa khai đủ tham số → **báo lỗi rõ lúc chạy**, không lặng lẽ bỏ qua.

Đang khai: `backend: local_dir`, `path: null` → công cụ đòi `--store <thư mục>`. Chọn kho thật là việc cần một quyết định (chỗ chứa, ai được đọc) — xem §5.

## 5. Việc PHẢI có người quyết (chưa làm, cố ý)

1. **Chọn kho thật + quyền đọc.** Shared Drive nào / bucket nào, ai được đọc. Sau khi khai một trường là chạy được ngay.
2. **Có gỡ dữ liệu khỏi git hay không.** Công cụ này **không tự xoá gì**. `git rm --cached` chỉ ngừng theo dõi từ nay — **lịch sử cũ vẫn nằm trong repo**, nên clone vẫn nặng như trước. Muốn repo nhẹ thật thì phải **viết lại lịch sử** (`git filter-repo`), và hệ quả là **mọi người phải clone lại**; nhánh đang mở phải rebase. Đây là việc không đảo ngược được ở mức chia sẻ, nên chỉ làm khi có người chốt, chọn thời điểm cả nhóm rảnh, và làm một lần cho tất cả nhánh dữ liệu.
3. **Nhánh nào ra ngoài.** Danh sách hiện tại (2.235 file · 0,36 GB) là phần **nặng và ít đọc**. Cố ý **giữ trong git**: font + khung máy (engine ảnh cần lúc render — đưa ra ngoài là phá zero-setup), spine paid ads đã gộp + CSV ASO + Business Metrics (đường đọc hằng ngày), mọi file khai báo.

## 6. Khi thêm sản phẩm

Không phải làm gì thêm: glob trong `managed` viết theo `products/*/…` nên sản phẩm mới tự nằm trong phạm vi. Chạy `--build` sau mỗi lần nhận dữ liệu mới; `--verify` trước khi kết luận "thiếu data".
