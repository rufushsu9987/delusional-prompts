#!/usr/bin/env python3
"""Dependency-free validation for the delusional-prompts Agent Skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT
SKILL_FILE = ROOT / "SKILL.md"
OPENAI_YAML_FILE = ROOT / "agents" / "openai.yaml"
EVALS_CASES_FILE = ROOT / "evals" / "cases.yaml"

MAX_SKILL_LINES = 180
MAX_DESCRIPTION_CHARS = 900
MAX_COMPATIBILITY_CHARS = 500
MAX_SHORT_DESCRIPTION_CHARS = 64
REQUIRED_REFERENCES = (
    "references/reframing.md",
    "references/oracle-design.md",
    "references/examples.md",
)

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REFERENCE_RE = re.compile(r"\]\((?:\./)?(references/[^)#\s]+)(?:#[^)]+)?\)")
KEY_LINE_RE = re.compile(r"^([A-Za-z0-9_-]+)\s*:(.*)$")
INDENTED_KEY_RE = re.compile(r"^(\s*)([A-Za-z0-9_-]+)\s*:(.*)$")
BLOCK_SCALAR_RE = re.compile(r"^([|>])([+-]?\d*|\d*[+-]?)(?:\s+#.*)?$")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def strip_inline_comment(text: str) -> str:
    return re.sub(r"\s+#.*$", "", text).strip()


def fold_lines(lines: list[str]) -> str:
    parts: list[str] = []
    blank_count = 0
    prev_indented = False
    has_prev = False

    for line in lines:
        if line == "":
            blank_count += 1
            continue
        is_indented = line[0].isspace()
        if has_prev:
            if blank_count > 0:
                extra = 1 if (prev_indented or is_indented) else 0
                parts.append("\n" * (blank_count + extra))
            elif prev_indented or is_indented:
                parts.append("\n")
            else:
                parts.append(" ")
        parts.append(line)
        blank_count = 0
        prev_indented = is_indented
        has_prev = True

    return "".join(parts)


def parse_block_scalar(
    lines: list[str], start: int, style: str, modifiers: str
) -> tuple[str, int]:
    chomp = "-" if "-" in modifiers else ("+" if "+" in modifiers else "clip")
    indent_digits = "".join(ch for ch in modifiers if ch.isdigit())
    explicit_indent = int(indent_digits) if indent_digits else None

    i = start
    raw_block: list[str] = []
    while i < len(lines):
        line = lines[i]
        if line != "" and not line[0].isspace():
            break
        raw_block.append(line)
        i += 1

    first_content = next((line for line in raw_block if line.strip() != ""), None)
    if first_content is None:
        return ("\n" * len(raw_block) if chomp == "+" else ""), i

    detected_indent = len(first_content) - len(first_content.lstrip(" "))
    base_indent = explicit_indent if explicit_indent is not None else detected_indent
    if base_indent < 1:
        fail("YAML block scalar content must be indented.")

    stripped_lines: list[str] = []
    for line in raw_block:
        if line.strip() == "":
            stripped_lines.append(line[base_indent:] if len(line) > base_indent else "")
        else:
            indent = len(line) - len(line.lstrip(" "))
            if indent < base_indent:
                fail("Invalid indentation inside YAML block scalar.")
            stripped_lines.append(line[base_indent:])

    last_non_empty = max(
        idx for idx, line in enumerate(stripped_lines) if line.strip() != ""
    )
    content = stripped_lines[: last_non_empty + 1]
    trailing_blanks = len(stripped_lines) - (last_non_empty + 1)

    body = "\n".join(content) if style == "|" else fold_lines(content)

    if chomp == "-":
        return body, i
    if chomp == "+":
        return body + ("\n" * (1 + trailing_blanks)), i
    return body + "\n", i


def unescape_double_quoted(raw: str) -> str:
    escapes = {
        '"': '"',
        "\\": "\\",
        "/": "/",
        "n": "\n",
        "r": "\r",
        "t": "\t",
        "b": "\b",
        "f": "\f",
        " ": " ",
    }
    out: list[str] = []
    i = 0
    while i < len(raw):
        ch = raw[i]
        if ch == "\\" and i + 1 < len(raw):
            nxt = raw[i + 1]
            if nxt in escapes:
                out.append(escapes[nxt])
                i += 2
                continue
        out.append(ch)
        i += 1
    return "".join(out)


def find_double_quote_end(segment: str) -> int:
    i = 0
    while i < len(segment):
        if segment[i] == "\\":
            i += 2
            continue
        if segment[i] == '"':
            return i
        i += 1
    return -1


def find_single_quote_end(segment: str) -> int:
    i = 0
    while i < len(segment):
        if segment[i] == "'":
            if i + 1 < len(segment) and segment[i + 1] == "'":
                i += 2
                continue
            return i
        i += 1
    return -1


def parse_quoted_scalar(
    lines: list[str], start: int, first_rest: str, quote: str
) -> tuple[str, int]:
    find_end = find_double_quote_end if quote == '"' else find_single_quote_end
    first_inner = first_rest[1:]
    end_pos = find_end(first_inner)
    if end_pos != -1:
        trailing = first_inner[end_pos + 1 :].strip()
        if trailing and not trailing.startswith("#"):
            fail("Unexpected trailing characters after quoted frontmatter scalar.")
        raw = first_inner[:end_pos]
        val = unescape_double_quoted(raw) if quote == '"' else raw.replace("''", "'")
        return val, start + 1

    chunks: list[str] = [first_inner.rstrip()]
    i = start + 1
    while i < len(lines):
        line = lines[i]
        if line != "" and not line[0].isspace():
            fail("Unterminated quoted YAML frontmatter scalar.")
        trimmed = line.strip()
        end_pos = find_end(trimmed)
        if end_pos != -1:
            trailing = trimmed[end_pos + 1 :].strip()
            if trailing and not trailing.startswith("#"):
                fail("Unexpected trailing characters after quoted frontmatter scalar.")
            chunks.append(trimmed[:end_pos])
            joined = fold_lines(chunks)
            val = (
                unescape_double_quoted(joined)
                if quote == '"'
                else joined.replace("''", "'")
            )
            return val, i + 1
        chunks.append(trimmed)
        i += 1

    fail("Unterminated quoted YAML frontmatter scalar.")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        fail("SKILL.md must start with YAML frontmatter delimiter '---'.")

    try:
        end = next(
            i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---"
        )
    except StopIteration:
        fail("SKILL.md frontmatter is missing its closing '---' delimiter.")

    fm_lines = lines[1:end]
    fields: dict[str, str] = {}
    i = 0
    while i < len(fm_lines):
        line = fm_lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if line[0].isspace():
            i += 1
            continue

        match = KEY_LINE_RE.match(line)
        if not match:
            fail(f"Invalid YAML frontmatter line: {line}")

        key = match.group(1)
        raw_rest = match.group(2).strip()

        block_match = BLOCK_SCALAR_RE.match(raw_rest)
        if block_match:
            val, next_i = parse_block_scalar(
                fm_lines, i + 1, block_match.group(1), block_match.group(2)
            )
            fields[key] = val
            i = next_i
            continue

        if raw_rest.startswith(('"', "'")):
            val, next_i = parse_quoted_scalar(fm_lines, i, raw_rest, raw_rest[0])
            fields[key] = val
            i = next_i
            continue

        plain_val = strip_inline_comment(raw_rest)
        if plain_val == "":
            fields[key] = ""
            i += 1
            while i < len(fm_lines) and (
                fm_lines[i].strip() == "" or fm_lines[i][0].isspace()
            ):
                i += 1
            continue

        plain_chunks = [plain_val]
        i += 1
        while i < len(fm_lines) and (
            fm_lines[i].strip() == "" or fm_lines[i][0].isspace()
        ):
            cont = fm_lines[i].strip()
            if cont.startswith("#"):
                i += 1
                continue
            plain_chunks.append(cont)
            i += 1
        fields[key] = fold_lines(plain_chunks)

    return fields, "\n".join(lines[end + 1 :]).strip()


def find_block_end(lines: list[str], start: int, base_indent: int) -> int:
    """Return the index of the first non-empty line after start with indent <= base_indent."""
    j = start + 1
    while j < len(lines):
        stripped = lines[j].strip()
        if stripped != "":
            indent = len(lines[j]) - len(lines[j].lstrip(" "))
            if indent <= base_indent:
                return j
        j += 1
    return len(lines)


def parse_yaml_scalar_value(
    lines: list[str], idx: int, base_indent: int, raw_rest: str
) -> tuple[str | None, int]:
    """Parse a YAML scalar value at line idx, returning (value_or_none, next_line_idx)."""
    block_match = BLOCK_SCALAR_RE.match(raw_rest)
    if block_match:
        end_idx = find_block_end(lines, idx, base_indent)
        sub_lines = [
            ln[base_indent:] if len(ln) > base_indent else ""
            for ln in lines[idx + 1 : end_idx]
        ]
        val, _ = parse_block_scalar(
            sub_lines, 0, block_match.group(1), block_match.group(2)
        )
        return val, end_idx

    if raw_rest.startswith(('"', "'")):
        end_idx = find_block_end(lines, idx, base_indent)
        val, offset = parse_quoted_scalar(
            lines[idx:end_idx], 0, raw_rest, raw_rest[0]
        )
        return val, idx + offset

    plain_val = strip_inline_comment(raw_rest)
    if plain_val == "":
        return None, idx + 1

    end_idx = find_block_end(lines, idx, base_indent)
    chunks = [plain_val]
    for ln in lines[idx + 1 : end_idx]:
        cont = ln.strip()
        if cont and not cont.startswith("#"):
            chunks.append(cont)
    return fold_lines(chunks), end_idx


def validate_openai_yaml(path: Path) -> str:
    """Validate agents/openai.yaml required fields and length bounds; return short_description."""
    if not path.is_file():
        fail("Missing agents/openai.yaml")

    content = path.read_text(encoding="utf-8")
    if not content.strip():
        fail("agents/openai.yaml must not be empty.")

    lines = content.splitlines()
    required_fields = ("display_name", "short_description", "default_prompt")
    fields: dict[str, str] = {}

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("-"):
            i += 1
            continue

        match = INDENTED_KEY_RE.match(line)
        if not match:
            i += 1
            continue

        base_indent = len(match.group(1))
        key = match.group(2)
        raw_rest = match.group(3).strip()
        val, next_i = parse_yaml_scalar_value(lines, i, base_indent, raw_rest)
        if key in required_fields:
            fields[key] = "" if val is None else val
        i = next_i

    for field in required_fields:
        if field not in fields:
            fail(f"agents/openai.yaml must contain '{field}:'.")
        if not fields[field].strip():
            fail(f"agents/openai.yaml field '{field}:' must have a non-empty value.")

    short_desc = fields["short_description"]
    if len(short_desc) > MAX_SHORT_DESCRIPTION_CHARS:
        fail(
            f"agents/openai.yaml field 'short_description' must be <={MAX_SHORT_DESCRIPTION_CHARS} "
            f"characters (found {len(short_desc)})."
        )
    return short_desc


def main() -> None:
    if not SKILL_FILE.exists():
        fail("Missing root SKILL.md")

    text = SKILL_FILE.read_text(encoding="utf-8")
    line_count = len(text.splitlines())
    if line_count > MAX_SKILL_LINES:
        fail(
            f"SKILL.md must stay at or below {MAX_SKILL_LINES} lines (found {line_count})."
        )

    fields, body = parse_frontmatter(text)

    name = fields.get("name", "")
    description = fields.get("description", "")
    compatibility = fields.get("compatibility", "")

    if not name:
        fail("Frontmatter field 'name' is required.")
    if len(name) > 64 or not NAME_RE.fullmatch(name):
        fail("'name' must be <=64 chars and contain lowercase letters, digits, and hyphens only.")
    if name != "delusional-prompts":
        fail("Root skill name must be 'delusional-prompts'.")

    if not description.strip():
        fail("Frontmatter field 'description' is required.")
    if len(description) > MAX_DESCRIPTION_CHARS:
        fail(
            f"'description' must be <={MAX_DESCRIPTION_CHARS} characters (found {len(description)})."
        )
    if compatibility and len(compatibility) > MAX_COMPATIBILITY_CHARS:
        fail(
            f"'compatibility' must be <={MAX_COMPATIBILITY_CHARS} characters (found {len(compatibility)})."
        )
    if not body:
        fail("SKILL.md body must not be empty.")

    nested_skills = [
        path.relative_to(ROOT)
        for path in ROOT.rglob("SKILL.md")
        if path != SKILL_FILE and ".git" not in path.parts
    ]
    if nested_skills:
        fail(f"Root SKILL.md must be the only skill entry point: {nested_skills}")

    for relative in REFERENCE_RE.findall(text):
        target = SKILL_DIR / relative
        if not target.is_file():
            fail(f"Referenced file does not exist: {relative}")

    for required_ref in REQUIRED_REFERENCES:
        target = SKILL_DIR / required_ref
        if not target.is_file() or not target.read_text(encoding="utf-8").strip():
            fail(f"Missing or empty required reference file: {required_ref}")

    short_desc = validate_openai_yaml(OPENAI_YAML_FILE)

    if not EVALS_CASES_FILE.is_file():
        fail("Missing evals/cases.yaml")
    if not EVALS_CASES_FILE.read_text(encoding="utf-8").strip():
        fail("evals/cases.yaml must not be empty.")

    print("OK: root delusional-prompts skill structure and frontmatter are valid.")
    print(f"    lines: {line_count}")
    print(f"    description characters: {len(description)}")
    print(f"    short_description characters: {len(short_desc)}")


if __name__ == "__main__":
    main()
