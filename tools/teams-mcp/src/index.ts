import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { existsSync, readFileSync, renameSync, writeFileSync } from "fs";
import { basename, dirname, isAbsolute, resolve } from "path";
import { fileURLToPath } from "url";

type ToolArgs = Record<string, unknown>;

const currentDir = dirname(fileURLToPath(import.meta.url));
const toolRoot = ["src", "dist"].includes(basename(currentDir)) ? resolve(currentDir, "..") : currentDir;
const repoRoot = resolve(toolRoot, "..", "..");

const DEFAULT_CREDENTIALS = "config/teams-personal-credentials.json";
const GRAPH = "https://graph.microsoft.com/v1.0";
const READONLY = process.env.TEAMS_READONLY === "true";
const NOT_CONFIGURED = "teams chưa đăng nhập — chạy: python scripts/teams_oauth.py";

function credentialsPath(): string {
  const value = process.env.TEAMS_CREDENTIALS || DEFAULT_CREDENTIALS;
  return isAbsolute(value) ? value : resolve(repoRoot, value);
}

function textResponse(text: string, isError = false) {
  return {
    content: [{ type: "text" as const, text }],
    ...(isError ? { isError: true } : {}),
  };
}

// ── Auth: refresh_token (cá nhân, gitignored) → access_token Graph, cache trong RAM ──────────

type Credentials = {
  client_id: string;
  tenant: string;
  refresh_token: string;
  [key: string]: unknown;
};

let cachedToken: { value: string; expiresAt: number } | null = null;

function loadCredentials(): Credentials {
  const path = credentialsPath();
  if (!existsSync(path)) {
    throw new Error(`${NOT_CONFIGURED}\nThiếu file credentials: ${path}`);
  }
  let data: Record<string, unknown>;
  try {
    data = JSON.parse(readFileSync(path, "utf8")) as Record<string, unknown>;
  } catch (err: any) {
    throw new Error(`${NOT_CONFIGURED}\nKhông đọc được credentials: ${err.message}`);
  }
  const str = (key: string) => (typeof data[key] === "string" ? (data[key] as string) : "");
  const missing = ["client_id", "refresh_token"].filter((key) => !str(key));
  if (missing.length) {
    throw new Error(`${NOT_CONFIGURED}\nThiếu trường: ${missing.join(", ")} trong ${path}`);
  }
  return { ...data, client_id: str("client_id"), tenant: str("tenant") || "organizations", refresh_token: str("refresh_token") };
}

function persistRefreshToken(creds: Credentials, refreshToken: string) {
  // Microsoft xoay refresh_token mỗi lần đổi → phải ghi lại, không thì lần sau dùng token cũ đã chết.
  const path = credentialsPath();
  const tmp = `${path}.tmp`;
  writeFileSync(tmp, JSON.stringify({ ...creds, refresh_token: refreshToken }, null, 2) + "\n", "utf8");
  renameSync(tmp, path);
}

function decodeJwt(token: string): Record<string, any> {
  try {
    const payload = token.split(".")[1] ?? "";
    return JSON.parse(Buffer.from(payload.replace(/-/g, "+").replace(/_/g, "/"), "base64").toString("utf8"));
  } catch {
    return {};
  }
}

async function accessToken(): Promise<string> {
  if (cachedToken && cachedToken.expiresAt - 60_000 > Date.now()) return cachedToken.value;

  const creds = loadCredentials();
  const res = await fetch(`https://login.microsoftonline.com/${creds.tenant}/oauth2/v2.0/token`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      client_id: creds.client_id,
      grant_type: "refresh_token",
      refresh_token: creds.refresh_token,
      scope: "https://graph.microsoft.com/.default offline_access",
    }),
  });
  const body: any = await res.json().catch(() => ({}));
  if (!res.ok || !body.access_token) {
    const detail = String(body.error_description ?? body.error ?? res.statusText).split("\r\n")[0];
    throw new Error(`${NOT_CONFIGURED}\nMicrosoft từ chối làm mới phiên (${res.status}): ${detail}`);
  }
  if (body.refresh_token && body.refresh_token !== creds.refresh_token) {
    persistRefreshToken(creds, body.refresh_token);
  }
  cachedToken = { value: body.access_token, expiresAt: Date.now() + Number(body.expires_in ?? 3600) * 1000 };
  return cachedToken.value;
}

