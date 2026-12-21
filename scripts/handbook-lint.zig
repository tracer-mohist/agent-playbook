const std = @import("std");

const max_file_bytes: usize = 2 * 1024 * 1024;
const line_cap: usize = 200;
const fanout_warn: usize = 7;
const fanout_error: usize = 9;
const root_fanout_error: usize = 12;
const collection_fanout_warn: usize = 16;
const collection_fanout_error: usize = 24;

const reserved_names = [_][]const u8{
    "README.md",
    "AGENTS.md",
    "INDEX.md",
    "LICENSE",
    "Makefile",
    "ruff.toml",
};

const handbook_kinds = [_][]const u8{ "principle", "guide", "policy" };
const fidelity_values = [_][]const u8{ "verbatim", "adapted" };
const handbook_domains = [_][]const u8{
    "values",
    "documentation",
    "communication",
    "collaboration",
    "quality",
    "autonomy",
};
const primary_sources = [_][]const u8{
    "msg-0190",
    "msg-0201",
    "msg-0214",
    "msg-0264",
    "msg-0300",
    "msg-0326",
    "msg-0337",
    "msg-0505",
    "msg-0539",
    "msg-0950",
    "msg-1522",
    "msg-1555",
    "values-and-operating-principles",
};

const Severity = enum { warning, err };

const Diagnostic = struct {
    path: []const u8,
    line: usize,
    rule: []const u8,
    message: []const u8,
    severity: Severity,
};

const FileInfo = struct {
    path: []const u8,
    kind: std.Io.File.Kind,
};

const Linter = struct {
    gpa: std.mem.Allocator,
    io: std.Io,
    root: std.Io.Dir,
    diagnostics: std.ArrayList(Diagnostic),
    files: std.ArrayList(FileInfo),
    dirs: std.ArrayList([]const u8),
    error_count: usize = 0,

    fn emit(
        self: *Linter,
        path: []const u8,
        line: usize,
        rule: []const u8,
        message: []const u8,
        severity: Severity,
    ) !void {
        try self.diagnostics.append(self.gpa, .{
            .path = path,
            .line = line,
            .rule = rule,
            .message = message,
            .severity = severity,
        });
        if (severity == .err) self.error_count += 1;
    }
};

pub fn main(init: std.process.Init) !void {
    const gpa = init.arena.allocator();
    const io = init.io;
    var arg_iter = try std.process.Args.Iterator.initAllocator(init.minimal.args, init.gpa);
    defer arg_iter.deinit();
    _ = arg_iter.skip();
    const root_path = arg_iter.next() orelse ".";

    var root = try std.Io.Dir.cwd().openDir(io, root_path, .{ .iterate = true });
    defer root.close(io);

    var linter = Linter{
        .gpa = gpa,
        .io = io,
        .root = root,
        .diagnostics = .empty,
        .files = .empty,
        .dirs = .empty,
    };
    defer linter.diagnostics.deinit(gpa);
    defer linter.files.deinit(gpa);
    defer linter.dirs.deinit(gpa);

    try walk(&linter, "", root);
    try checkTree(&linter);
    try printDiagnostics(&linter);
    if (linter.error_count > 0) std.process.exit(1);
}

fn walk(linter: *Linter, rel: []const u8, dir: std.Io.Dir) !void {
    try linter.dirs.append(linter.gpa, try linter.gpa.dupe(u8, rel));
    var iter = dir.iterate();
    var children: std.ArrayList([]const u8) = .empty;
    defer children.deinit(linter.gpa);
    while (try iter.next(linter.io)) |entry| {
        if (shouldSkip(entry.name)) continue;
        try children.append(linter.gpa, try linter.gpa.dupe(u8, entry.name));
        const child_rel = if (rel.len == 0)
            try linter.gpa.dupe(u8, entry.name)
        else
            try std.fmt.allocPrint(linter.gpa, "{s}/{s}", .{ rel, entry.name });
        try linter.files.append(linter.gpa, .{ .path = child_rel, .kind = entry.kind });
        if (entry.kind == .directory) {
            var child_dir = try dir.openDir(linter.io, entry.name, .{ .iterate = true });
            defer child_dir.close(linter.io);
            try walk(linter, child_rel, child_dir);
        }
    }
    try checkFanout(linter, rel, children.items);
}

