import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { google } from "googleapis";
import { readFileSync } from "fs";
import { dirname, join } from "path";

const KEY_FILE = process.env.GOOGLE_SERVICE_ACCOUNT_KEY!;
if (!KEY_FILE) throw new Error("GOOGLE_SERVICE_ACCOUNT_KEY env var is required");

const auth = new google.auth.GoogleAuth({
  keyFile: KEY_FILE,
  scopes: [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/calendar",
  ],
});

const sheetsApi = google.sheets({ version: "v4", auth });
const docsApi = google.docs({ version: "v1", auth });
const driveApi = google.drive({ version: "v3", auth });
const calendarApi = google.calendar({ version: "v3", auth });

// SA sở hữu primary calendar của chính nó → mặc định "primary".
// Override qua env GOOGLE_CALENDAR_ID nếu dùng 1 lịch team được share riêng.
const CALENDAR_ID = process.env.GOOGLE_CALENDAR_ID || "primary";
const DEFAULT_TZ = process.env.GOOGLE_CALENDAR_TZ || "Asia/Ho_Chi_Minh";

// Map team → { calendarId, colorId }. Ưu tiên env GOOGLE_TEAM_CALENDARS (per-machine),
// fallback đọc config/team-calendars.json (committed → portable cho mọi máy nhân sự).
let TEAM_CALENDARS: Record<string, { calendarId: string; colorId?: string; name?: string }> = {};
try {
  if (process.env.GOOGLE_TEAM_CALENDARS) {
    TEAM_CALENDARS = JSON.parse(process.env.GOOGLE_TEAM_CALENDARS);
  } else {
    TEAM_CALENDARS = JSON.parse(readFileSync(join(dirname(KEY_FILE), "team-calendars.json"), "utf8"));
  }
} catch {
  TEAM_CALENDARS = {};
}

// Ưu tiên: team (lookup map) → calendar_id (explicit) → CALENDAR_ID (default).
// colorId: color_id explicit → colorId của team → none.
function resolveCalendar(a: any): { calendarId: string; colorId?: string } {
  const team = a?.team as string | undefined;
  if (team && TEAM_CALENDARS[team]) {
    return {
      calendarId: TEAM_CALENDARS[team].calendarId,
      colorId: (a?.color_id as string) ?? TEAM_CALENDARS[team].colorId,
    };
  }
  return {
    calendarId: (a?.calendar_id as string) || CALENDAR_ID,
    colorId: a?.color_id as string | undefined,
  };
}

// Extract plain text from Google Docs body content
function extractDocText(doc: any): string {
  const lines: string[] = [];
  for (const block of doc.body?.content ?? []) {
    if (block.paragraph) {
      const text = (block.paragraph.elements ?? [])
        .map((el: any) => el.textRun?.content ?? "")
        .join("");
      if (text.trim()) lines.push(text.trimEnd());
    } else if (block.table) {
      for (const row of block.table.tableRows ?? []) {
        const cells = (row.tableCells ?? []).map((cell: any) =>
          (cell.content ?? [])
            .flatMap((b: any) =>
              (b.paragraph?.elements ?? []).map((el: any) => el.textRun?.content ?? "")
            )
            .join("")
            .trim()
        );
        lines.push(cells.join(" | "));
      }
    }
  }
  return lines.join("\n");
}

