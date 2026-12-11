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
</html>"""),("Unclosed tag", False, """<!DOCTYPE html>
<html>
  <head><title>A</title></head>
  <body>
    <div><p>hi</p>
  </body>
</html>"""),