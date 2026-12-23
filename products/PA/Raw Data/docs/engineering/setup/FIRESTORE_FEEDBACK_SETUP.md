# Hướng dẫn Firestore cho Feedback (Panji)

*Cập nhật: 2026-08-06. Project: `bamii-d8ed4`. Bundle: `com.eup.bamii`.*

Feedback (v2.4.0) + Survey (v2.4.1) ghi vào Firestore collection **`feedback`** để team đọc. App vẫn chạy được nếu Firestore lỗi (lưu local trước, sync best-effort) — nhưng muốn **đọc feedback của user** thì cần Firestore setup đúng.

---

## 0. Trạng thái hiện tại (đã verify 2026-08-06)

| Mục | Trạng thái |
|---|---|
| Firestore DB | ✅ `(default)` — type `FIRESTORE_NATIVE`, **location `nam5` (US multi-region)** |
| Security rules | ✅ deployed (`firestore.rules`, có `match /feedback` create-only) |
| Collection `feedback` | ✅ đọc được, **0 doc** (chưa có tester device thật gửi) |
| Delete protection | ⬜ DISABLED (còn xoá/tạo lại được) |

> DB này được **firebase CLI tự tạo** khi deploy rules (nó cần DB tồn tại). Không phải anh bấm tay — nên nếu vào console thấy "đã có sẵn" là bình thường.

---

## 1. ⚠️ QUYẾT ĐỊNH TRƯỚC TIÊN: Region (`nam5` US vs Asia)

**Location Firestore KHÔNG đổi được sau khi có data.** Hiện `nam5` (Mỹ). Với app Vietnam-first:

| Dùng cho | `nam5` (US, hiện tại) | `asia-southeast1` (Singapore) |
|---|---|---|
| Feedback (ghi hiếm) | OK | OK |
| **v2.2 Cross-device Sync** (decks/cards, ghi nhiều) | ~200–300ms/lần từ VN | ~30–50ms/lần |

→ **Khuyến nghị:** nếu có kế hoạch v2.2 sync cho user VN → **tạo lại DB ở `asia-southeast1` NGAY** (đang 0 data nên miễn phí, sạch). Nếu chỉ dùng cho feedback thì `nam5` để yên cũng được.

### Cách tạo lại ở Asia (nếu chọn đổi)
```bash
# Cần gcloud + quyền owner. Xoá DB default hiện tại (0 data):
gcloud firestore databases delete "(default)" --project=bamii-d8ed4
# Tạo lại ở Singapore (Native mode):
gcloud firestore databases create --location=asia-southeast1 --type=firestore-native --project=bamii-d8ed4
# Deploy lại rules:
cd /Users/nguyenminh/bamii
firebase deploy --only firestore:rules --project bamii-d8ed4
```
> ⚠️ Chỉ chạy khi chắc chắn — xoá DB là không hoàn tác. Hiện 0 data nên an toàn, nhưng làm SAI sau khi có data thật thì mất hết.

---

## 2. Setup / Verify từ đầu (nếu làm lại trên máy mới)

**Cần:** firebase CLI đã login (`firebase login`) + quyền trên `bamii-d8ed4`.

```bash
cd /Users/nguyenminh/bamii

# (1) Kiểm tra đã login + thấy project chưa
firebase projects:list | grep bamii-d8ed4

# (2) DB đã tồn tại chưa
firebase firestore:databases:list --project bamii-d8ed4
#   → nếu CHƯA có: tạo (chọn region theo §1)
#   gcloud firestore databases create --location=asia-southeast1 --type=firestore-native --project=bamii-d8ed4

# (3) Deploy security rules (file firestore.rules trong repo)
firebase deploy --only firestore:rules --project bamii-d8ed4
#   → phải thấy "released rules firestore.rules to cloud.firestore" + "Deploy complete!"
```

Rules đã có sẵn trong repo: `firestore.rules`. Phần feedback:
```
match /feedback/{id} {
  allow create: if request.auth != null
                && request.resource.data.message is string
                && request.resource.data.message.size() <= 2000;
  allow read, update, delete: if false;   // chỉ team đọc qua console
}
```
Nghĩa: user (đã anonymous-auth) chỉ **tạo** feedback, không đọc/sửa/xoá của ai. Message ≤ 2000 ký tự (chống ghi rác).

---

## 3. Verify feedback chạy thật (cần device thật)

Firestore write **chỉ chạy trên iPhone/Android thật**, KHÔNG trên simulator.

1. Cài bản có feedback (≥ `2.4.0+18`) lên **iPhone thật** (TestFlight hoặc build device).
2. Trong app: **Settings → "Gửi góp ý"** → nhập text → Gửi. (Hoặc: hoàn tất 1 review session → gate 👎 → góp ý.)
3. Mở [Firestore console → collection `feedback`](https://console.firebase.google.com/project/bamii-d8ed4/firestore/data/~2Ffeedback) → thấy doc mới với `{uid, message, source, sentiment, createdAt}`.

**Doc ID dễ đọc** (không phải mã random): `{ngày}_{giờ}_{source}` — vd `2026-08-06_04-59-43-000_settings` → console list theo thời gian, nhìn ID biết ngay khi nào + từ đâu.

Mỗi doc feedback gồm: `message`, `source` (`review_gate`/`settings`/`survey`), `sentiment` (`negative`/null), `appVersion`, `locale`, `uid`, `createdAt` (serverTimestamp).

---

## 4. Đọc feedback (team)

- **Console (dễ nhất):** https://console.firebase.google.com/project/bamii-d8ed4/firestore/data/~2Ffeedback — sort theo `createdAt` desc.
- **CLI/query (tự động):** dùng service-account + Firestore REST/SDK query collection `feedback`. Có thể dựng cron báo Slack/email khi có feedback mới (chưa làm — nếu cần em set).

---

## 5. Còn lại cho Firebase đầy đủ (ngoài feedback — Blocker A)

| Mục | Trạng thái | Cần cho |
|---|---|---|
| Firestore DB + rules | ✅ done | Feedback (đã chạy được) |
| BigQuery export link | ⬜ | Funnel/retention analysis (đo NSM) |
| APNs key (push) | ⬜ | Notification / re-engagement |
| Firestore rules cho **v2.2 sync** (`users/**` đã có) | ✅ rule sẵn | Cross-device sync (chưa build) |

> ⚠️ **Lưu ý v2.2:** vì DB vừa tạo lần đầu, user-data sync (decks/settings) **trước giờ chưa từng chạy thật** (app degrade offline im lặng). Khi build v2.2 phải verify lại từ đầu.