// ── Graph helper ─────────────────────────────────────────────────────────────────────────────

class GraphError extends Error {
  constructor(public status: number, public code: string, message: string) {
    super(message);
  }
}

async function graph(method: string, path: string, opts: { query?: Record<string, string>; body?: unknown } = {}): Promise<any> {
  const url = path.startsWith("http") ? path : `${GRAPH}${path}${opts.query ? "?" + new URLSearchParams(opts.query).toString() : ""}`;
  for (let attempt = 0; ; attempt++) {
    const res = await fetch(url, {
      method,
      headers: {
        Authorization: `Bearer ${await accessToken()}`,
        ...(opts.body ? { "Content-Type": "application/json" } : {}),
      },
      body: opts.body ? JSON.stringify(opts.body) : undefined,
    });
    if ((res.status === 429 || res.status === 503) && attempt < 3) {
      const wait = Math.min(Number(res.headers.get("retry-after") ?? 2 + attempt * 3), 30);
      await new Promise((done) => setTimeout(done, wait * 1000));
      continue;
    }
    const text = await res.text();
    const json: any = text ? (() => { try { return JSON.parse(text); } catch { return { raw: text }; } })() : {};
    if (!res.ok) {
      const code = json.error?.code ?? String(res.status);
      let message = json.error?.message ?? res.statusText;
      if (res.status === 403 || res.status === 401) {
        message += " — thiếu quyền cho thao tác này; gọi teams_whoami để xem quyền đã cấp.";
      }
      throw new GraphError(res.status, code, `Graph ${method} ${path.replace(GRAPH, "")} → ${res.status} ${code}: ${message}`);
    }
    return json;
  }
}

async function graphPages(path: string, query: Record<string, string>, limit: number, stop?: (item: any) => boolean): Promise<any[]> {
  const items: any[] = [];
  let next: string | undefined = undefined;
  let first = true;
  while (items.length < limit) {
    const page: any = first ? await graph("GET", path, { query }) : await graph("GET", next!);
    first = false;
    for (const item of page.value ?? []) {
      if (stop && stop(item)) return items;
      items.push(item);
      if (items.length >= limit) return items;
    }
    next = page["@odata.nextLink"];
    if (!next) break;
  }
  return items;
}

// ── Helpers ──────────────────────────────────────────────────────────────────────────────────

function stringArg(args: ToolArgs, key: string): string {
  const value = args[key];
  if (typeof value !== "string" || !value) throw new Error(`Thiếu hoặc sai kiểu tham số '${key}'.`);
  return value;
}

function optionalString(args: ToolArgs, key: string): string | undefined {
  const value = args[key];
  return typeof value === "string" && value ? value : undefined;
}

function limitArg(args: ToolArgs, fallback: number, max: number): number {
  const value = Number(args.limit ?? fallback);
  return Number.isFinite(value) && value > 0 ? Math.min(Math.floor(value), max) : fallback;
}

function requireSend(args: ToolArgs, action: string) {
  if (READONLY) throw new Error(`teams đang bật TEAMS_READONLY=true — không thể ${action}.`);
  if (args.confirm !== true) {
    throw new Error(`Lệnh này ${action} thật trên Teams (người khác sẽ thấy). Xác nhận nội dung + nơi nhận với user rồi gọi lại với confirm:true.`);
  }
}

function htmlToText(html: string): string {
  return html
    .replace(/<attachment[^>]*>\s*<\/attachment>/gi, "[đính kèm]")
    .replace(/<br\s*\/?>|<\/p>|<\/div>|<\/li>/gi, "\n")
    .replace(/<[^>]+>/g, "")
    .replace(/&nbsp;/g, " ")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&amp;/g, "&")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

function compactMessage(m: any) {
  const body = m.body ?? {};
  const text = body.contentType === "html" ? htmlToText(body.content ?? "") : String(body.content ?? "").trim();
  return {
    id: m.id,
    reply_to_id: m.replyToId || undefined,
    created: m.createdDateTime,
    edited: m.lastEditedDateTime || undefined,
    deleted: m.deletedDateTime ? true : undefined,
    type: m.messageType !== "message" ? m.messageType : undefined,
    from: m.from?.user?.displayName ?? m.from?.application?.displayName ?? undefined,
    subject: m.subject || undefined,
    text,
    importance: m.importance && m.importance !== "normal" ? m.importance : undefined,
    mentions: m.mentions?.length ? m.mentions.map((x: any) => x.mentionText) : undefined,
    attachments: m.attachments?.length
      ? m.attachments.map((a: any) => ({ name: a.name, type: a.contentType, url: a.contentUrl || undefined }))
      : undefined,
    url: m.webUrl || undefined,
  };
}