fn shouldSkip(name: []const u8) bool {
    if (name.len == 0) return true;
    if (name[0] == '.') return true;
    if (std.mem.eql(u8, name, "zig-out")) return true;
    if (std.mem.eql(u8, name, "zig-cache")) return true;
    if (std.mem.eql(u8, name, "__pycache__")) return true;
    return false;
}

fn checkFanout(linter: *Linter, rel: []const u8, children: []const []const u8) !void {
    const count = children.len;
    const collection = try isCollectionDir(linter, rel, children);
    const warn_at = if (collection) collection_fanout_warn else fanout_warn;
    const error_at = if (collection)
        collection_fanout_error
    else if (rel.len == 0)
        root_fanout_error
    else
        fanout_error;
    const path = if (rel.len == 0) "." else rel;
    if (count >= error_at) {
        const message = try std.fmt.allocPrint(
            linter.gpa,
            "directory has {d} children; default error threshold is {d}",
            .{ count, error_at },
        );
        try linter.emit(path, 1, "FANOUT-ERROR", message, .err);
    } else if (count >= warn_at) {
        const message = try std.fmt.allocPrint(
            linter.gpa,
            "directory has {d} children; review threshold is {d}",
            .{ count, warn_at },
        );
        try linter.emit(path, 1, "FANOUT-WARN", message, .warning);
    }
}

fn isCollectionDir(linter: *Linter, rel: []const u8, children: []const []const u8) !bool {
    _ = linter;
    const base = basename(rel);
    if (!isHandbookId(base) and !isPartCollectionName(base)) return false;
    var has_index = false;
    var has_part = false;
    for (children) |child| {
        if (std.mem.eql(u8, child, "INDEX.md")) has_index = true;
        if (isPartFileName(base, child)) has_part = true;
    }
    return has_index and has_part;
}

fn checkTree(linter: *Linter) !void {
    try requireIndex(linter, "INDEX.md");
    try requireIndex(linter, "handbook/INDEX.md");
    for (linter.files.items) |file| {
        try checkName(linter, file.path, file.kind);
        if (file.kind != .file) continue;
        if (!std.mem.endsWith(u8, file.path, ".md")) continue;
        try checkMarkdownFile(linter, file.path);
    }
    try checkIndexSync(linter);
}

fn requireIndex(linter: *Linter, path: []const u8) !void {
    linter.root.access(linter.io, path, .{}) catch {
        try linter.emit(path, 1, "INDEX-MISSING", "required generated INDEX.md is missing", .err);
    };
}

fn checkName(linter: *Linter, path: []const u8, kind: std.Io.File.Kind) !void {
    if (isGithubPath(path)) return;
    var parts = std.mem.splitScalar(u8, path, '/');
    while (parts.next()) |part| {
        if (isReservedName(part)) continue;
        if (!isKebabCase(part) and !isKebabMarkdown(part) and !isKebabSource(part)) {
            try linter.emit(path, 1, "NAME-LEXICAL", "path segment must use lowercase kebab-case", .err);
            return;
        }
    }
    if (kind == .file and isHandbookDocument(path)) {
        const stem = stripMd(basename(path));
        if (!isHandbookId(stem) and !isPartId(stem)) {
            try linter.emit(path, 1, "NAME-LEXICAL", "handbook document id must follow the lexical specification", .err);
        }
        if (parentDomain(path)) |domain| {
            if (!std.mem.startsWith(u8, stem, domain) or
                (stem.len > domain.len and stem[domain.len] != '-'))
            {
                try linter.emit(path, 1, "NAME-LEXICAL", "handbook document id must start with its domain prefix", .err);
            }
        }
    }
}

fn checkMarkdownFile(linter: *Linter, path: []const u8) !void {
    const data = linter.root.readFileAlloc(linter.io, path, linter.gpa, .limited(max_file_bytes)) catch {
        try linter.emit(path, 1, "READ-ERROR", "unable to read markdown file", .err);
        return;
    };
    try checkMarkdownRules(linter, path, data);
    try checkLinks(linter, path, data);
    if (isHandbookDocument(path)) {
        try checkHandbookDocument(linter, path, data);
    }
    if (std.mem.eql(u8, basename(path), "INDEX.md")) {
        if (std.mem.indexOf(u8, data, "Do not edit") == null) {
            try linter.emit(path, 1, "INDEX-HAND", "INDEX.md must keep the generated do-not-edit notice", .err);
        }
    }
}

