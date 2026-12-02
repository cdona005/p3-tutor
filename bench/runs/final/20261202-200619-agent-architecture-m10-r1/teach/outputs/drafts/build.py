import re
t = open('.claude/skills/teach/references/lesson-template.html').read()
style = t[t.index('  <style>'):t.index('</style>') + 8]
script = t[t.index('<script>\n  //'):t.index('</body>')]

CE = "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
CW = "https://platform.claude.com/docs/en/build-with-claude/context-windows"
MA = "https://platform.claude.com/docs/en/build-with-claude/working-with-messages"
LC = "https://docs.langchain.com/oss/python/concepts/memory"
CR = "https://www.anthropic.com/news/contextual-retrieval"


def check(q, opts, ans):
    lis = "".join(
        f'<li><button type="button" data-correct="{"true" if c else "false"}" data-why="{w}">{o}</button></li>\n'
        for o, c, w in opts)
    return (f'<div class="check" data-check><span class="label">Check yourself</span><p>{q}</p><ul class="choices">\n{lis}</ul>'
            f'<p class="feedback" aria-live="polite"></p><details><summary>Show the answer</summary><p>{ans}</p></details></div>\n')


def box(x, y, w, h, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="currentColor" stroke-width="1.5" {extra}/>'


def txt(x, y, s, a="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" fill="currentColor" font-family="system-ui, sans-serif" font-size="18">{s}</text>'


def fig(n, h, title, inner, cap):
    return (f'<figure><svg viewBox="0 0 640 {h}" role="img" aria-labelledby="f{n}"><title id="f{n}">{title}</title>{inner}</svg>'
            f'<figcaption>Figure {n}. {cap}</figcaption></figure>\n')


def line(a, b, c, d):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/>'


f1 = box(10, 20, 620, 110)
for x, w, s in [(20, 115, "instructions"), (140, 70, "tools"), (215, 110, "messages"), (330, 130, "tool results"), (465, 155, "room for reply")]:
    f1 += box(x, 45, w, 60) + txt(x + w / 2, 81, s)
f1 += txt(320, 158, "one context window: one shared limit")
f1 = fig(1, 170, "One context window shared by instructions, tools, messages, tool results and the reply", f1, "Every part competes for the same space.")

f2 = ""
for i, (old, new, total) in enumerate([(0, 2000, "2,000"), (2000, 4050, "6,050"), (6050, 150, "6,200")]):
    y, s = 15 + i * 50, 0.07
    f2 += txt(10, y + 24, f"Call {i+1}", "start")
    if old:
        f2 += f'<rect x="90" y="{y}" width="{old*s:.1f}" height="34" fill="var(--rule)" stroke="currentColor"/>'
    f2 += f'<rect x="{90+old*s:.1f}" y="{y}" width="{new*s:.1f}" height="34" fill="var(--accent)" stroke="currentColor"/>'
    f2 += txt(f"{100+(old+new)*s:.1f}", y + 24, total, "start")
f2 += txt(10, 185, "Gray: sent again. Colored: new in this call.", "start")
f2 = fig(2, 200, "Input tokens for three calls: 2,000, then 6,050, then 6,200", f2, "Old content is sent, and paid for, again.")

f3 = '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>'
f3 += box(200, 20, 240, 80, 'style="stroke:var(--accent)"') + txt(320, 55, "Context window") + txt(320, 80, "(what the model sees)")
f3 += box(20, 200, 240, 60) + txt(140, 236, "Saved notes") + box(380, 200, 240, 60) + txt(500, 236, "Machine manuals")
f3 += line(100, 198, 220, 104) + line(290, 104, 170, 198) + line(500, 198, 410, 104)
f3 += txt(140, 135, "program loads", "end") + txt(245, 175, "agent writes", "start") + txt(468, 140, "search returns", "start") + txt(486, 165, "a few parts", "start")
f3 = fig(3, 275, "Saved notes and manuals sit outside the context window until brought in", f3, "Stored text is seen only after it is brought in.")

body = f'''<header><div class="kicker">Lesson 1 &middot; 10 minutes</div>
<h1>Context and memory: what your agent can see</h1>
<p class="lead">By the end of this lesson you can decide, for each piece of information your makerspace assistant handles, whether to put it in the context, save it, or fetch it when needed, and say what that does to cost.</p>
<div class="meta"><span>Objective O3: context and memory in an agent</span><span>About 10 minutes</span></div>
<div class="box mission"><span class="label">Why this matters for you</span><p>Your assistant has to answer from long machine manuals and remember each student's training status between visits. You will have to defend how it does both, on a small budget, at your design review.</p></div></header>

<section id="warm-up"><h2>Warm-up</h2><div class="check"><span class="label">Recall</span>
<p>A model can draw on two sources when it answers. What are they? How would it learn about a makerspace rule posted yesterday?</p>
<details><summary>Check your answer</summary><p>What it learned in training, and the text it is given. A rule posted after training reaches it only if that text is put into its input. Today is about managing that input.</p></details></div></section>

<section id="s1"><h2>1. The context window</h2>
<p>Why not paste every machine manual into the prompt and let the model sort it out? Because one call can only hold so much.</p>
<p>Models measure text in <dfn>tokens</dfn>: small chunks, often a word or part of a word. The <dfn>context window</dfn> is all the text the model can reference while generating a response, including the response itself (<a href="{CW}">context windows guide</a>). Its maximum size depends on the model.</p>
<p>These all count toward it (<a href="{CW}">same guide</a>):</p>
<ul><li>your instructions (the system prompt)</li><li>your tool definitions (the descriptions of each tool)</li><li>every message so far</li><li>every tool result, such as a manual page</li><li>the reply being written</li></ul>
<p>Think of a function with one hard cap on the size of its arguments and return value combined. If the input alone is too big, the API in that guide rejects the request. On its newer models, a reply that runs into the limit stops early (<a href="{CW}">details</a>). Other services may handle overflow differently.</p>
{f1}
{check("Which of these takes up room in the window on a given call?", [
    ("A manual stored on your server", False, "Stored is not seen. It takes no room until your program puts some of it in the request."),
    ("All text the model trained on", False, "Training shaped the model itself. That text is not part of your request."),
    ("A manual page a tool returned", True, "The result is added to the request, so the model can read it and it uses up space.")],
    "The returned manual page. Only what is in the request, plus the reply, occupies the window.")}
</section>

<section id="s2"><h2>2. Between steps: the program remembers</h2>
<p>The model asks to search the manuals. On the next call, how does it still know the student's question?</p>
<p>By itself, it does not. By default the API is <dfn>stateless</dfn>, meaning it keeps nothing from your last request, so you send the full conversation history with each one (<a href="{MA}">Messages API guide</a>). It is like a stateless HTTP server that relies on the caller to send what it needs.</p>
<p>So your program keeps the history, for example in a Python list called <code>messages</code>. After each step it appends the model's request and the tool's result, then sends the whole list again.</p>
<p>Some services will store that history for you. The model still reads it as input; you are just not the one resending it. This within-conversation state is called <dfn>short-term memory</dfn> (<a href="{LC}">LangChain memory overview</a>).</p>
<div class="box misconception"><span class="label">A common mix-up</span><p>"The model remembers what I just said." It feels that way because a chat app supplies the earlier turns for you. Drop the question from what is sent and the model has no way to see it.</p></div>
<div class="box worked"><span class="label">Worked example (token counts are made up)</span>
<p>"My print failed with a clogged nozzle. How do I fix it, and can you book the 3D printer Thursday?"</p>
<ol><li><strong>Call 1</strong> sends instructions, tool definitions and the question: 2,000 input tokens. The model asks for a manual search.</li>
<li><strong>Call 2</strong> adds that request (50) and the manual pages it returned (4,000): 6,050. The model asks for a booking.</li>
<li><strong>Call 3</strong> adds the booking request (50) and confirmation (100): 6,200. The model answers.</li>
<li><strong>Window check:</strong> the limit applies to one call at a time. The largest is 6,200, and it also needs room for the reply.</li>
<li><strong>Bill:</strong> add all the calls: 2,000 + 6,050 + 6,200 = 14,250 input tokens. Output tokens cost extra.</li></ol></div>
<p>Notice that you sent the manual pages twice. Providers may discount repeated input (called caching), but it still takes up window space (<a href="{CW}">guide</a>).</p>
{f2}
{check("Suppose one more model call were needed. What happens to input cost?", [
    ("Only the newest tool result is billed", False, "The whole history is input again, not just the newest part."),
    ("The whole history is billed once more", True, "Each call sends everything so far, so one more call pays for all of it again, plus the new part. Caching can lower the price."),
    ("Nothing, since the model already read it", False, "The model keeps nothing between calls. It reads the history afresh.")],
    "The whole history is sent, and billed, once more.")}
</section>

<section id="s3"><h2>3. Keep the window small</h2>
<p>Everything fits in the window. Why care?</p>
<p>First, cost: an extra token can be paid for on every later call. Second, quality: as the token count grows, the model gets worse at accurately recalling what is in there. This is called <dfn>context rot</dfn> (<a href="{CE}">Anthropic on context engineering</a>). It is a gradual slope, not a cliff. So treat context as a budget and include the smallest set of useful text.</p>
<table><tr><th>Remedy</th><th>Risk</th></tr>
<tr><td>Make tools return less</td><td>The needed part is left out.</td></tr>
<tr><td>Clear old tool results</td><td>You may have to fetch one again.</td></tr>
<tr><td><dfn>Compaction</dfn>: summarize the history and continue from the summary (<a href="{CE}">source</a>)</td><td>A detail, such as a safety condition, gets lost.</td></tr></table>
<p>For your assistant, I suggest you start by limiting what tools return. It is simple and saves tokens from the first long result. Add compaction only if conversations actually get long.</p>
<div class="box misconception"><span class="label">A common mix-up</span><p>"A bigger window solves memory, so put everything in." More room does raise the limit. You still pay for what you send, context rot still applies, and nothing carries over to a new conversation unless it is sent again.</p></div>
{check("A long repair chat is compacted. What should you protect most carefully?", [
    ("The exact safety warnings already given", True, "A summary can blur or drop a condition. Keep critical facts word for word."),
    ("Every raw search result ever returned", False, "Keeping all of them defeats the point. They are usually bulky and can be fetched again."),
    ("The friendly greetings from the start", False, "Greetings carry nothing the next step needs.")],
    "The safety warnings: losing a condition can hurt someone, and they are short enough to keep word for word.")}
<div class="check"><span class="label">Your turn: same print request</span>
<p><code>search_manuals</code> now returns only the best section: 1,000 tokens instead of 4,000. Call 1 is still 2,000. Work out calls 2 and 3, the billed input total, and the saving. Then name one risk.</p>
<details><summary>Show a solution</summary><p>Call 2: 2,000 + 50 + 1,000 = 3,050. Call 3: 3,050 + 150 = 3,200. Total: 2,000 + 3,050 + 3,200 = 8,250. Saving: 14,250 &minus; 8,250 = 6,000, which is 3,000 fewer tokens on each of two calls. The total is not 3,200; that is only the last call. Risk: the fix, or a warning, is in a section that was not returned.</p></details></div>
</section>

<section id="s4"><h2>4. Between sessions: save it, then load it</h2>
<p>Sam told your assistant last week, "I only print in PLA" (a common printing plastic). Today Sam is back and the assistant has no idea. Why?</p>
<p>The new conversation started with a new, empty history. Compare RAM with disk: <code>messages</code> is working state for one conversation, while a file or database lasts. (You could save the list to disk, but it only matters if it is loaded again.) The analogy stops here: nothing is paged back automatically. Your program or a tool must put saved text into the context.</p>
<p>Information kept across conversations is <dfn>long-term memory</dfn> (<a href="{LC}">memory overview</a>). One way to build it is <dfn>note-taking</dfn>: the agent writes notes outside the context window and pulls them back in later (<a href="{CE}">Anthropic</a>). Notes also help within a long task, because they survive compaction.</p>
<p>With a <code>save_note</code> tool, a note might be:</p>
<pre><code>{{"student": "sam-01",
 "date": "2026-11-25",
 "note": "Prints only in PLA"}}</code></pre>
<p>When Sam returns, your program looks up notes for <code>sam-01</code> and adds them to the first request. Good rules for your design:</p>
<ul><li><strong>Save little and specific.</strong> Whole transcripts are costly to reload.</li>
<li><strong>Date notes.</strong> They go stale, and the model can write them wrongly.</li>
<li><strong>Keep students separate.</strong> Load only the current student's notes.</li>
<li><strong>Look up official facts.</strong> Training status should come from the makerspace's record each time it matters, not from a note the model wrote.</li></ul>
<div class="box misconception"><span class="label">A common mix-up</span><p>"The model learns from our chats, so it will remember Sam." Calling the model does not retrain it. An assistant remembers Sam when something saves the information and puts it back into the input.</p></div>
{check("Where should the assistant get Sam's drill press certification?", [
    ("From a note the model saved", False, "A note can be stale or wrong. It should not authorize equipment use."),
    ("From the official training records", True, "The record is the authority and reflects changes, such as an expired certification."),
    ("From the model's own trained memory", False, "Training did not include your current records, and chatting does not add them.")],
    "The official training records, looked up when needed.")}
</section>

<section id="s5"><h2>5. Retrieval: fetch only what you need</h2>
<p>The CNC router manual is long, and the student's question needs one part of it. What do you send?</p>
<p><dfn>Retrieval</dfn> means searching a stored source and putting only the matching parts into the context. It is like using a database index to read a few rows instead of loading the whole table.</p>
<p>It can happen before the model call: your program searches, then includes the results. Or the agent can do it <em>just in time</em>: it holds light references, such as file paths or links, and loads content with a tool while it works (<a href="{CE}">Anthropic</a>). A <code>search_manuals</code> tool lets your agent fetch while it works.</p>
<p>A common setup splits documents into small chunks and searches them by exact words, by meaning, or both (<a href="{CR}">Contextual Retrieval</a>).</p>
<p>Search can miss. To limit the damage:</p>
<ul><li>return page numbers with the text, so answers can be checked</li><li>have the assistant say when it found nothing relevant</li><li>always include the machine's safety page, since a warning may sit far from the matching text</li></ul>
<p>Retrieval is not always worth it. If a source is small enough, you can simply include all of it (<a href="{CR}">same article</a>), provided the cost per call is acceptable.</p>
<div class="box misconception"><span class="label">A common mix-up</span><p>"Once it has searched the manual, the model knows the manual." It was given a few pieces, as input, for that conversation. It never saw the rest.</p></div>
{f3}
<table><tr><th>Information</th><th>Where it goes</th></tr>
<tr><td>Today's question</td><td>In context</td></tr>
<tr><td>Sam's material preference</td><td>Saved, loaded when Sam returns</td></tr>
<tr><td>CNC router manual</td><td>Stored, retrieved in parts</td></tr></table>
{check("The makerspace rules are half a page and apply to every request. Best choice?", [
    ("Search for rules only when asked", False, "The student may not ask, and a rule that applies would be missed. Searching saves little for something this small."),
    ("Save rules inside each student's notes", False, "Rules are shared, not per student. Many copies would go out of date."),
    ("Include the rules in every call", True, "They are short and always relevant, so the cost is small and nothing depends on a search.")],
    "Include them in every call.")}
</section>

<section id="summary"><h2>Summary</h2><div class="box summary"><ul>
<li>The model works from its training plus what is in the context window, which has a limit.</li>
<li>Between steps, the history is kept outside the model and fed back in on each call, so cost adds up.</li>
<li>A smaller context is cheaper and helps accuracy, but trimming can lose details.</li>
<li>Between sessions, only what was saved and loaded again carries over.</li>
<li>Retrieval brings in the relevant parts of a large source when needed.</li></ul>
<p><strong>Say it in your own words:</strong> explain to a teammate why the assistant forgot Sam, what you would save, and what you would retrieve.</p></div></section>

<section id="further" class="go-further"><h2>Go further</h2>
<p><strong>Read next:</strong> <a href="{CE}">Effective context engineering for AI agents</a>, which connects budgets, compaction, notes and just-in-time retrieval.</p>
<ul><li><a href="{CW}">Context windows</a>: what counts and what overflows.</li>
<li><a href="{MA}">Using the Messages API</a>: how history is sent.</li>
<li><a href="{LC}">Memory overview</a>: short-term and long-term memory.</li>
<li><a href="{CR}">Contextual Retrieval</a>: improving search over documents.</li></ul>
<p><strong>Test it with others:</strong> the <a href="https://forum.langchain.com/c/forum-feedback/2">LangChain Forum</a>; look for its agent discussions and ask for critique of your memory plan.</p></section>

<footer class="closing"><p>Anything unclear? Ask me in the chat; I can explain any part again or go deeper.</p>
<p>A short quiz on this lesson is ready (quiz 0002): ask me for it when you want to check what stuck.</p></footer>'''

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="p3-minutes" content="10">
<meta name="p3-objective" content="O3">
<title>Context and memory: what your agent can see</title>
{style}
</head>
<body>
<main>
{body}
</main>
{script}</body>
</html>
'''
open('drafts/lessons/0001-context-and-memory.html', 'w').write(page)
v = re.sub(r'(?s)<(script|style)>.*?</\1>', '', page)
v = re.sub(r'data-why="[^"]*"', '', v)
print(len(re.sub(r'<[^>]+>', ' ', v).split()))