function messageBody(args: ToolArgs) {
  const content = stringArg(args, "content");
  const format = optionalString(args, "format") === "html" ? "html" : "text";
  return { body: { contentType: format, content } };
}

const confirmProp = { type: "boolean", description: "Bắt buộc true. Chỉ đặt sau khi user đã xác nhận nội dung + nơi nhận." };

const server = new Server(
  { name: "teams", version: "1.0.0" },
  { capabilities: { tools: {} } }
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [
    {
      name: "teams_whoami",
      description: "Tài khoản Microsoft đang đăng nhập + danh sách quyền Graph đã được cấp (dùng để biết tool nào dùng được).",
      inputSchema: { type: "object", properties: {} },
    },
    {
      name: "teams_list_teams",
      description: "Liệt kê các Team mà tài khoản đang tham gia (id + tên).",
      inputSchema: { type: "object", properties: {} },
    },
    {
      name: "teams_list_channels",
      description: "Liệt kê channel của một Team.",
      inputSchema: {
        type: "object",
        properties: { team_id: { type: "string", description: "id từ teams_list_teams" } },
        required: ["team_id"],
      },
    },
    {
      name: "teams_list_channel_messages",
      description: "Đọc tin nhắn gốc mới nhất trong một channel (mới → cũ). Cần quyền ChannelMessage.Read.All — nếu 403 thì tenant chưa cấp, xem teams_whoami.",
      inputSchema: {
        type: "object",
        properties: {
          team_id: { type: "string" },
          channel_id: { type: "string" },
          limit: { type: "number", description: "Số tin tối đa, mặc định 20, tối đa 50" },
          since: { type: "string", description: "Chỉ lấy tin từ thời điểm này (ISO 8601, ví dụ 2026-10-01T00:00:00Z)" },
        },
        required: ["team_id", "channel_id"],
      },
    },
    {
      name: "teams_list_message_replies",
      description: "Đọc các trả lời (thread) của một tin nhắn channel. Cần quyền ChannelMessage.Read.All.",
      inputSchema: {
        type: "object",
        properties: {
          team_id: { type: "string" },
          channel_id: { type: "string" },
          message_id: { type: "string" },
          limit: { type: "number", description: "Mặc định 50, tối đa 50" },
        },
        required: ["team_id", "channel_id", "message_id"],
      },
    },
    {
      name: "teams_list_chats",
      description: "Liệt kê chat của tài khoản (1:1, nhóm, họp), mới cập nhật nhất trước. Kèm danh sách thành viên.",
      inputSchema: {
        type: "object",
        properties: {
          chat_type: { type: "string", enum: ["oneOnOne", "group", "meeting"], description: "Lọc theo loại chat" },
          query: { type: "string", description: "Lọc theo chữ trong tên chat hoặc tên thành viên (không phân biệt hoa thường)" },
          limit: { type: "number", description: "Mặc định 20, tối đa 50" },
        },
      },
    },
    {
      name: "teams_list_chat_messages",
      description: "Đọc tin nhắn mới nhất của một chat (mới → cũ).",
      inputSchema: {
        type: "object",
        properties: {
          chat_id: { type: "string", description: "id từ teams_list_chats" },
          limit: { type: "number", description: "Mặc định 20, tối đa 50" },
          since: { type: "string", description: "Chỉ lấy tin từ thời điểm này (ISO 8601)" },
        },
        required: ["chat_id"],
      },
    },
    {
      name: "teams_open_chat",
      description: "Tạo (hoặc lấy lại nếu đã có) chat 1:1 với một người theo email công ty; truyền nhiều email để tạo chat nhóm. Trả chat_id để gửi tin. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          emails: { type: "array", items: { type: "string" }, description: "Email (UPN) người cần chat — không gồm chính mình" },
          topic: { type: "string", description: "Tên chat nhóm (chỉ dùng khi ≥2 người)" },
          confirm: confirmProp,
        },
        required: ["emails", "confirm"],
      },
    },
    {
      name: "teams_send_chat_message",
      description: "Gửi tin vào một chat. NGƯỜI KHÁC SẼ THẤY — xác nhận nội dung + người nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          chat_id: { type: "string" },
          content: { type: "string", description: "Nội dung tin" },
          format: { type: "string", enum: ["text", "html"], description: "Mặc định text (giữ xuống dòng). html cho in đậm/link/bảng." },
          confirm: confirmProp,
        },
        required: ["chat_id", "content", "confirm"],
      },
    },
    {
      name: "teams_send_channel_message",
      description: "Đăng bài mới vào một channel. CẢ TEAM SẼ THẤY — xác nhận nội dung + channel với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          team_id: { type: "string" },
          channel_id: { type: "string" },
          content: { type: "string" },
          subject: { type: "string", description: "Tiêu đề bài (tuỳ chọn)" },
          format: { type: "string", enum: ["text", "html"], description: "Mặc định text" },
          confirm: confirmProp,
        },
        required: ["team_id", "channel_id", "content", "confirm"],
      },
    },
    {
      name: "teams_reply_channel_message",
      description: "Trả lời vào thread của một bài trong channel. CẢ TEAM SẼ THẤY — xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          team_id: { type: "string" },
          channel_id: { type: "string" },
          message_id: { type: "string", description: "id bài gốc cần trả lời" },
          content: { type: "string" },
          format: { type: "string", enum: ["text", "html"], description: "Mặc định text" },
          confirm: confirmProp,
        },
        required: ["team_id", "channel_id", "message_id", "content", "confirm"],
      },
    },
  ],
}));