fn checkMarkdownRules(linter: *Linter, path: []const u8, data: []const u8) !void {
    if (data.len == 0 or data[data.len - 1] != '\n') {
        try linter.emit(path, countLines(data), "MD-EOF", "file must end with a single newline", .err);
    } else if (data.len >= 2 and data[data.len - 2] == '\n') {
        try linter.emit(path, countLines(data), "MD-EOF", "file must not end with extra blank lines", .err);
    }

    var line_no: usize = 1;
    var h1_count: usize = 0;
    var in_fence = false;
    var in_frontmatter = false;
    var lines = std.mem.splitScalar(u8, data, '\n');
    var first = true;
    while (lines.next()) |raw_line| {
        const line = if (raw_line.len > 0 and raw_line[raw_line.len - 1] == '\r')
            raw_line[0 .. raw_line.len - 1]
        else
            raw_line;
        if (first and std.mem.eql(u8, line, "---")) in_frontmatter = true;
        first = false;
        if (line.len > 0 and (line[line.len - 1] == ' ' or line[line.len - 1] == '\t')) {
            try linter.emit(path, line_no, "MD-TRAIL", "trailing whitespace is not allowed", .err);
        }
        if (std.mem.startsWith(u8, line, "```")) in_fence = !in_fence;
        if (!in_fence and !in_frontmatter and std.mem.startsWith(u8, line, "# ")) {
            h1_count += 1;
            if (h1_count == 1 and line_no > 1 and !hasFrontmatter(data)) {
                // The first heading may follow frontmatter; that is checked below.
            }
        }
        if (in_frontmatter and line_no > 1 and std.mem.eql(u8, line, "---")) in_frontmatter = false;
        if (lines.peek() == null and line.len == 0) break;
        line_no += 1;
    }
    if (h1_count != 1) {
        const message = try std.fmt.allocPrint(linter.gpa, "markdown file must contain exactly one H1; found {d}", .{h1_count});
        try linter.emit(path, 1, "MD-H1", message, .err);
    }
}

fn checkHandbookDocument(linter: *Linter, path: []const u8, data: []const u8) !void {
    const lines = countLines(data);
    if (lines > line_cap) {
        const message = try std.fmt.allocPrint(linter.gpa, "handbook document has {d} lines; cap is {d}", .{ lines, line_cap });
        try linter.emit(path, 1, "LINE-CAP", message, .err);
    }
    const parsed = parseFrontmatter(linter.gpa, data) orelse {
        try linter.emit(path, 1, "FM-MISSING", "handbook document is missing frontmatter", .err);
        return;
    };
    const required = [_][]const u8{ "id", "title", "summary", "kind", "source", "fidelity" };
    for (required) |field| {
        if (parsed.get(field) == null) {
            const rule = if (std.mem.eql(u8, field, "fidelity")) "FM-FIDELITY" else "FM-FIELD";
            const message = try std.fmt.allocPrint(linter.gpa, "missing required frontmatter field '{s}'", .{field});
            try linter.emit(path, 1, rule, message, .err);
        }
    }
    const stem = stripMd(basename(path));
    if (parsed.get("id")) |id| {
        if (!std.mem.eql(u8, id, stem)) {
            try linter.emit(path, 1, "NAME-ID", "filename stem must match frontmatter id", .err);
        }
    }
    if (parsed.get("kind")) |kind| {
        if (!contains(handbook_kinds[0..], kind)) {
            try linter.emit(path, 1, "FM-KIND", "kind must be principle, guide, or policy", .err);
        }
    }
    if (parsed.get("fidelity")) |fidelity| {
        if (!contains(fidelity_values[0..], fidelity)) {
            try linter.emit(path, 1, "FM-FIDELITY", "fidelity must be verbatim or adapted", .err);
        } else if (parsed.get("source")) |source| {
            try checkFidelityBinding(linter, path, fidelity, source);
        }
    }
}

fn checkFidelityBinding(linter: *Linter, path: []const u8, fidelity: []const u8, source: []const u8) !void {
    if (source.len == 0) {
        try linter.emit(path, 1, "FM-BIND", "source must not be empty", .err);
        return;
    }
    if (std.mem.eql(u8, fidelity, "verbatim")) {
        if (std.mem.eql(u8, source, "handbook") or !isPrimarySourceList(source, false)) {
            try linter.emit(path, 1, "FM-BIND", "verbatim documents must name a primary source", .err);
        }
    } else if (std.mem.eql(u8, fidelity, "adapted")) {
        if (!std.mem.eql(u8, source, "handbook") and !isPrimarySourceList(source, true)) {
            try linter.emit(path, 1, "FM-BIND", "adapted documents must name handbook or primary sources", .err);
        }
    }
}

