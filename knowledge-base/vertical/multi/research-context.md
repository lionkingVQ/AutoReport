# Bối cảnh nghiên cứu — Ngành học nhiều ngôn ngữ (`multi`)

> **Cập nhật:** 25/09/2026 | **Nguồn:** phần CHUNG cho app học ngôn ngữ dời nguyên văn từ `.claude/skills/researcher/SKILL.md` và `.claude/agents/research-scout.md` (bản trước 25/09/2026), cùng nội dung với mục tương ứng trong `knowledge-base/vertical/ja/research-context.md` | **Yêu cầu bởi:** Leader MKT - LuongTD
> Skill nghiên cứu giữ PHƯƠNG PHÁP; file này giữ truy vấn, proxy, công thức sizing, benchmark của ngành. Đọc khi sản phẩm đang xét có `taxonomy.language = multi` trong `config/projects.json`.

---

## Phạm vi áp dụng

- Sản phẩm khai `taxonomy.language = multi` tại 25/09/2026: Todaii Super (`TS`), Panji (`PA`), 4You (`4U`).
- Trước 25/09/2026 các dòng dưới nằm thẳng trong skill và áp cho mọi sản phẩm học ngôn ngữ; khi tách phần riêng ngành ra khỏi skill, file này giữ lại đúng phần chung đó để hành vi của skill với ngành này không đổi. Segment, mùa vụ, nguồn tiếng nói người dùng và neo định vị RIÊNG của ngành này **chưa khai** — thêm vào đây khi có bằng chứng, đừng mượn của ngành `ja`.

## Segment

Chưa khai segment riêng của ngành. Câu hỏi thu thập chung của researcher Mode A: `Segment cụ thể? (người thi chứng chỉ / người học vì công việc / người học vì sở thích / all users)`.

## Bộ truy vấn

**Academic papers** (researcher Mode A, Bước 2):

```
1. Academic papers: "[topic] mobile language learning" / "[topic] MALL" / "[topic] L2 motivation"
```

**Industry reports** (researcher Mode A, Bước 2):

```
2. Industry reports: "[topic] language learning app" / "[topic] edtech subscription"
```

**Sizing, benchmark, hành vi** (researcher Mode B, Bước 2):

```
1. Market sizing: "[country] language learning market size", "[country] edtech market", "[country] mobile app spending"
2. Benchmarks: "language learning app retention benchmark", "subscription app CAC LTV [country]"
4. Cultural: "[country] digital payment adoption", "[country] mobile learning behavior"
```

**Thứ tự nguồn web của research-scout:**

```
   - **Secondary — web:** academic papers (MALL/L2 motivation) → industry reports (Statista/Sensor Tower/edtech) → public data (App Store/Reddit/forum). Proxy transparency: thiếu data niche → mở rộng "language learning" nhưng GHI RÕ "proxy + khoảng cách có thể lớn".
```

## Nhóm proxy

- Không có data cho niche hẹp của sản phẩm → mở rộng sang "language learning apps" hoặc "education apps" nhưng **ghi rõ đây là proxy** và khoảng cách có thể lớn.

## Sizing

```
bottom-up có công thức: dân số × %smartphone × %học ngôn ngữ target × %sẵn sàng trả × giá; ghi nguồn từng thừa số + dải sensitivity, KHÔNG chỉ 1 con số
```

## Benchmark

`Industry benchmarking (CAC/LTV/retention benchmarks cho language learning apps)`.

## Mùa vụ

Chưa khai mùa vụ đã kiểm của ngành này. Không có mốc đã kiểm thì không lập luận "sự kiện → urgency" khi chọn offer.
