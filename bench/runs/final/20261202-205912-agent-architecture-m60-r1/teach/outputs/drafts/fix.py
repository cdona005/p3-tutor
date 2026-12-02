import re
p='drafts/lessons/0001-context-and-memory.html'
s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new)
def before(a,t): rep(a,t+a)
def span(a,b,t):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+t+s[j:]

# F2
rep("and for models that produce reasoning tokens, those too","and for models that write out working before they answer (counted as reasoning tokens), that too")
rep("<td>Chat turns and reasoning</td>","<td>Chat turns and model replies</td>")
rep("Anthropic calls it one of the safest, lightest-touch forms of compaction","Anthropic calls it one of the safest, lightest-touch ways to compact a history, meaning to shrink it while keeping what matters")
rep('context engineering article</a>), a word defined just below. It','context engineering article</a>). It')

# F5
span("<p>Some providers discount repeated input","<p>What to do, with your small budget:</p>",'''<h3>Caching lowers the price, not the size</h3>
<p>Resending the same opening text again and again is wasteful, so some providers offer <dfn>prompt caching</dfn>: they save their processing of the start of your input and reuse it when a later call begins with exactly the same content. Anthropic's version works as follows (<a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">prompt caching docs</a>).</p>
<ul>
<li><strong>Match:</strong> the opening part must be identical. Put stable material (tools, instructions) first and changing material (the question, today's date) later.</li>
<li><strong>Price:</strong> reading from the cache costs a small fraction of normal input. Writing to it costs more than normal input.</li>
<li><strong>Lifetime:</strong> entries expire, after five minutes by default, and are refreshed each time they are used. A quiet makerspace may often miss.</li>
<li><strong>Limits:</strong> very short prompts are not cached.</li>
<li><strong>Window:</strong> cached text is still input the model reads, so plan on it taking up room and competing for attention.</li>
</ul>
<p>Other providers differ, so check yours. Treat caching as a saving to measure, not a reason to stop trimming.</p>
''')

# F10, F11
rep(" Freeing memory you no longer need is normal in programming; this is the same instinct applied to tokens.","")
rep(" A queue that drops from the front has no idea which item was the request.","")
rep("Tempting, because on an open-book exam, bringing more books seems harmless. But","Tempting, because more information sounds like it can only help. But")
span("<p>Note two things. First,","<p>The same source says to treat context",'''<p>What this means for you:</p>
<ul>
<li>You do not need to hit the hard limit for it to matter. "It fit" does not mean "it will be used".</li>
<li>It is a gradual decline, not a cliff, and its strength differs between models.</li>
<li>Do not expect an error message. The risk is an answer that misses a warning on page 87, or mixes up two machines, and reads as confidently as a correct one.</li>
</ul>
''')
span(" It is fairly safe because the data can usually","<h3>Compact the history</h3>",'''</p>
<ul>
<li><strong>Why it is fairly safe:</strong> the data can usually be fetched again.</li>
<li><strong>What you keep:</strong> the pointer (which tool, which arguments) instead of the data, like a file path instead of the file's contents.</li>
<li><strong>Where that comparison stops:</strong> a calendar changes, so fetching again may return something different. For bookings that is what you want: the current state.</li>
</ul>
''')

# F3
before("<p>The crudest option is to cut the oldest messages",'''<h3>A summary that loses something</h3>
<p>Here is a shortened history from a long visit:</p>
<pre><code>1 Student: I need a 3D printer next week, about 3 hours.
2 Student: Not before 4 pm Thursday, I have lab.
3 Tool:    calendar for the week (6,000 tokens)
4 Student: Printer 2 jammed on me last time, avoid it.
5 Agent:   Offered Wed 10:00 on printer 1.
  Student: No, mornings are out.
6 Agent:   Offered Thu 13:00 on printer 3.</code></pre>
<p>A first attempt at a summary reads: "Student wants a 3-hour 3D print next week. Calendar checked. Wednesday offer was rejected." It is short and it sounds fine. It has dropped three things that change the next action: the Thursday limit, the printer to avoid and the fact that all mornings are out. The offer in line 6 already broke the Thursday limit, and the bad summary hides the mistake.</p>
<p>A better one is organized by what must survive:</p>
<pre><code>Goal: 3-hour 3D print, next week.
Constraints: no mornings; Thursday only from 16:00;
             not printer 2.
Done: nothing booked yet. Wed 10:00 rejected.
Open: Thu 13:00 offer is invalid (before 16:00).</code></pre>
<p>It is longer than the bad one and far shorter than the history. A fixed set of headings like this is easy to put in the summarizing instruction and easy to check by eye.</p>
<div class="check"><span class="label">Your turn: write the summary</span>
<p>Write what must survive from this history, in four lines or fewer.</p>
<ol>
<li>Student: "I want to cut acrylic Friday."</li>
<li>Tool: training record says laser training is complete.</li>
<li>Student: "My sheet is 6 mm, and I can only stay until 5 pm."</li>
<li>Tool: full Friday calendar, 3,000 tokens.</li>
<li>Agent: booked the laser cutter Friday 3 to 4 pm.</li>
<li>Student: "Can you also tell me the settings?"</li>
</ol>
<details><summary>Compare your summary</summary>
<p>Goal: cut 6 mm acrylic Friday. Constraint: leaves by 5 pm. Done: training record checked and complete; laser cutter booked Friday 3 to 4 pm. Open: give settings for 6 mm acrylic.</p>
<ul>
<li>Missing the booking: wrong. The agent may book twice.</li>
<li>Missing material or thickness: wrong. The open question cannot be answered.</li>
<li>Keeping the calendar listing: wrong. It has been used.</li>
</ul></details></div>
''')

