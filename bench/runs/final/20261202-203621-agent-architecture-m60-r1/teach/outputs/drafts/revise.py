import pathlib

p = pathlib.Path("drafts/lessons/0001-context-and-memory.html")
s = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global s
    assert s.count(old) >= 1, old
    s = s.replace(old, new, count)


def before(marker, text):
    rep(marker, text + marker)


# F13, F7
rep("Each section starts with these kinds of facts and then goes into depth.",
    "Each section opens with a problem, gives the short answer in bullets, then goes into depth.")
rep("Everything the model can look at while producing one reply is called",
    "Models measure text in small chunks called tokens, which section 2 explains. Everything the model can look at while producing one reply is called")
rep("usually tells you with an error or a stop reason.",
    "usually tells you with an error, or with a stop reason (a field in the response saying why the reply ended).")
# F2, F3
rep("Anthropic's engineers describe an effect they call <dfn>context rot</dfn>:",
    "Anthropic's engineers describe an effect known as <dfn>context rot</dfn>:")
rep("That is a statement about what is workable, not about what is cheapest. With many calls and a small budget, you have the $144 against $3.60 arithmetic to weigh.",
    "Their case for this on cost and speed relies on prompt caching. Without a discount, you have the $144 against $3.60 arithmetic to weigh. Also note that 200,000 tokens would fill the whole made-up window from section 2, with no room for instructions or an answer. A collection has to be well under your window for this to work.")
# F4
rep('arranged so that <a href="https://learn.microsoft.com/en-us/training/modules/improve-search-results-vector-search/4-understand-embedding">texts with similar meaning get nearby numbers</a>.',
    'that <a href="https://www.anthropic.com/engineering/contextual-retrieval">encode meaning</a> (Anthropic, Contextual Retrieval). Texts with similar meaning get similar numbers, so the search looks for the closest ones.')
rep('<li><a href="https://learn.microsoft.com/en-us/training/modules/improve-search-results-vector-search/4-understand-embedding">Understand embeddings</a>: a short introduction to meaning-based search.</li>\n', '')
# F5
rep('the <a href="https://discuss.huggingface.co/c/intermediate/6?page=3">Hugging Face forums</a>.',
    'the <a href="https://discuss.huggingface.co/c/intermediate/6?page=3">Intermediate category of the Hugging Face forums</a> (the link opens an older page of threads; start a new topic there).')
# F6: name the page beside inline citations
head, sep, tail = s.partition('<section id="further"')
names = {
    "https://anthropic.com/engineering/effective-context-engineering-for-ai-agents": "Anthropic, context engineering",
    "https://platform.claude.com/docs/en/build-with-claude/context-windows": "Claude docs, Context windows",
    "https://platform.claude.com/docs/en/build-with-claude/working-with-messages": "Claude docs, Messages",
    "https://platform.claude.com/docs/en/about-claude/glossary": "Claude docs, Glossary",
    "https://platform.claude.com/docs/en/about-claude/pricing": "Claude docs, Pricing",
    "https://docs.langchain.com/oss/python/concepts/memory": "LangChain, Memory",
    "https://www.anthropic.com/engineering/contextual-retrieval": "Anthropic, Contextual Retrieval",
}
import re


def label(m):
    name = names.get(m.group(1))
    after = head[m.end():m.end() + 40]
    if not name or "Context windows</a>" in m.group(0) or after.startswith(" (Anthropic, Contextual"):
        return m.group(0)
    if m.group(2) == "one provider's figures":
        return m.group(0).replace("one provider's figures", "Claude docs, Context windows")
    return m.group(0) + " <small>[" + name + "]</small>"


head = re.sub(r'<a href="([^"]+)">(.*?)</a>', label, head)
s = head + sep + tail

# F9, F10, compaction example
before('<p>For your assistant\'s usual requests, which run a few steps,', '''<h3>When to act, and what to pin</h3>
<p>Do not wait for an error. Before each call, your program counts the input tokens and compares them with a budget you chose. The budget must leave room for the answer and for the summarizing call itself. With the made-up 200,000 window, you might act once input passes 140,000.</p>
<p>Some facts are too important to trust to a summary. For those, your program stores them in a field of its own, outside the history, and adds that field to every call. This is called pinning here. A rule such as "never book after 9 pm" then survives any number of compactions, because compaction never touches it. Your booking code should also enforce it, since a model can still overlook text it was given.</p>
<h3>Before and after</h3>
<p>Here is the manual audit at the moment it crosses the budget. Sizes are illustrative.</p>
<pre><code>BEFORE (about 142,000 tokens)
  instructions and tools                    1,500
  user goal and "never book after 9 pm"       100
  40 manual extracts already checked      128,000
  model requests and short remarks          9,400
  latest extract, still being checked       3,000

AFTER (about 6,100 tokens)
  instructions and tools                    1,500
  pinned: goal, "never book after 9 pm"       100
  summary: machines done, problems found
    with page numbers, open questions       1,500
  latest extract, kept word for word        3,000</code></pre>
<p>Read what changed. The 40 finished extracts are gone, but their page numbers remain, so any of them can be fetched again. The unfinished extract is kept whole, because the model is still working from it. The pinned lines are copied by your program, not rewritten by the model.</p>
<p>Now test the summary. Ask the compacted agent: which machines are done? What was wrong with the first one? What is still open? If it cannot answer, change the instructions for the summary and try again on the same transcript.</p>
''')