const server = new Server(
  { name: "google-workspace", version: "1.0.0" },
  { capabilities: { tools: {} } }
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [
    {
      name: "sheets_read",
      description: "Read values from a Google Spreadsheet range. Returns 2D array of cell values.",
      inputSchema: {
        type: "object",
        properties: {
          spreadsheet_id: { type: "string", description: "Spreadsheet ID from the URL" },
          range: { type: "string", description: "A1 notation, e.g. 'Sheet1!A1:D20' or just 'Sheet1' for all data" },
        },
        required: ["spreadsheet_id", "range"],
      },
    },
    {
      name: "sheets_write",
      description: "Write (overwrite) values into a Google Spreadsheet range.",
      inputSchema: {
        type: "object",
        properties: {
          spreadsheet_id: { type: "string" },
          range: { type: "string", description: "A1 notation range to write into, e.g. 'Sheet1!A2:C4'" },
          values: {
            type: "array",
            description: "2D array of rows, e.g. [[\"col1\",\"col2\"],[\"val1\",\"val2\"]]",
          },
          value_input_option: {
            type: "string",
            enum: ["RAW", "USER_ENTERED"],
            description: "RAW = literal strings, USER_ENTERED = parse formulas/dates. Default: USER_ENTERED",
          },
        },
        required: ["spreadsheet_id", "range", "values"],
      },
    },
    {
      name: "sheets_append",
      description: "Append rows to a Google Spreadsheet after the last row that contains data.",
      inputSchema: {
        type: "object",
        properties: {
          spreadsheet_id: { type: "string" },
          range: { type: "string", description: "Sheet name or range to determine which sheet, e.g. 'Sheet1'" },
          values: { type: "array", description: "2D array of rows to append" },
        },
        required: ["spreadsheet_id", "range", "values"],
      },
    },
    {
      name: "sheets_list",
      description: "List all sheet tabs in a Google Spreadsheet with their names and dimensions.",
      inputSchema: {
        type: "object",
        properties: {
          spreadsheet_id: { type: "string" },
        },
        required: ["spreadsheet_id"],
      },
    },
    {
      name: "docs_read",
      description: "Read the full text content of a Google Doc.",
      inputSchema: {
        type: "object",
        properties: {
          document_id: { type: "string", description: "Document ID from the URL" },
        },
        required: ["document_id"],
      },
    },
    {
      name: "docs_append",
      description: "Append text to the end of a Google Doc, with optional heading style.",
      inputSchema: {
        type: "object",
        properties: {
          document_id: { type: "string" },
          text: { type: "string", description: "Text content to append" },
          style: {
            type: "string",
            enum: ["NORMAL_TEXT", "HEADING_1", "HEADING_2", "HEADING_3"],
            description: "Paragraph style. Default: NORMAL_TEXT",
          },
        },
        required: ["document_id", "text"],
      },
    },
    {
      name: "drive_list",
      description: "List files and folders in Google Drive accessible by the service account.",
      inputSchema: {
        type: "object",
        properties: {
          folder_id: {
            type: "string",
            description: "Folder ID to list contents of. Omit to list all files shared with this SA.",
          },
          query: {
            type: "string",
            description: "Additional Drive search query, e.g. \"name contains 'report'\"",
          },
          mime_type: {
            type: "string",
            description:
              "Filter by MIME type. Common values: 'application/vnd.google-apps.spreadsheet', 'application/vnd.google-apps.document', 'application/vnd.google-apps.folder'",
          },
          page_size: { type: "number", description: "Max results (default 50, max 100)" },
        },
        required: [],
      },
    },
    {
      name: "drive_search",
      description: "Search for files by name in Google Drive.",
      inputSchema: {
        type: "object",
        properties: {
          name: { type: "string", description: "File or folder name to search (partial match)" },
          mime_type: { type: "string", description: "Optional MIME type filter" },
        },
        required: ["name"],
      },
    },
    {
      name: "calendar_list_events",
      description: "List events. Truyền team (social/ua/iam) để xem lịch nhóm đó, hoặc calendar_id thủ công.",
      inputSchema: {
        type: "object",
        properties: {
          team: { type: "string", enum: ["social", "ua", "iam", "campaign", "product"], description: "Nhóm → tự chọn lịch nhóm" },
          calendar_id: { type: "string", description: "Override calendarId nếu không dùng team" },
          time_min: { type: "string", description: "Lower bound RFC3339, e.g. 2026-06-01T00:00:00+07:00" },
          time_max: { type: "string", description: "Upper bound RFC3339" },
          query: { type: "string", description: "Free text search" },
          max_results: { type: "number", description: "Max events (default 50, cap 250)" },
        },
      },
    },
    {
      name: "calendar_create_event",
      description: "Create an event (sale schedule, key event). Truyền team (social/ua/iam) → tự route đúng lịch + màu nhóm. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          team: { type: "string", enum: ["social", "ua", "iam", "campaign", "product"], description: "Nhóm → tự chọn lịch + màu (Social=vàng, UA=xanh dương đậm, IAM=xanh lá, Campaign=hồng, Product=tím)" },
          calendar_id: { type: "string", description: "Override calendarId nếu không dùng team" },
          color_id: { type: "string", description: "Event color 1-11 (override màu mặc định của team)" },
          summary: { type: "string", description: "Event title" },
          start: { type: "string", description: "Start: RFC3339 dateTime (2026-08-08T09:00:00+07:00) hoặc YYYY-MM-DD nếu all_day" },
          end: { type: "string", description: "End: cùng format với start" },
          description: { type: "string" },
          location: { type: "string" },
          all_day: { type: "boolean", description: "true → start/end là YYYY-MM-DD" },
          time_zone: { type: "string", description: "IANA tz, default Asia/Ho_Chi_Minh" },
          attendees: { type: "array", items: { type: "string" }, description: "Email người tham dự" },
          recurrence: { type: "array", items: { type: "string" }, description: "RRULE cho event lặp, vd [\"RRULE:FREQ=DAILY;COUNT=3\"] = 3 ngày liên tiếp" },
        },
        required: ["summary", "start", "end"],
      },
    },
    {
      name: "calendar_update_event",
      description: "Update các field của 1 event theo id. Truyền team/calendar_id để tìm đúng lịch chứa event. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          team: { type: "string", enum: ["social", "ua", "iam", "campaign", "product"], description: "Nhóm chứa event" },
          calendar_id: { type: "string", description: "Override calendarId" },
          event_id: { type: "string" },
          summary: { type: "string" },
          start: { type: "string", description: "RFC3339 dateTime, hoặc YYYY-MM-DD nếu all_day" },
          end: { type: "string", description: "RFC3339 dateTime, hoặc YYYY-MM-DD nếu all_day" },
          all_day: { type: "boolean", description: "true → start/end là YYYY-MM-DD (event cả ngày/banner)" },
          description: { type: "string" },
          location: { type: "string" },
          color_id: { type: "string", description: "Event color 1-11" },
          time_zone: { type: "string", description: "default Asia/Ho_Chi_Minh" },
        },
        required: ["event_id"],
      },
    },
    {
      name: "calendar_delete_event",
      description: "Xóa 1 event theo id. Truyền team/calendar_id để tìm đúng lịch. Xác nhận với user trước khi gọi.",
      inputSchema: {
        type: "object",
        properties: {
          team: { type: "string", enum: ["social", "ua", "iam", "campaign", "product"], description: "Nhóm chứa event" },
          calendar_id: { type: "string", description: "Override calendarId" },
          event_id: { type: "string", description: "Event ID" },
        },
        required: ["event_id"],
      },
    },
  ],
}));

