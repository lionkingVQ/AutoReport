import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { google } from "googleapis";
import { existsSync, readFileSync } from "fs";
import { basename, dirname, isAbsolute, resolve } from "path";
import { fileURLToPath } from "url";

type ToolArgs = Record<string, unknown>;

const currentDir = dirname(fileURLToPath(import.meta.url));
const toolRoot = ["src", "dist"].includes(basename(currentDir)) ? resolve(currentDir, "..") : currentDir;
const repoRoot = resolve(toolRoot, "..", "..");

const DEFAULT_CREDENTIALS = "config/gcal-personal-credentials.json";
const DEFAULT_TZ = process.env.GCAL_TZ || "Asia/Ho_Chi_Minh";
const READONLY = process.env.GCAL_READONLY === "true";
const NOT_CONFIGURED = "gcal-personal chưa cấu hình — chạy: python scripts/gcal_oauth.py";

function credentialsPath(): string {
  const value = process.env.GCAL_CREDENTIALS || DEFAULT_CREDENTIALS;
  return isAbsolute(value) ? value : resolve(repoRoot, value);
}

function textResponse(text: string, isError = false) {
  return {
    content: [{ type: "text" as const, text }],
    ...(isError ? { isError: true } : {}),
  };
}

function loadAuth() {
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

  const clientId = typeof data.client_id === "string" ? data.client_id : "";
  const clientSecret = typeof data.client_secret === "string" ? data.client_secret : "";
  const refreshToken = typeof data.refresh_token === "string" ? data.refresh_token : "";
  const redirectUri = typeof data.redirect_uri === "string" && data.redirect_uri
    ? data.redirect_uri
    : "http://127.0.0.1:8767/callback";

  const missing = [
    !clientId ? "client_id" : "",
    !clientSecret ? "client_secret" : "",
    !refreshToken ? "refresh_token" : "",
  ].filter(Boolean);
  if (missing.length) {
    throw new Error(`${NOT_CONFIGURED}\nThiếu trường: ${missing.join(", ")} trong ${path}`);
  }

  const auth = new google.auth.OAuth2(clientId, clientSecret, redirectUri);
  auth.setCredentials({ refresh_token: refreshToken });
  return auth;
}

function calendarApi() {
  return google.calendar({ version: "v3", auth: loadAuth() });
}

function calendarId(args: ToolArgs): string {
  return typeof args.calendar_id === "string" && args.calendar_id ? args.calendar_id : "primary";
}

function stringArg(args: ToolArgs, key: string): string {
  const value = args[key];
  if (typeof value !== "string" || !value) {
    throw new Error(`Thiếu hoặc sai kiểu tham số '${key}'.`);
  }
  return value;
}

function optionalString(args: ToolArgs, key: string): string | undefined {
  const value = args[key];
  return typeof value === "string" ? value : undefined;
}

function hasArg(args: ToolArgs, key: string): boolean {
  return Object.prototype.hasOwnProperty.call(args, key);
}

function timezone(args: ToolArgs): string {
  const value = optionalString(args, "timezone") || optionalString(args, "time_zone");
  return value || DEFAULT_TZ;
}

function isDateOnly(value: string): boolean {
  return /^\d{4}-\d{2}-\d{2}$/.test(value);
}

function eventTime(value: string, args: ToolArgs) {
  const allDay = typeof args.all_day === "boolean" ? args.all_day : isDateOnly(value);
  return allDay ? { date: value } : { dateTime: value, timeZone: timezone(args) };
}

function attendees(args: ToolArgs) {
  const value = args.attendees;
  if (!Array.isArray(value)) return undefined;
  return value.filter((email): email is string => typeof email === "string" && email.length > 0).map((email) => ({ email }));
}

function requireWritable(action: string) {
  if (READONLY) {
    throw new Error(`gcal-personal đang bật GCAL_READONLY=true — không thể ${action}.`);
  }
}

function compactEvent(event: any) {
  return {
    id: event.id,
    status: event.status,
    summary: event.summary,
    description: event.description,
    start: event.start?.dateTime ?? event.start?.date,
    end: event.end?.dateTime ?? event.end?.date,
    timezone: event.start?.timeZone ?? event.end?.timeZone,
    location: event.location,
    htmlLink: event.htmlLink,
    attendees: event.attendees?.map((attendee: any) => attendee.email),
  };
}