# F6, F7
rep("and silently omit the warning at step 4.</p>",'''and silently omit the warning at step 4.</p>
<p>How to cut so this does not happen:</p>
<ul>
<li>Split at section and procedure boundaries, not every so many characters.</li>
<li>Keep each warning in the same chunk as the steps it applies to.</li>
<li>Repeat the section title at the top of each chunk.</li>
<li>When a hit is one part of a longer procedure, fetch the neighboring chunks too.</li>
</ul>''')
rep("You do not need to know how embeddings are built to make this design choice.</p>",'''You do not need to know how embeddings are built to make this design choice.</p>
<p>Combining them is simple in outline:</p>
<ol>
<li>Run both searches on the same question.</li>
<li>Merge the two ranked lists, favoring passages that rank high in either or both.</li>
<li>Drop duplicates.</li>
<li>Keep only the top few for the context.</li>
</ol>''')
before("<p>A <dfn>hybrid</dfn> does some of each.",'''<p>Here is searching again, traced. The student asks: "The vinyl cutter is tearing my sticker. What do I change?"</p>
<ol>
<li>The agent calls <code>search_manuals("tearing sticker", machine="vinyl cutter")</code>.</li>
<li>The top result is about peeling finished stickers off their backing. It shares words with the question but is the wrong topic.</li>
<li>The agent reads it, sees the mismatch and searches again for "blade depth and cutting force".</li>
<li>The new result is the troubleshooting section. The agent answers from it and gives the page.</li>
</ol>
<p>A single up-front search would have handed the model only the first result. The recovery cost an extra search and an extra model call, which resends the history, including the unhelpful passage unless you clear it. That is the trade: a second chance in return for more tokens and time.</p>
''')

# F8
rep("<li><strong>Growth:</strong> notes pile up, so keep them short and prune them.</li>","<li><strong>Growth:</strong> notes pile up. Keep one entry per student and topic, overwrite it when it changes, ignore entries older than a limit you choose (say one semester) and cap how many load.</li>")
before('<div class="box misconception"><span class="label">Two common mix-ups</span>','''<h3>Two visits, one note updated</h3>
<p>Here is how those rules behave. The store is a dictionary keyed by student and topic, so a new value replaces the old one.</p>
<pre><code># Visit 1, Nov 30: "I like afternoons."
store[("s123", "time")] = ("afternoons", "2026-11-30")

# Visit 2, Feb 3: the note loads into the context.
# Student: "My labs moved. Mornings only now."
store[("s123", "time")] = ("mornings", "2027-02-03")</code></pre>
<ol>
<li>At the start of visit 2, your code loads only the entries for s123 that are within the age limit.</li>
<li>The student says something that conflicts with the note. For a preference, what they say now wins.</li>
<li>The agent requests <code>save_note</code> with the new value, and your code overwrites the entry. Two contradictory notes never sit side by side.</li>
</ol>
<p>The same rule does not apply to official facts. If a student's statement conflicts with the training database, act on the database until it is updated by whoever owns it.</p>
''')

# F4
before('<details><summary>Show a solution</summary>','''<p><strong>Step 6 (new judgment).</strong> The student adds: "Staff renewed my training yesterday. And forget afternoons, I can only do mornings now." The database still shows the training as expired, and your saved note says "prefers afternoons". What does the assistant do about each?</p>
''')
rep("<p><strong>Errors to fix if you made them:</strong></p>",'''<p><strong>Step 6.</strong> Training: the database is the source of truth, so do not book the restricted machine on the student's word. Say the record still shows expired and send them to staff. Preference: the student owns this fact, so use mornings now and overwrite the dated note. Same shape of conflict, opposite winners, because the owner of the fact differs.</p>
<p><strong>Errors to fix if you made them:</strong></p>''')
rep('<li><a href="https://help.openai.com','<li><a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">Prompt caching</a>: matching, prices and lifetime of cached input.</li>\n<li><a href="https://help.openai.com')
open(p,'w').write(s)
t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>','',s)
print(len(re.sub(r'<[^>]+>',' ',t).split()))