server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name, arguments: args } = req.params;
  try {
    // ── Sheets ──────────────────────────────────────────────────────────────
    if (name === "sheets_read") {
      const res = await sheetsApi.spreadsheets.values.get({
        spreadsheetId: args!.spreadsheet_id as string,
        range: args!.range as string,
      });
      return {
        content: [{ type: "text", text: JSON.stringify(res.data.values ?? [], null, 2) }],
      };
    }

    if (name === "sheets_write") {
      const res = await sheetsApi.spreadsheets.values.update({
        spreadsheetId: args!.spreadsheet_id as string,
        range: args!.range as string,
        valueInputOption: (args!.value_input_option as string) ?? "USER_ENTERED",
        requestBody: { values: args!.values as string[][] },
      });
      return {
        content: [
          {
            type: "text",
            text: `Updated ${res.data.updatedCells} cells in ${res.data.updatedRange}`,
          },
        ],
      };
    }

    if (name === "sheets_append") {
      const res = await sheetsApi.spreadsheets.values.append({
        spreadsheetId: args!.spreadsheet_id as string,
        range: args!.range as string,
        valueInputOption: "USER_ENTERED",
        insertDataOption: "INSERT_ROWS",
        requestBody: { values: args!.values as string[][] },
      });
      return {
        content: [
          {
            type: "text",
            text: `Appended to ${res.data.updates?.updatedRange ?? "sheet"}, ${res.data.updates?.updatedRows ?? 0} new row(s)`,
          },
        ],
      };
    }

    if (name === "sheets_list") {
      const res = await sheetsApi.spreadsheets.get({
        spreadsheetId: args!.spreadsheet_id as string,
        fields: "properties.title,sheets.properties",
      });
      const sheetList = (res.data.sheets ?? []).map((s: any) => ({
        name: s.properties.title,
        sheetId: s.properties.sheetId,
        rows: s.properties.gridProperties?.rowCount,
        cols: s.properties.gridProperties?.columnCount,
        index: s.properties.index,
      }));
      return {
        content: [
          {
            type: "text",
            text: JSON.stringify({ title: res.data.properties?.title, sheets: sheetList }, null, 2),
          },
        ],
      };
    }

    // ── Docs ─────────────────────────────────────────────────────────────────
    if (name === "docs_read") {
      const res = await docsApi.documents.get({ documentId: args!.document_id as string });
      const text = extractDocText(res.data);
      return {
        content: [{ type: "text", text: `# ${res.data.title}\n\n${text}` }],
      };
    }

    if (name === "docs_append") {
      const docRes = await docsApi.documents.get({
        documentId: args!.document_id as string,
        fields: "body.content.endIndex",
      });
      const endIndex = (docRes.data.body?.content ?? []).reduce(
        (max: number, el: any) => Math.max(max, el.endIndex ?? 0),
        1
      );
      const style = (args!.style as string) ?? "NORMAL_TEXT";
      const textToInsert = (args!.text as string) + "\n";

      await docsApi.documents.batchUpdate({
        documentId: args!.document_id as string,
        requestBody: {
          requests: [
            { insertText: { location: { index: endIndex - 1 }, text: textToInsert } },
            ...(style !== "NORMAL_TEXT"
              ? [
                  {
                    updateParagraphStyle: {
                      range: {
                        startIndex: endIndex - 1,
                        endIndex: endIndex - 1 + textToInsert.length,
                      },
                      paragraphStyle: { namedStyleType: style },
                      fields: "namedStyleType",
                    },
                  },
                ]
              : []),
          ],
        },
      });
      return {
        content: [{ type: "text", text: `Appended ${textToInsert.length} chars to document` }],
      };
    }

    // ── Drive ────────────────────────────────────────────────────────────────
    if (name === "drive_list") {
      const qParts: string[] = ["trashed = false"];
      if (args?.folder_id) qParts.push(`'${args.folder_id}' in parents`);
      if (args?.query) qParts.push(args.query as string);
      if (args?.mime_type) qParts.push(`mimeType = '${args.mime_type}'`);

      const res = await driveApi.files.list({
        q: qParts.join(" and "),
        pageSize: Math.min((args?.page_size as number) ?? 50, 100),
        fields: "files(id, name, mimeType, modifiedTime, size, parents)",
        orderBy: "modifiedTime desc",
      });
      return {
        content: [{ type: "text", text: JSON.stringify(res.data.files ?? [], null, 2) }],
      };
    }

    if (name === "drive_search") {
      const safeName = (args!.name as string).replace(/'/g, "\\'");
      const qParts = [`name contains '${safeName}'`, "trashed = false"];
      if (args?.mime_type) qParts.push(`mimeType = '${args.mime_type}'`);

      const res = await driveApi.files.list({
        q: qParts.join(" and "),
        pageSize: 20,
        fields: "files(id, name, mimeType, modifiedTime, parents)",
        orderBy: "modifiedTime desc",
      });
      return {
        content: [{ type: "text", text: JSON.stringify(res.data.files ?? [], null, 2) }],
      };
    }

    // ── Calendar ─────────────────────────────────────────────────────────────
    if (name === "calendar_list_events") {
      const { calendarId } = resolveCalendar(args);
      const res = await calendarApi.events.list({
        calendarId,
        timeMin: (args?.time_min as string) || undefined,
        timeMax: (args?.time_max as string) || undefined,
        q: (args?.query as string) || undefined,
        maxResults: Math.min((args?.max_results as number) ?? 50, 250),
        singleEvents: true,
        orderBy: "startTime",
      });
      const events = (res.data.items ?? []).map((e: any) => ({
        id: e.id,
        summary: e.summary,
        start: e.start?.dateTime ?? e.start?.date,
        end: e.end?.dateTime ?? e.end?.date,
        location: e.location,
      }));
      return { content: [{ type: "text", text: JSON.stringify(events, null, 2) }] };
    }

    if (name === "calendar_create_event") {
      const { calendarId, colorId } = resolveCalendar(args);
      const allDay = Boolean(args?.all_day);
      const tz = (args?.time_zone as string) ?? DEFAULT_TZ;
      const start = allDay
        ? { date: args!.start as string }
        : { dateTime: args!.start as string, timeZone: tz };
      const end = allDay
        ? { date: args!.end as string }
        : { dateTime: args!.end as string, timeZone: tz };
      const attendees = (args?.attendees as string[] | undefined)?.map((email) => ({ email }));
      const res = await calendarApi.events.insert({
        calendarId,
        requestBody: {
          summary: args!.summary as string,
          description: args?.description as string | undefined,
          location: args?.location as string | undefined,
          start,
          end,
          attendees,
          ...(colorId ? { colorId } : {}),
          ...(args?.recurrence ? { recurrence: args.recurrence as string[] } : {}),
        },
      });
      return {
        content: [
          {
            type: "text",
            text: `Created event "${res.data.summary}" (id: ${res.data.id})\n${res.data.htmlLink ?? ""}`,
          },
        ],
      };
    }

    if (name === "calendar_update_event") {
      const { calendarId } = resolveCalendar(args);
      const tz = (args?.time_zone as string) ?? DEFAULT_TZ;
      const body: any = {};
      if (args?.summary) body.summary = args.summary;
      if (args?.description) body.description = args.description;
      if (args?.location) body.location = args.location;
      if (args?.color_id) body.colorId = args.color_id;
      const allDay = Boolean(args?.all_day);
      if (args?.start) body.start = allDay ? { date: args.start as string } : { dateTime: args.start as string, timeZone: tz };
      if (args?.end) body.end = allDay ? { date: args.end as string } : { dateTime: args.end as string, timeZone: tz };
      const res = await calendarApi.events.patch({
        calendarId,
        eventId: args!.event_id as string,
        requestBody: body,
      });
      return {
        content: [{ type: "text", text: `Updated event "${res.data.summary}" (id: ${res.data.id})` }],
      };
    }

    if (name === "calendar_delete_event") {
      const { calendarId } = resolveCalendar(args);
      await calendarApi.events.delete({
        calendarId,
        eventId: args!.event_id as string,
      });
      return { content: [{ type: "text", text: `Deleted event ${args!.event_id}` }] };
    }

    throw new Error(`Unknown tool: ${name}`);
  } catch (err: any) {
    return {
      content: [{ type: "text", text: `Error: ${err.message}` }],
      isError: true,
    };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