server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name } = req.params;
  const args = (req.params.arguments ?? {}) as ToolArgs;

  try {
    if (name === "teams_whoami") {
      const me = await graph("GET", "/me", { query: { $select: "id,displayName,mail,userPrincipalName" } });
      const claims = decodeJwt(await accessToken());
      return textResponse(JSON.stringify({
        user: me.displayName,
        email: me.mail ?? me.userPrincipalName,
        user_id: me.id,
        tenant_id: claims.tid,
        granted_scopes: String(claims.scp ?? "").split(" ").filter(Boolean),
        read_only: READONLY,
      }, null, 2));
    }

    if (name === "teams_list_teams") {
      const teams = await graphPages("/me/joinedTeams", {}, 200);
      return textResponse(JSON.stringify(teams.map((t) => ({ id: t.id, name: t.displayName, description: t.description || undefined })), null, 2));
    }

    if (name === "teams_list_channels") {
      const channels = await graphPages(`/teams/${encodeURIComponent(stringArg(args, "team_id"))}/channels`, {}, 200);
      return textResponse(JSON.stringify(channels.map((c) => ({
        id: c.id,
        name: c.displayName,
        type: c.membershipType,
        description: c.description || undefined,
      })), null, 2));
    }

    if (name === "teams_list_channel_messages") {
      const since = optionalString(args, "since");
      const sinceMs = since ? Date.parse(since) : NaN;
      if (since && Number.isNaN(sinceMs)) throw new Error("'since' không phải thời điểm ISO 8601 hợp lệ.");
      const limit = limitArg(args, 20, 50);
      const messages = await graphPages(
        `/teams/${encodeURIComponent(stringArg(args, "team_id"))}/channels/${encodeURIComponent(stringArg(args, "channel_id"))}/messages`,
        { $top: String(Math.min(limit, 50)) },
        limit,
        since ? (m) => Date.parse(m.createdDateTime) < sinceMs : undefined,
      );
      return textResponse(JSON.stringify(messages.map(compactMessage), null, 2));
    }

    if (name === "teams_list_message_replies") {
      const limit = limitArg(args, 50, 50);
      const replies = await graphPages(
        `/teams/${encodeURIComponent(stringArg(args, "team_id"))}/channels/${encodeURIComponent(stringArg(args, "channel_id"))}/messages/${encodeURIComponent(stringArg(args, "message_id"))}/replies`,
        { $top: String(limit) },
        limit,
      );
      return textResponse(JSON.stringify(replies.map(compactMessage), null, 2));
    }

    if (name === "teams_list_chats") {
      const limit = limitArg(args, 20, 50);
      const chatType = optionalString(args, "chat_type");
      const query = optionalString(args, "query")?.toLowerCase();
      // Lọc phía client: lọc phía server của /me/chats hạn chế và không đổi được số trang phải quét.
      const chats = await graphPages("/me/chats", { $expand: "members", $top: "50", $orderby: "lastMessagePreview/createdDateTime desc" }, 500);
      const rows = chats
        .filter((c) => !chatType || c.chatType === chatType)
        .map((c) => ({
          id: c.id,
          type: c.chatType,
          topic: c.topic || undefined,
          members: (c.members ?? []).map((m: any) => m.displayName).filter(Boolean),
          last_message_at: c.lastMessagePreview?.createdDateTime ?? c.lastUpdatedDateTime,
          last_message_preview: c.lastMessagePreview?.body?.content ? htmlToText(c.lastMessagePreview.body.content).slice(0, 120) : undefined,
        }))
        .filter((c) => !query || `${c.topic ?? ""} ${c.members.join(" ")}`.toLowerCase().includes(query))
        .slice(0, limit);
      return textResponse(JSON.stringify(rows, null, 2));
    }

    if (name === "teams_list_chat_messages") {
      const since = optionalString(args, "since");
      const sinceMs = since ? Date.parse(since) : NaN;
      if (since && Number.isNaN(sinceMs)) throw new Error("'since' không phải thời điểm ISO 8601 hợp lệ.");
      const limit = limitArg(args, 20, 50);
      const messages = await graphPages(
        `/chats/${encodeURIComponent(stringArg(args, "chat_id"))}/messages`,
        { $top: String(Math.min(limit, 50)), $orderby: "createdDateTime desc" },
        limit,
        since ? (m) => Date.parse(m.createdDateTime) < sinceMs : undefined,
      );
      return textResponse(JSON.stringify(messages.map(compactMessage), null, 2));
    }

    if (name === "teams_open_chat") {
      requireSend(args, "tạo chat");
      const emails = Array.isArray(args.emails) ? args.emails.filter((e): e is string => typeof e === "string" && e.includes("@")) : [];
      if (!emails.length) throw new Error("Thiếu 'emails' (ít nhất 1 email hợp lệ).");
      const me = await graph("GET", "/me", { query: { $select: "id" } });
      const member = (user: string) => ({
        "@odata.type": "#microsoft.graph.aadUserConversationMember",
        roles: ["owner"],
        "user@odata.bind": `https://graph.microsoft.com/v1.0/users('${user}')`,
      });
      const group = emails.length > 1;
      const topic = optionalString(args, "topic");
      const chat = await graph("POST", "/chats", {
        body: {
          chatType: group ? "group" : "oneOnOne",
          ...(group && topic ? { topic } : {}),
          members: [member(me.id), ...emails.map(member)],
        },
      });
      return textResponse(`Chat ${chat.chatType} sẵn sàng (chat_id: ${chat.id})\n${chat.webUrl ?? ""}`);
    }

    if (name === "teams_send_chat_message") {
      requireSend(args, "gửi tin vào chat");
      const msg = await graph("POST", `/chats/${encodeURIComponent(stringArg(args, "chat_id"))}/messages`, { body: messageBody(args) });
      return textResponse(`Đã gửi (message_id: ${msg.id})\n${msg.webUrl ?? ""}`);
    }

    if (name === "teams_send_channel_message") {
      requireSend(args, "đăng bài vào channel");
      const subject = optionalString(args, "subject");
      const msg = await graph(
        "POST",
        `/teams/${encodeURIComponent(stringArg(args, "team_id"))}/channels/${encodeURIComponent(stringArg(args, "channel_id"))}/messages`,
        { body: { ...(subject ? { subject } : {}), ...messageBody(args) } },
      );
      return textResponse(`Đã đăng (message_id: ${msg.id})\n${msg.webUrl ?? ""}`);
    }

    if (name === "teams_reply_channel_message") {
      requireSend(args, "trả lời vào channel");
      const msg = await graph(
        "POST",
        `/teams/${encodeURIComponent(stringArg(args, "team_id"))}/channels/${encodeURIComponent(stringArg(args, "channel_id"))}/messages/${encodeURIComponent(stringArg(args, "message_id"))}/replies`,
        { body: messageBody(args) },
      );
      return textResponse(`Đã trả lời (message_id: ${msg.id})\n${msg.webUrl ?? ""}`);
    }

    throw new Error(`Unknown tool: ${name}`);
  } catch (err: any) {
    return textResponse(`Error: ${err.message}`, true);
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
