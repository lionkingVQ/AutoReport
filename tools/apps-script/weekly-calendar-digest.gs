/**
 * Weekly Calendar Digest — Mazii
 * Gửi email tổng hợp event 7 ngày tới của 3 lịch team (Social/UA/IAM).
 *
 * CHẠY DƯỚI ACCOUNT: mazii.support@eupgroup.net (đã được share reader cả 3 lịch)
 *  → GmailApp gửi TỪ chính account này.
 *
 * SETUP (1 lần, tại script.google.com, đăng nhập mazii.support@eupgroup.net):
 *  1. New project → dán toàn bộ file này.
 *  2. Run `sendWeeklyDigest` → cấp quyền (Calendar + Gmail) → check mail test.
 *  3. Run `createTrigger` → từ đó thứ 2 hàng tuần 8h tự gửi.
 *  Thêm người nhận sau: thêm email vào mảng RECIPIENTS rồi Save (không cần làm lại trigger).
 */

// ===== CONFIG =====
const RECIPIENTS = ["luongtd@eupgroup.net"]; // thêm email vào đây sau này
const TZ = "Asia/Ho_Chi_Minh";
const CALENDARS = [
  { team: "💛 Social",   id: "b661b4c6cceaaab47cac08aa0be6d394cf03bf0cf6f704425f5f67917cf90949@group.calendar.google.com" },
  { team: "🔵 UA",       id: "4693445fd49f95b0cf4c5668eb73d1d2eaa7ca27ed85be799c186d48a934d460@group.calendar.google.com" },
  { team: "🟢 IAM",      id: "4e5c470218ff1f60c148d04f68da54bd5b2a970ba3c887ecb35f3f5161cfbcf4@group.calendar.google.com" },
  { team: "🩷 Campaign", id: "aa05b5def71bab50887ee04144e0631e8af6a033e19c1fac455fb13f47a4df2f@group.calendar.google.com" },
  { team: "💜 Product",  id: "5a06a8b897433d500e9cc1105553faac3b71930ba965ad55c25fa3bf97a2cc01@group.calendar.google.com" },
];

function sendWeeklyDigest() {
  const start = new Date(); start.setHours(0, 0, 0, 0);
  const end = new Date(start); end.setDate(end.getDate() + 7);

  let html = `<h2>Lịch 7 ngày tới (${fmtD(start)}–${fmtD(end)})</h2>`;
  let total = 0;
  for (const c of CALENDARS) {
    const cal = CalendarApp.getCalendarById(c.id);
    html += `<h3>${c.team}</h3>`;
    if (!cal) { html += `<p><i>(không truy cập được lịch)</i></p>`; continue; }
    const ev = cal.getEvents(start, end);
    total += ev.length;
    if (!ev.length) { html += `<p><i>Không có event.</i></p>`; continue; }
    html += "<ul>" + ev.map(function (e) {
      return `<li><b>${e.getTitle()}</b> — ${fmtDT(e.getStartTime())} → ${fmtDT(e.getEndTime())}</li>`;
    }).join("") + "</ul>";
  }
  if (!total) html += "<p>Tuần tới chưa có event nào.</p>";

  GmailApp.sendEmail(RECIPIENTS.join(","), `[Mazii] Lịch tuần ${fmtD(start)}`, "", { htmlBody: html });
}

function fmtD(d) { return Utilities.formatDate(d, TZ, "dd/MM"); }
function fmtDT(d) { return Utilities.formatDate(d, TZ, "EEE dd/MM HH:mm"); }

// Chạy 1 lần để đặt lịch tự gửi: thứ 2 hàng tuần lúc 8h sáng.
function createTrigger() {
  // Xóa trigger cũ (nếu chạy lại) để tránh trùng.
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === "sendWeeklyDigest") ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger("sendWeeklyDigest").timeBased()
    .onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(8).create();
}
