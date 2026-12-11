import sys

VOID = {"br", "hr", "img", "meta", "link", "input"}


class Stack:
    def __init__(self):
        self.items = []

    def push(self, tag, line):
        self.items.append((tag, line))

    def pop(self):
        return self.items.pop() if self.items else None

    def peek(self):
        return self.items[-1] if self.items else None

    def is_empty(self):
        return len(self.items) == 0

def valid_attrs(s):
    s = s.lstrip()
    while s:
        eq = s.find("=")
        if eq == -1:
            return False

        name = s[:eq].rstrip()
        if not name or not name[0].isalpha():
            return False
        for ch in name:
            if not (ch.isalnum() or ch in "-_:"):
                return False

        s = s[eq + 1:].lstrip()
        if not s or s[0] not in "'\"":
            return False

        quote = s[0]
        end = s.find(quote, 1)
        if end == -1:
            return False

        s = s[end + 1:]
        if s and not s[0].isspace():
            return False
        s = s.lstrip()

    return True

def tokenize(text):
    tokens = []
    i, n, line = 0, len(text), 1

    while i < n:
        if text[i] != "<":
            end = text.find("<", i)
            if end == -1:
                end = n
            chunk = text[i:end]
            tokens.append(("TEXT", chunk, line))
            line += chunk.count("\n")
            i = end
            continue

        start = line
        if text.startswith("<!--", i):
            end = text.find("-->", i + 4)
            if end == -1:
                return None, f"Line {start}: Unclosed comment"
            line += text[i:end + 3].count("\n")
            i = end + 3

        elif text.startswith("<!", i):
            end = text.find(">", i + 2)
            if end == -1:
                return None, f"Line {start}: Unclosed doctype"
            if text[i + 2:end].strip().lower().split() != ["doctype", "html"]:
                return None, f"Line {start}: Invalid doctype"
            line += text[i:end + 1].count("\n")
            tokens.append(("DOCTYPE", "html", start))
            i = end + 1

        elif text.startswith("</", i):
            end = text.find(">", i + 2)
            if end == -1:
                return None, f"Line {start}: Unclosed closing tag"
            raw = text[i + 2:end]
            name = raw.strip().lower()
            if "<" in raw or not name.isalnum():
                return None, f"Line {start}: Invalid closing tag"
            line += raw.count("\n")
            tokens.append(("CLOSE", name, start))
            i = end + 1

        else:
            j, quote = i + 1, None
            while j < n:
                ch = text[j]
                if ch == "\n":
                    line += 1
                if quote:
                    if ch == quote:
                        quote = None
                elif ch in "'\"":
                    quote = ch
                elif ch == ">":
                    break
                elif ch == "<":
                    return None, f"Line {start}: Unexpected '<' inside tag"
                j += 1

            if quote or j == n:
                return None, f"Line {start}: Unclosed tag or quote"

            raw = text[i + 1:j].strip()
            self_close = raw.endswith("/")
            if self_close:
                raw = raw[:-1].strip()

            name = raw.split()[0].lower() if raw else ""
            if not name or not name[0].isalpha() or not name.isalnum():
                return None, f"Line {start}: Invalid tag name"
            name = raw.split()[0].lower() if raw else ""
            if not name or not name[0].isalpha() or not name.isalnum():
                return None, f"Line {start}: Invalid tag name"

            if not valid_attrs(raw[len(name):]):
                return None, f"Line {start}: Malformed attribute in <{name}>"

            if name in VOID:
                tokens.append(("VOID", name, start))
            elif self_close:
                return None, f"Line {start}: Non-void tag <{name}> cannot be self-closing"
            else:
                tokens.append(("OPEN", name, start))
            i = j + 1
        
    return tokens, None


def validate(tokens):
    stack = Stack()
    stage = 0

    for Type, val, line in tokens:
        if Type == "TEXT":
            if not val.strip():
                continue
            if stage == 3 and stack.peek()[0] == "head":
                return f"Line {line}: Text not allowed directly inside <head>"
            if stage not in (3, 5):
                return f"Line {line}: Unexpected text"

        elif Type == "DOCTYPE":
            if stage != 0:
                return f"Line {line}: Unexpected <!DOCTYPE html>"
            stage = 1

        elif Type == "OPEN":
            if stage == 1 and val == "html":
                stack.push(val, line); stage = 2
            elif stage == 2 and val == "head":
                stack.push(val, line); stage = 3
            elif stage == 4 and val == "body":
                stack.push(val, line); stage = 5
            elif stage in (3, 5) and val not in ("html", "head", "body"):
                stack.push(val, line)
            else:
                return f"Line {line}: Unexpected tag <{val}>"

        elif Type == "VOID":
            if stage not in (3, 5):
                return f"Line {line}: Void tag <{val}> not allowed here"

        elif Type == "CLOSE":
            if val in VOID:
                return f"Line {line}: Void tag <{val}> cannot have a closing tag"
            if stack.is_empty():
                return f"Line {line}: Unexpected closing tag </{val}>"
            top, _ = stack.peek()
            if top != val:
                return f"Line {line}: Expected </{top}>, found </{val}>"
            stack.pop()
            if (val, stage) == ("head", 3): stage = 4
            elif (val, stage) == ("body", 5): stage = 6
            elif (val, stage) == ("html", 6): stage = 7
        

    if not stack.is_empty():
        tag, open_line = stack.pop()
        return f"Line {open_line}: Unclosed tag <{tag}>"
    if stage != 7:
        return "Incomplete HTML document structure"
    return None


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python html_validator.py <sample.html>")
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        sys.exit(f"Could not read file: {e}")

    tokens, err = tokenize(text)
    if not err:
        err = validate(tokens)
    if err:
        sys.exit(err)
    print("Valid HTML under the assignment rules")


if __name__ == "__main__":
    main()














