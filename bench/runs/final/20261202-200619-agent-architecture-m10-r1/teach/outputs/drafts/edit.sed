79,92d
170,183d
s/>same guide</>Context windows guide</
s/>guide<\/a>/>Context windows guide<\/a>/
s/>source<\/a>/>Anthropic on context engineering<\/a>/
s/"Yes\. " : "Not quite\. "/"Correct. " : "Wrong. "/
s/Providers may discount repeated input (called caching), but it still takes up window space/Discounts for repeated input (caching) are not covered here, so do not budget on them. Cached text still takes up window space/
s/ Caching can lower the price\.//
s/Load only the current student's notes\./Load only the current student's notes, or one student's details can be repeated to another or used for their booking./
s/<p>What it learned in training, and the text it is given\. A rule posted after training reaches it only if that text is put into its input\. Today is about managing that input\.<\/p>/<ul><li>Training, and the text it is given.<\/li><li>A new rule must be put into its input.<\/li><\/ul>/
s/<p>Call 2: 2,000 + 50.*not returned\.<\/p>/<ul><li>Call 2: 2,000 + 50 + 1,000 = 3,050.<\/li><li>Call 3: 3,050 + 150 = 3,200.<\/li><li>Billed: 2,000 + 3,050 + 3,200 = 8,250, not 3,200 (the last call only).<\/li><li>Saving: 6,000.<\/li><li>Risk: the fix or a warning was not returned.<\/li><\/ul>/
s/<p>(a) Fetched from the calendar.*right now\.<\/p>/<ul><li>(a) Fetch from the calendar: a saved copy goes stale.<\/li><li>(b) Save a dated note; load it on later visits.<\/li><li>(c) Context: needed right now.<\/li><\/ul>/
s/^<p>Models measure text in <dfn>tokens<\/dfn>: small chunks, often a word or part of a word\./<p>Models measure text in <dfn>tokens<\/dfn>: small chunks, often a word or part of a word. For example, "unclogging" might be split into "un", "clog", "ging" (illustrative; real splits vary). A manual page might be several hundred tokens (a rough, made-up figure)./
s/^<p>Clearing removes the bulky.*new context, so no summary can reword them\.<\/p>/<p>Clearing drops old tool output and keeps the rest; do it once the model has used that output. When compacting, copy safety conditions word for word. For example, "Cut acrylic only with the extractor fan on" could be summarized as "discussed cutting acrylic", losing the condition.<\/p>/
s/ More room does raise the limit\. You still pay.*unless it is sent again\./ You still pay, context rot still applies, and a new conversation still starts without it./
s/<li>The model works from its training plus.*which has a limit\.<\/li>/<li>The context window is limited.<\/li>/
s/<li>Between steps, the history is kept.*cost adds up\.<\/li>/<li>Between steps, your program resends history, so cost adds up.<\/li>/
s/<li>A smaller context is cheaper.*lose details\.<\/li>/<li>Smaller is cheaper, but trimming can lose details.<\/li>/