const server = new Server(
  { name: "gcal-personal", version: "1.0.0" },
  { capabilities: { tools: {} } }
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [
    {
      name: "gcal_list_calendars",
      description: "Liệt kê các calendar mà tài khoản Gmail cá nhân đang truy cập được.",
      inputSchema: {
        type: "object",
        properties: {},
      },
    },
    {
      name: "gcal_list_events",
      description: "Liệt kê event trong Google Calendar cá nhân.",
      inputSchema: {
        type: "object",
        properties: {
          calendar_id: { type: "string", description: "Calendar ID, mặc định primary" },
          time_min: { type: "string", description: "Lower bound RFC3339, ví dụ 2026-07-01T00:00:00+07:00" },
          time_max: { type: "string", description: "Upper bound RFC3339" },
          query: { type: "string", description: "Tìm kiếm text tự do" },
          max_results: { type: "number", description: "Số event tối đa, mặc định 20" },
          single_events: { type: "boolean", description: "Mặc định true để expand recurring events" },
        },
      },
    },
    {
      name: "gcal_get_event",
      description: "Lấy chi tiết một event theo event_id.",
      inputSchema: {
        type: "object",
        properties: {
          calendar_id: { type: "string", description: "Calendar ID, mặc định primary" },
          event_id: { type: "string", description: "Event ID" },
        },
        required: ["event_id"],
      },
    },
    {
      name: "gcal_create_event",
      description: "Tạo event mới trên Google Calendar cá nhân. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          calendar_id: { type: "string", description: "Calendar ID, mặc định primary" },
          summary: { type: "string", description: "Tiêu đề event" },
          start: { type: "string", description: "RFC3339 dateTime hoặc YYYY-MM-DD cho all-day" },
          end: { type: "string", description: "RFC3339 dateTime hoặc YYYY-MM-DD cho all-day" },
          description: { type: "string" },
          location: { type: "string" },
          attendees: { type: "array", items: { type: "string" }, description: "Danh sách email người tham dự" },
          timezone: { type: "string", description: "IANA timezone, mặc định GCAL_TZ hoặc Asia/Ho_Chi_Minh" },
          all_day: { type: "boolean", description: "true nếu start/end là YYYY-MM-DD" },
        },
        required: ["summary", "start", "end"],
      },
    },
    {
      name: "gcal_update_event",
      description: "Cập nhật field của một event theo event_id. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          calendar_id: { type: "string", description: "Calendar ID, mặc định primary" },
          event_id: { type: "string", description: "Event ID" },
          summary: { type: "string" },
          start: { type: "string", description: "RFC3339 dateTime hoặc YYYY-MM-DD cho all-day" },
          end: { type: "string", description: "RFC3339 dateTime hoặc YYYY-MM-DD cho all-day" },
          description: { type: "string" },
          location: { type: "string" },
          attendees: { type: "array", items: { type: "string" }, description: "Danh sách email người tham dự" },
          timezone: { type: "string", description: "IANA timezone, mặc định GCAL_TZ hoặc Asia/Ho_Chi_Minh" },
          all_day: { type: "boolean", description: "true nếu start/end là YYYY-MM-DD" },
        },
        required: ["event_id"],
      },
    },
    {
      name: "gcal_delete_event",
      description: "Xóa một event theo event_id. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          calendar_id: { type: "string", description: "Calendar ID, mặc định primary" },
          event_id: { type: "string", description: "Event ID" },
        },
        required: ["event_id"],
      },
    },
    {
      name: "gcal_quick_add",
      description: "Tạo event bằng natural language text qua Google Calendar quickAdd. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          calendar_id: { type: "string", description: "Calendar ID, mặc định primary" },
          text: { type: "string", description: "Natural language event text" },
        },
        required: ["text"],
      },
    },
  ],
}));

