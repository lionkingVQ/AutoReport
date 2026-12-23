// Luật cửa sổ nhắn tin của TikTok Business Messaging API — tách riêng, thuần hàm, để test offline.
//
// Nguồn (đọc 27/10/2026):
//   business-api.tiktok.com/portal/docs/manage-direct-messages-for-a-business-account/v1.3
//     "You are prohibited from initiating a conversation or messaging any TikTok user who has not started a conversation with you."
//   business-api.tiktok.com/portal/docs/messaging-limits-for-business-messaging-api/v1.3 (hội thoại KHÔNG follow chéo)
//     - Sau tin đầu của người dùng: tối đa 10 tin trong 48 giờ.
//     - Người dùng trả lời: cửa sổ 48 giờ mới, KHÔNG giới hạn số tin.
//     - Quá 48 giờ kể từ lần trả lời cuối của người dùng: tối đa 3 tin nữa, cho tới khi họ nhắn lại.
//   .../send-a-message-to-a-conversation/v1.3: mỗi tin mới của cùng người dùng mở lại một cửa sổ 48 giờ / 10 tin.
//
// Đây là bước KIỂM TRƯỚC để không gọi API vô ích; TikTok vẫn là bên chặn cuối cùng. Chỉ nhìn được tối đa 20 tin
// gần nhất (content/list) nên kết quả là ƯỚC LƯỢNG và được ghi rõ trong `note`.

export const WINDOW_MS = 48 * 60 * 60 * 1000;
export const INITIAL_LIMIT = 10;
export const INACTIVE_LIMIT = 3;

export type Side = "me" | "them" | "unknown";
export type WindowState = "NO_INBOUND" | "UNKNOWN_DIRECTION" | "ACTIVE" | "INITIAL" | "INACTIVE";

export interface TimedMessage {
  ts: number;
  side: Side;
}

export interface WindowInfo {
  state: WindowState;
  can_send: boolean;
  reason: string;
  last_inbound_at?: string;
  window_ends_at?: string;
  sent_in_window?: number;
  remaining_estimate?: number | "unlimited";
  note: string;
}

/** Giải nghĩa 5 trạng thái cho agent/người đọc (đưa vào mô tả tool và kết quả đọc tin). */
export const STATE_MEANING: Record<WindowState, string> = {
  NO_INBOUND: "chưa có tin nào của người dùng trong các tin nhìn thấy → cấm gửi (API cấm mở hội thoại)",
  UNKNOWN_DIRECTION: "không phân biệt được bên gửi → cấm gửi cho an toàn",
  INITIAL: "người dùng nhắn, mình chưa được họ trả lời lại → tối đa 10 tin trong 48 giờ",
  ACTIVE: "người dùng vừa trả lời trong 48 giờ → gửi thoải mái tới hết cửa sổ",
  INACTIVE: "quá 48 giờ kể từ tin cuối của họ → chỉ còn tối đa 3 tin cho tới khi họ nhắn lại",
};

const NOTE =
  "Ước lượng từ tối đa 20 tin gần nhất. Luật 10 tin/48 giờ và 3 tin sau 48 giờ áp cho hội thoại không follow chéo; TikTok kiểm tra lại ở phía họ và từ chối nếu vượt.";

const iso = (ms: number) => new Date(ms).toISOString();

export function computeWindow(messages: TimedMessage[], now: number): WindowInfo {
  const msgs = [...messages].sort((a, b) => a.ts - b.ts);
  const inbound = msgs.filter((m) => m.side === "them");

  if (!inbound.length) {
    if (msgs.some((m) => m.side === "unknown")) {
      return {
        state: "UNKNOWN_DIRECTION",
        can_send: false,
        reason: "Không phân biệt được tin nào là của người dùng (tín hiệu về bên gửi thiếu hoặc mâu thuẫn nhau) nên không gửi. Báo người phụ trách kỹ thuật kèm conversation_id.",
        note: NOTE,
      };
    }
    return {
      state: "NO_INBOUND",
      can_send: false,
      reason: "Không thấy tin nào của người dùng trong các tin gần nhất. API chính thức cấm khởi tạo hội thoại hoặc nhắn người chưa nhắn trước — chỉ trả lời được người đã nhắn tới. (Cũng có thể người nhắn đăng ký ở EEA/Thụy Sĩ/Anh: TikTok không trả tin của họ qua API.)",
      note: NOTE,
    };
  }

  const lastIn = inbound[inbound.length - 1].ts;
  const outboundSince = (from: number) => msgs.filter((m) => m.side === "me" && m.ts >= from).length;
  // "Người dùng trả lời" = tin của họ đến SAU ít nhất một tin của mình.
  const replied = msgs.some((m) => m.side === "me" && m.ts < lastIn);
  const windowEnd = lastIn + WINDOW_MS;
  const base = { last_inbound_at: iso(lastIn), window_ends_at: iso(windowEnd), note: NOTE };

  if (now - lastIn <= WINDOW_MS) {
    const sent = outboundSince(lastIn);
    if (replied) {
      return {
        state: "ACTIVE",
        can_send: true,
        reason: "Người dùng vừa trả lời trong 48 giờ qua: được nhắn không giới hạn tới hết cửa sổ.",
        sent_in_window: sent,
        remaining_estimate: "unlimited",
        ...base,
      };
    }
    const remaining = Math.max(0, INITIAL_LIMIT - sent);
    return {
      state: "INITIAL",
      can_send: remaining > 0,
      reason: remaining > 0
        ? `Cửa sổ 48 giờ sau tin của người dùng: đã gửi ${sent}/${INITIAL_LIMIT} tin.`
        : `Đã đủ ${INITIAL_LIMIT} tin trong cửa sổ 48 giờ kể từ tin của người dùng; chờ họ nhắn lại.`,
      sent_in_window: sent,
      remaining_estimate: remaining,
      ...base,
    };
  }

  const sent = outboundSince(windowEnd);
  const remaining = Math.max(0, INACTIVE_LIMIT - sent);
  return {
    state: "INACTIVE",
    can_send: remaining > 0,
    reason: remaining > 0
      ? `Quá 48 giờ kể từ tin cuối của người dùng: chỉ còn gửi được thêm ${remaining}/${INACTIVE_LIMIT} tin cho tới khi họ nhắn lại.`
      : `Quá 48 giờ kể từ tin cuối của người dùng và đã dùng hết ${INACTIVE_LIMIT} tin cho phép; chờ họ nhắn lại.`,
    sent_in_window: sent,
    remaining_estimate: remaining,
    ...base,
  };
}