# F5-session trace
before('<h3>Three risks to design against</h3>', '''<h3>One week, traced</h3>
<p>Follow one student from Monday to Monday.</p>
<ol>
<li><strong>Monday, during the chat.</strong> The student says they are building a drone frame and prefer evenings. Your program holds this in the session history, and nowhere else yet.</li>
<li><strong>Monday, booking.</strong> The booking tool writes the slot to the calendar. That is the official record, so you do not copy it into memory.</li>
<li><strong>Monday, saving.</strong> A tool call such as <code>save_pref</code> writes two small entries under the student's ID: preferred time "evenings", project "drone frame", each dated.</li>
<li><strong>Monday, session ends.</strong> The history is dropped. The model has nothing to forget, because it never stored anything.</li>
<li><strong>Next Monday, session starts.</strong> The login gives the ID. Your program loads the two entries and adds them to the context, labeled as saved earlier, with their dates.</li>
<li><strong>"Same as last week, please."</strong> The saved entries do not say when last week's slot was. The model asks for a booking lookup, reads Monday's slot from the calendar, checks that the same time is free this week and asks the student to confirm.</li>
</ol>
<p>The context on the second Monday might include:</p>
<pre><code>Saved about this student (may be out of date):
- preferred time: evenings (saved Monday last week)
- project: drone frame (saved Monday last week)</code></pre>
<p>That is a few dozen tokens instead of a whole transcript. Deciding <em>when</em> to write is your choice. Saving as facts appear protects you if the session is cut off. Saving at the end lets you collect only what turned out to matter.</p>
''')

# F11
before('<h3>Step 3: decide when to search</h3>', '''<p><strong>How many chunks to return?</strong> Start small, say three. Then run your test questions. If the right page is often missing from the results, return more or improve the search. If the right page is nearly always first, return fewer and save tokens. Every extra chunk is paid for on this call and on each later call that carries it in the history.</p>
''')

# Notes trace and practice
before('<h3>Keep three things apart</h3>', '''<h3>One resume, traced</h3>
<p>It is the next day, and you restart the audit with an empty history.</p>
<ol>
<li><strong>Call 1.</strong> The context holds your instructions, the tool definitions and "continue the audit". The instructions say to read the notes first, so the model requests <code>read_notes()</code>.</li>
<li><strong>The program reads the file</strong> and returns the five lines as a tool result.</li>
<li><strong>Call 2.</strong> The context now includes those lines. The model sees that the printer is next and requests a search of the printer manual.</li>
<li><strong>The program returns the safety sections.</strong> In the next call the model compares them with the current rules.</li>
<li><strong>The model requests</strong> <code>write_note("Done: 3D printer (no problems found)")</code>. Your program appends it, with the date.</li>
</ol>
<p>Nothing from yesterday's history was needed. Notice the order in the last step: the note is written as soon as a machine is finished. If the agent waited until the end of the whole audit, a crash or a step limit would lose all of its progress.</p>
<p>Notice also what the third line of the file did. "Done: lathe (no problems found)" records a negative result. Without it, the agent cannot tell a machine that passed from one it never opened.</p>
<div class="check"><span class="label">Your turn: write the note</span>
<p>The agent has just checked the CNC router. Page 22 tells users to wear gloves near the spinning bit, which staff say is no longer allowed. The drill press is next. It is unclear whether page 30 is also outdated. Write the note lines you would want it to save.</p>
<details><summary>Show a solution</summary>
<ul>
<li><code>Done: CNC router (p. 22 outdated glove advice; source: staff)</code></li>
<li><code>Next: drill press</code></li>
<li><code>Open: is router p. 30 outdated? ask staff</code></li>
<li>Each line needs a date, which the writing tool can add.</li>
<li>Wrong if you copied the page text, left out the page number, or recorded page 30 as a confirmed fault.</li>
</ul></details></div>
''')