server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name } = req.params;
  const args = (req.params.arguments ?? {}) as ToolArgs;

  try {
    if (name === "gcal_list_calendars") {
      const calendar = calendarApi();
      const calendars: any[] = [];
      let pageToken: string | undefined;
      do {
        const res = await calendar.calendarList.list({ pageToken });
        calendars.push(...(res.data.items ?? []));
        pageToken = res.data.nextPageToken ?? undefined;
      } while (pageToken);

      return textResponse(JSON.stringify(calendars.map((item) => ({
        id: item.id,
        summary: item.summary,
        primary: item.primary,
        accessRole: item.accessRole,
        timeZone: item.timeZone,
        selected: item.selected,
        hidden: item.hidden,
      })), null, 2));
    }

    if (name === "gcal_list_events") {
      const calendar = calendarApi();
      const singleEvents = args.single_events !== false;
      const requestedMax = Number(args.max_results ?? 20);
      // Không truyền time_min → mặc định từ thời điểm hiện tại (sự kiện SẮP TỚI),
      // tránh trả về sự kiện cũ nhất trong lịch (vd sinh nhật nhiều năm trước).
      const timeMin = (optionalString(args, "time_min") || "").trim() || new Date().toISOString();
      const res = await calendar.events.list({
        calendarId: calendarId(args),
        timeMin,
        timeMax: optionalString(args, "time_max"),
        q: optionalString(args, "query"),
        maxResults: Number.isFinite(requestedMax) ? Math.min(requestedMax, 2500) : 20,
        singleEvents,
        orderBy: singleEvents ? "startTime" : undefined,
      });
      return textResponse(JSON.stringify((res.data.items ?? []).map(compactEvent), null, 2));
    }

    if (name === "gcal_get_event") {
      const calendar = calendarApi();
      const res = await calendar.events.get({
        calendarId: calendarId(args),
        eventId: stringArg(args, "event_id"),
      });
      return textResponse(JSON.stringify(res.data, null, 2));
    }

    if (name === "gcal_create_event") {
      requireWritable("tạo event");
      const calendar = calendarApi();
      const res = await calendar.events.insert({
        calendarId: calendarId(args),
        requestBody: {
          summary: stringArg(args, "summary"),
          description: optionalString(args, "description"),
          location: optionalString(args, "location"),
          start: eventTime(stringArg(args, "start"), args),
          end: eventTime(stringArg(args, "end"), args),
          attendees: attendees(args),
        },
      });
      return textResponse(`Created event "${res.data.summary}" (id: ${res.data.id})\n${res.data.htmlLink ?? ""}`);
    }

    if (name === "gcal_update_event") {
      requireWritable("cập nhật event");
      const calendar = calendarApi();
      const body: any = {};
      if (hasArg(args, "summary")) body.summary = optionalString(args, "summary") ?? "";
      if (hasArg(args, "description")) body.description = optionalString(args, "description") ?? "";
      if (hasArg(args, "location")) body.location = optionalString(args, "location") ?? "";
      if (hasArg(args, "start")) body.start = eventTime(stringArg(args, "start"), args);
      if (hasArg(args, "end")) body.end = eventTime(stringArg(args, "end"), args);
      if (hasArg(args, "attendees")) body.attendees = attendees(args) ?? [];

      const res = await calendar.events.patch({
        calendarId: calendarId(args),
        eventId: stringArg(args, "event_id"),
        requestBody: body,
      });
      return textResponse(`Updated event "${res.data.summary}" (id: ${res.data.id})`);
    }

    if (name === "gcal_delete_event") {
      requireWritable("xóa event");
      const calendar = calendarApi();
      const eventId = stringArg(args, "event_id");
      await calendar.events.delete({
        calendarId: calendarId(args),
        eventId,
      });
      return textResponse(`Deleted event ${eventId}`);
    }

    if (name === "gcal_quick_add") {
      requireWritable("quick add event");
      const calendar = calendarApi();
      const res = await calendar.events.quickAdd({
        calendarId: calendarId(args),
        text: stringArg(args, "text"),
      });
      return textResponse(`Created event "${res.data.summary}" (id: ${res.data.id})\n${res.data.htmlLink ?? ""}`);
    }

    throw new Error(`Unknown tool: ${name}`);
  } catch (err: any) {
    return textResponse(`Error: ${err.message}`, true);
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