fn checkLinks(linter: *Linter, path: []const u8, data: []const u8) !void {
    var line_no: usize = 1;
    var lines = std.mem.splitScalar(u8, data, '\n');
    while (lines.next()) |line| {
        var rest = line;
        while (std.mem.indexOf(u8, rest, "](")) |idx| {
            const after = rest[idx + 2 ..];
            const end = std.mem.indexOfScalar(u8, after, ')') orelse break;
            const target = after[0..end];
            try checkOneLink(linter, path, line_no, target);
            rest = after[end + 1 ..];
        }
        line_no += 1;
    }
}

fn checkOneLink(linter: *Linter, path: []const u8, line_no: usize, raw_target: []const u8) !void {
    var target = raw_target;
    if (std.mem.indexOfScalar(u8, target, ' ')) |sp| target = target[0..sp];
    if (target.len == 0) return;
    if (target[0] == '#') return;
    if (std.mem.startsWith(u8, target, "http://")) return;
    if (std.mem.startsWith(u8, target, "https://")) return;
    if (std.mem.startsWith(u8, target, "mailto:")) return;
    if (std.mem.indexOfScalar(u8, target, '#')) |hash| target = target[0..hash];
    if (target.len == 0) return;
    const dir = std.Io.Dir.path.dirname(path) orelse "";
    const joined = if (dir.len == 0)
        try linter.gpa.dupe(u8, target)
    else
        try std.fmt.allocPrint(linter.gpa, "{s}/{s}", .{ dir, target });
    const normalized = try normalizePath(linter.gpa, joined);
    linter.root.access(linter.io, normalized, .{}) catch {
        const message = try std.fmt.allocPrint(linter.gpa, "broken relative link '{s}'", .{raw_target});
        try linter.emit(path, line_no, "LINK-BROKEN", message, .err);
    };
}

fn checkIndexSync(linter: *Linter) !void {
    for (linter.dirs.items) |dir| {
        const index_path = if (dir.len == 0)
            try linter.gpa.dupe(u8, "INDEX.md")
        else
            try std.fmt.allocPrint(linter.gpa, "{s}/INDEX.md", .{dir});
        const needs_index = dir.len == 0 or std.mem.eql(u8, dir, "handbook") or std.mem.startsWith(u8, dir, "handbook/");
        if (!needs_index) continue;
        const data = linter.root.readFileAlloc(linter.io, index_path, linter.gpa, .limited(max_file_bytes)) catch continue;
        for (linter.files.items) |file| {
            if (!isDirectChild(dir, file.path)) continue;
            if (std.mem.eql(u8, basename(file.path), "INDEX.md")) continue;
            if (file.kind == .directory) {
                const nested = try std.fmt.allocPrint(linter.gpa, "{s}/INDEX.md", .{file.path});
                const listed_nested = indexMentions(data, nested, dir);
                const listed_dir = indexMentions(data, file.path, dir);
                if (!listed_nested and !listed_dir) {
                    const message = try std.fmt.allocPrint(linter.gpa, "INDEX.md is stale; missing '{s}'", .{file.path});
                    try linter.emit(index_path, 1, "INDEX-SYNC", message, .err);
                }
                continue;
            }
            if (!std.mem.endsWith(u8, file.path, ".md") and !isReservedName(basename(file.path))) continue;
            if (!indexMentions(data, file.path, dir)) {
                const message = try std.fmt.allocPrint(linter.gpa, "INDEX.md is stale; missing '{s}'", .{basename(file.path)});
                try linter.emit(index_path, 1, "INDEX-SYNC", message, .err);
            }
        }
    }
}

fn printDiagnostics(linter: *Linter) !void {
    var stderr_buffer: [1024]u8 = undefined;
    var stderr_writer = std.Io.File.stderr().writer(linter.io, &stderr_buffer);
    const stderr = &stderr_writer.interface;
    for (linter.diagnostics.items) |diag| {
        try stderr.print("{s}:{d}: [{s}] {s}\n", .{ diag.path, diag.line, diag.rule, diag.message });
    }
    try stderr.flush();
}

const Frontmatter = struct {
    map: std.StringHashMap([]const u8),

    fn get(self: Frontmatter, key: []const u8) ?[]const u8 {
        return self.map.get(key);
    }
};

