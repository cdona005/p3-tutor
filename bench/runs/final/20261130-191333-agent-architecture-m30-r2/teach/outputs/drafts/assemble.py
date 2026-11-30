import re, sys
d = '/tmp/p3-r0gpxt5_/drafts/'
head = '''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="p3-minutes" content="30">
  <meta name="p3-objective" content="O3">
  <title>Context and memory in an agent</title>
'''
out = head + open(d + 'style.part').read() + '</head>\n<body>\n' + open(d + 'body.part').read() + open(d + 'script.part').read() + '</body>\n</html>\n'
open(d + 'lessons/0001-context-and-memory-in-an-agent.html', 'w').write(out)
t = re.sub(r'<(script|style)\b.*?</\1>', '', out, flags=re.S)
t = re.sub(r'<[^>]+>', ' ', t)
print(len(t.split()))