# F8 worked estimate
a = s.index("<p><strong>Step 3: estimate cost.</strong>")
b = s.index("<p><strong>Step 4: name a risk and a guard.</strong>")
s = s[:a] + '''<p><strong>Step 3: estimate cost.</strong> Start with 1,500 tokens of rules, tools and message, plus 200 of saved preferences. Each lookup request is 100 tokens of output and then joins the history along with its result.</p>
<table>
<tr><th>Call</th><th>Input</th><th>Output</th><th>Result added after</th></tr>
<tr><td>1</td><td>1,700</td><td>100: last booking</td><td>200</td></tr>
<tr><td>2</td><td>2,000</td><td>100: training check</td><td>100</td></tr>
<tr><td>3</td><td>2,200</td><td>100: manual search</td><td>1,200</td></tr>
<tr><td>4</td><td>3,500</td><td>100: free slots</td><td>300</td></tr>
<tr><td>5</td><td>3,900</td><td>200: fix and proposed slot</td><td>none</td></tr>
<tr><td><strong>Total</strong></td><td><strong>13,300</strong></td><td><strong>600</strong></td><td></td></tr>
</table>
<p>At $1 per million input and $5 per million output tokens, that is $0.0133 + $0.0030 = $0.0163. At 3,000 such requests a month it is $48.90. The calls that follow the student's confirmation would add to it. Notice that the manual result is carried in calls 4 and 5, so a shorter extract saves twice.</p>
''' + s[b:]

# faded step 3 with price
rep("Then it answers. What is the total input?",
    "Then it answers in 200 tokens. At $1 per million input and $5 per million output tokens, what are the total input, total output and cost?")
a = s.index("<p><strong>Step 2.</strong> Training status:")
b = s.index("</details></div>", a)
s = s[:a] + '''<p><strong>Step 2.</strong></p>
<ul>
<li>Training status: live lookup, because it is official and can change.</li>
<li>Alarm and stopping point: load from the student record if saved yesterday; otherwise ask. Nothing else knows them.</li>
<li>Alarm meaning: retrieve from the router manual, with exact keyword search for the code.</li>
<li>Saturday: live calendar lookup.</li>
</ul>
<p><strong>Step 3.</strong></p>
<ul>
<li>Input: 1,500 + (1,500 + 100 + 1,200 = 2,800) = 4,300.</li>
<li>Output: 100 + 200 = 300.</li>
<li>Cost: $0.0043 + $0.0015 = $0.0058.</li>
<li>The training and calendar lookups are left out of this simplified count.</li>
</ul>
<p><strong>Step 4.</strong></p>
<ul>
<li>Risk: the assistant guesses the alarm, or implies it is safe to continue.</li>
<li>Guard: never guess a code; ask for it and cite the manual page. A booking is not clearance to run the machine. An unresolved alarm goes to staff first.</li>
</ul>
<p><strong>Errors to check for:</strong> assuming the model remembers yesterday; answering 2,800 input (you forgot call 1); loading the whole router manual; trusting an old chat for training status.</p>
''' + s[b:]

# F15 other answers as bullets
def answer(question_marker, bullets):
    global s
    i = s.index(question_marker)
    a = s.index("</summary>", i) + len("</summary>")
    b = s.index("</details>", a)
    s = s[:a] + "\n<ul>" + "".join("<li>" + x + "</li>" for x in bullets) + "</ul>\n" + s[b:]


answer("<span class=\"label\">Recall 1</span>", [
    "It has to be put into the text the model is given, for example as the result of a tool that looks it up.",
    "Reason: training ended before yesterday, and your makerspace records were never a reliable part of it. A model knows what it learned in training plus what is in its input.",
    "Today is about managing that input."])
answer("<span class=\"label\">Recall 2</span>", [
    "A token.", "In section 2 it becomes the unit for both space and money."])
answer("Add a fourth call to the trace", [
    "4,100 tokens.", "Call 3's 3,800, plus the 100-token request, plus the 200-token result.",
    "Total input becomes 8,700 + 4,100 = 12,800. One small lookup cost far more than 300 tokens because it added a whole extra call."])
answer("the retrieved chunk contains the procedure but not the warning", [
    "Fix the chunking: split on section boundaries so warnings stay with their procedures, or attach a section's warnings to each of its chunks.",
    "Then rerun the question and look at what is retrieved.",
    "A bigger window would not change which text is in the chunk."])

p.write_text(s, encoding="utf-8")
print(len(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style)>.*?</\1>", " ", s)).split()))