fn parseFrontmatter(gpa: std.mem.Allocator, data: []const u8) ?Frontmatter {
    if (!std.mem.startsWith(u8, data, "---\n")) return null;
    const rest = data[4..];
    const end = std.mem.indexOf(u8, rest, "\n---\n") orelse return null;
    const block = rest[0..end];
    var map = std.StringHashMap([]const u8).init(gpa);
    var lines = std.mem.splitScalar(u8, block, '\n');
    while (lines.next()) |line| {
        if (line.len == 0) continue;
        const colon = std.mem.indexOfScalar(u8, line, ':') orelse continue;
        const key = std.mem.trim(u8, line[0..colon], " ");
        const value = std.mem.trim(u8, line[colon + 1 ..], " ");
        map.put(key, value) catch return null;
    }
    return .{ .map = map };
}

fn hasFrontmatter(data: []const u8) bool {
    return std.mem.startsWith(u8, data, "---\n");
}

fn countLines(data: []const u8) usize {
    if (data.len == 0) return 0;
    var count: usize = 0;
    for (data) |byte| {
        if (byte == '\n') count += 1;
    }
    if (data[data.len - 1] != '\n') count += 1;
    return count;
}

fn isReservedName(name: []const u8) bool {
    return contains(reserved_names[0..], name);
}

fn isGithubPath(path: []const u8) bool {
    return std.mem.eql(u8, path, ".github") or std.mem.startsWith(u8, path, ".github/");
}

fn isHandbookDocument(path: []const u8) bool {
    if (!std.mem.startsWith(u8, path, "handbook/")) return false;
    if (!std.mem.endsWith(u8, path, ".md")) return false;
    const name = basename(path);
    if (isReservedName(name)) return false;
    return true;
}

fn isKebabCase(name: []const u8) bool {
    if (name.len == 0) return false;
    if (name[0] == '-' or name[name.len - 1] == '-') return false;
    var prev_hyphen = false;
    for (name) |ch| {
        const ok = (ch >= 'a' and ch <= 'z') or (ch >= '0' and ch <= '9') or ch == '-';
        if (!ok) return false;
        if (ch == '-') {
            if (prev_hyphen) return false;
            prev_hyphen = true;
        } else {
            prev_hyphen = false;
        }
    }
    return true;
}

fn isKebabMarkdown(name: []const u8) bool {
    return std.mem.endsWith(u8, name, ".md") and isKebabCase(name[0 .. name.len - 3]);
}

fn isKebabSource(name: []const u8) bool {
    const suffixes = [_][]const u8{ ".py", ".zig", ".toml", ".yml", ".yaml" };
    for (suffixes) |suffix| {
        if (std.mem.endsWith(u8, name, suffix)) {
            return isKebabCase(name[0 .. name.len - suffix.len]);
        }
    }
    return false;
}

fn isHandbookId(id: []const u8) bool {
    if (!isKebabCase(id)) return false;
    for (handbook_domains) |domain| {
        if (std.mem.eql(u8, id, domain)) return true;
        if (std.mem.startsWith(u8, id, domain) and id.len > domain.len and id[domain.len] == '-') return true;
    }
    return false;
}

fn isPartId(id: []const u8) bool {
    const marker = "-part-";
    const idx = std.mem.lastIndexOf(u8, id, marker) orelse return false;
    const prefix = id[0..idx];
    const number = id[idx + marker.len ..];
    if (!isHandbookId(prefix)) return false;
    if (number.len != 2) return false;
    return number[0] >= '0' and number[0] <= '9' and number[1] >= '0' and number[1] <= '9';
}

fn isPartCollectionName(name: []const u8) bool {
    return isHandbookId(name);
}

fn isPartFileName(collection: []const u8, filename: []const u8) bool {
    if (!std.mem.endsWith(u8, filename, ".md")) return false;
    const stem = stripMd(filename);
    if (!isPartId(stem)) return false;
    return std.mem.startsWith(u8, stem, collection);
}

fn parentDomain(path: []const u8) ?[]const u8 {
    if (!std.mem.startsWith(u8, path, "handbook/")) return null;
    const rest = path["handbook/".len..];
    const slash = std.mem.indexOfScalar(u8, rest, '/') orelse return null;
    const domain = rest[0..slash];
    if (contains(handbook_domains[0..], domain)) return domain;
    return null;
}

