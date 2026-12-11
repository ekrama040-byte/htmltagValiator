import subprocess, tempfile, os

TESTS = [
    ("Valid full page", True, """<!DOCTYPE html>
<!-- header comment -->
<HTML>
  <head>
    <title>Test</title>
    <meta charset="utf-8">
    <link rel="stylesheet" href='style.css'/>
  </head>
  <!-- between head and body -->
  <body>
    Hello directly in body
    <p title="3 > 2">Text &lt; 10 <em>ok</em></p>
    <br><hr/><img src="a.png"><input type="text">
  </body>
</html>"""),

    ("Mismatched tag", False, """<!DOCTYPE html>
<html>
  <head><title>A</title></head>
  <body>
    <p><em>hi</p></em>
  </body>
</html>"""),

    ("Unclosed tag", False, """<!DOCTYPE html>
<html>
  <head><title>A</title></head>
  <body>
    <div><p>hi</p>
  </body>
</html>"""),

    ("Unclosed tag at EOF", False, """<!DOCTYPE html>
<html>
  <head><title>Test</title></head>
  <body><p>Hello</p></body>"""),

    ("Void closing tag", False, """<!DOCTYPE html>
<html>
  <head></head>
  <body><img src="a.png"></img></body>
</html>"""),

    ("Malformed attribute", False, """<!DOCTYPE html>
<html>
  <head></head>
  <body><p title=unquoted>hi</p></body>
</html>"""),

    ("Text directly in head", False, """<!DOCTYPE html>
<html>
  <head>bad text</head>
  <body></body>
</html>"""),

    ("Raw < in text", False, """<!DOCTYPE html>
<html>
  <head></head>
  <body><p>5 < 10</p></body>
</html>"""),

    ("Body before head", False, """<!DOCTYPE html>
<html>
  <body></body>
  <head></head>
</html>"""),
]

for name, expect_ok, html in TESTS:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
        path = f.name
    res = subprocess.run(["python", "html_validator.py", path], capture_output=True, text=True)
    os.remove(path)
    passed = (res.returncode == 0) == expect_ok
    out = (res.stdout or res.stderr).strip()
    print(f"[{'PASS' if passed else 'FAIL'}] {name} -> {out}")
res = subprocess.run(["python", "html_validator.py", "missing.html"], capture_output=True, text=True)
out = (res.stdout or res.stderr).strip()
print(f"[{'PASS' if res.returncode != 0 else 'FAIL'}] Missing file -> {out}")