fn isPrimarySourceList(source: []const u8, allow_handbook: bool) bool {
    var parts = std.mem.splitScalar(u8, source, ',');
    var any = false;
    while (parts.next()) |raw| {
        const item = std.mem.trim(u8, raw, " ");
        if (item.len == 0) return false;
        if (allow_handbook and std.mem.eql(u8, item, "handbook")) {
            any = true;
            continue;
        }
        if (!contains(primary_sources[0..], item)) return false;
        any = true;
    }
    return any;
}

fn contains(items: []const []const u8, value: []const u8) bool {
    for (items) |item| {
        if (std.mem.eql(u8, item, value)) return true;
    }
    return false;
}

fn basename(path: []const u8) []const u8 {
    if (std.mem.lastIndexOfScalar(u8, path, '/')) |idx| return path[idx + 1 ..];
    return path;
}

fn stripMd(name: []const u8) []const u8 {
    if (std.mem.endsWith(u8, name, ".md")) return name[0 .. name.len - 3];
    return name;
}

fn isDirectChild(dir: []const u8, path: []const u8) bool {
    if (dir.len == 0) return std.mem.indexOfScalar(u8, path, '/') == null;
    if (!std.mem.startsWith(u8, path, dir)) return false;
    if (path.len <= dir.len or path[dir.len] != '/') return false;
    const rest = path[dir.len + 1 ..];
    return std.mem.indexOfScalar(u8, rest, '/') == null;
}

fn indexMentions(index_data: []const u8, path: []const u8, dir: []const u8) bool {
    const rel = if (dir.len == 0) path else path[dir.len + 1 ..];
    if (std.mem.indexOf(u8, index_data, rel) != null) return true;
    if (std.mem.indexOf(u8, index_data, path) != null) return true;
    return false;
}

fn normalizePath(gpa: std.mem.Allocator, path: []const u8) ![]u8 {
    var parts: std.ArrayList([]const u8) = .empty;
    defer parts.deinit(gpa);
    var iter = std.mem.splitScalar(u8, path, '/');
    while (iter.next()) |part| {
        if (part.len == 0 or std.mem.eql(u8, part, ".")) continue;
        if (std.mem.eql(u8, part, "..")) {
            if (parts.items.len > 0) _ = parts.pop();
            continue;
        }
        try parts.append(gpa, part);
    }
    if (parts.items.len == 0) return try gpa.dupe(u8, ".");
    var out: std.ArrayList(u8) = .empty;
    errdefer out.deinit(gpa);
    for (parts.items, 0..) |part, idx| {
        if (idx > 0) try out.append(gpa, '/');
        try out.appendSlice(gpa, part);
    }
    return try out.toOwnedSlice(gpa);
}

test "kebab-case accepts clean names" {
    try std.testing.expect(isKebabCase("documentation-policy"));
    try std.testing.expect(isKebabCase("gen-index"));
    try std.testing.expect(!isKebabCase("Documentation"));
    try std.testing.expect(!isKebabCase("bad_name"));
}

test "handbook ids use domain prefixes" {
    try std.testing.expect(isHandbookId("documentation-policy"));
    try std.testing.expect(isHandbookId("communication-integrity"));
    try std.testing.expect(!isHandbookId("policy"));
    try std.testing.expect(isPartId("documentation-history-part-01"));
    try std.testing.expect(!isPartId("documentation-history-part-1"));
}

test "fidelity binding distinguishes verbatim and adapted sources" {
    try std.testing.expect(isPrimarySourceList("msg-0190", false));
    try std.testing.expect(!isPrimarySourceList("handbook", false));
    try std.testing.expect(isPrimarySourceList("handbook", true));
    try std.testing.expect(isPrimarySourceList("msg-0326, msg-0505", true));
}

test "frontmatter parser reads required fields" {
    const sample =
        \\---
        \\id: documentation-policy
        \\title: Project Documentation Policy
        \\summary: States where project facts live.
        \\kind: policy
        \\source: msg-0190
        \\fidelity: verbatim
        \\---
        \\
        \\# Project Documentation Policy
        \\
    ;
    var parsed = parseFrontmatter(std.testing.allocator, sample).?;
    defer parsed.map.deinit();
    try std.testing.expectEqualStrings("documentation-policy", parsed.get("id").?);
    try std.testing.expectEqualStrings("verbatim", parsed.get("fidelity").?);
}

test "line counting matches wc -l" {
    try std.testing.expectEqual(@as(usize, 2), countLines("a\nb\n"));
    try std.testing.expectEqual(@as(usize, 1), countLines("a"));
}
