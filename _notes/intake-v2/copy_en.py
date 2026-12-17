# English copy. Esther (Wren v2/v3) owns the words. Override blocks below record each later wording pass.
C = {
 "lang": "en", "html_lang": "en", "other_lang_href": "/es/intake-v2.html", "other_lang_label": "Español", "other_lang_code": "es",
 "home": "/", "thanks": "/intake-v2-thanks.html", "privacy": "/privacy.html",
 "title": "Companion intake — TexanoAI",
 "desc": "The first step toward a companion built with you.",
 "skip": "Skip to the form",
 "preview_strip": "Preview only · not the live site · sending can deliver your card to our team",
 "logo_label": "TexanoAI home",
 "step_label": "Step {n} of 6", "saved": "Saved on this device",
 "steps": ["About you", "In your words", "Scenes", "Choices", "Name and look", "Your card"],
 "back": "Back", "next": "Next", "to_card": "Back to my card", "optional": "(optional)",
 "summary": "A few things need a look before you go on.",
 "empty": "Left blank for now.", "also": "Also uses:", "own_note": "(in your words)",
 "card_name": "Name:", "card_vibe": "Vibe:", "card_look": "Look:",
 "sendfail": "That didn't go through. Your answers are still here. Please try again.",
 # welcome
 "w_eyebrow": "Companion intake",
 "w_h1": "Hi. This is where we start making your companion, together.",
 "w_p": [
   "There are no right answers here, and nothing to pass. You'll write a few lines in your own words and pick from a few short scenes. It takes a few minutes.",
   "A person on our team reads what you write. Nobody presses a button and hands you a result.",
 ],
 "w_fixed": [
   "This is not a clinical or diagnostic test. It is not a clinic, and it is not a stand-in for the people who love you.",
   "What you share is input for your build. It is not your companion. Your companion keeps its own character, and the pen stays yours.",
 ],
 "w_time": "Six short steps, about 10 minutes. Your answers save on this device as you go.",
 "w_start": "Start",
 "w_resume": "Welcome back. Your answers are saved on this device.",
 "w_resume_go": "Pick up where I left off", "w_restart": "Start over",
 "hero_alt": "A dark midnight-navy room. A small round ceramic vessel, mended with thin gold kintsugi seams, sits on a walnut desk at lower right in warm side light.",
 # step 1
 "s1_h": "A few basics",
 "s1_lede": "So we know who you are and where you'll talk with your companion.",
 "name_l": "What should we call you?", "name_err": "Please tell us what to call you.",
 "email_l": "Email", "email_hint": "We'll write to you here about your build.", "email_err": "Please enter an email we can reach you at, like name@example.com.",
 "age_l": "I am 18 or older", "age_err": "You need to be 18 or older to continue.",
 "home_l": "Which one do you open first?", "home_err": "Please pick one, or choose None yet.",
 "home_opts": [("grok","Grok"),("chatgpt","ChatGPT"),("claude","Claude"),("gemini","Gemini"),("copilot","Copilot"),("several","A few of these"),("none","None yet")],
 "used_l": "What do you already use?",
 "used_opts": [("grok","Grok"),("chatgpt","ChatGPT"),("claude","Claude"),("gemini","Gemini"),("copilot","Copilot"),("other","Other")],
 "dev_l": "Where do you usually use it?", "dev_err": "Please pick one.",
 "dev_opts": [("phone","Mostly phone"),("computer","Mostly computer"),("both","Both")],
 # step 2
 "s2_h": "In your words",
 "s2_lede": "Nothing here is scored. Write as much or as little as you like.",
 "p1_t": "A clear day.", "p1_q": "Think of a day when you were at your best. What were you doing, and what did it feel like?",
 "p2_t": "What you love, and what you won't sand down.", "p2_q": "What do you love? And what about you stays, even when it isn't the easy thing for other people?",
 "p3_t": "What you want beside you.", "p3_q": "What would you want someone beside you to bring to your days?",
 "topics_l": "What are a few things you're always excited to talk about?",
 # step 3 intro
 "s3_h": "A few short scenes",
 "s3_p": [
   "Before you start: every reply below tells you the truth. They only differ in how they say it. Some say the point in the first sentence, and some give it a little ground first. Some are quick and some take their time. Some keep it short and some show the whole shape. Some push back, and some say it once and help you with what you chose.",
   "Pick the one that sounds most like how you'd want to hear it. If none of them fit, tell us how you'd want it said.",
 ],
 "s3_go": "Start the scenes",
 "sc_of": "Scene {n} of 4", "sc_opt_eyebrow": "Optional scene",
 "sc_pick": "Pick how you'd want it said. Show the full reply if you want to read it.",
 "show": "Show", "hide": "Hide", "show_aria": "Show full reply", "hide_aria": "Hide full reply",
 "none": "None of these. I'll say it my way.",
 "own_l": "None of these. Here's how I'd want it said:",
 "sc_err": "Pick one, or tell us how you'd want it said.",
 "sc_note": "Every one of these tells you the truth. The difference is how it's said.",
 "next_scene": "Next scene", "continue": "Continue",
 "sc5o_h": "One more scene, if you'd like",
 "sc5o_p": "It's about a family trip. It's optional, and skipping it is fine.",
 "sc5o_yes": "Try it", "sc5o_no": "Skip it",
 # step 4
 "s4_h": "Two choices",
 "s4_lede": "These are yours to pick. We don't guess them from your answers.",
 "steer_l": "On everyday choices, how would you like your companion to start?",
 "steer_opts": [("ask_first","Ask me first.","Ask what I think before you offer advice."),("recommend","Go ahead and recommend.","Tell me what you'd do, and I'll take it from there.")],
 "steer_note": "Either way, if there's a risk or a mistake, your companion will still tell you.",
 "steer_err": "Please pick how you'd like your companion to start.",
 "mem_l": "What may your companion keep between conversations?",
 "mem_opts": [("how_said","How you like things said (pace, format, how plain to be). This is the starting choice.","How you like things said."),
              ("goals","Also your goals, in your own words, when you share them.","Your goals, in your words."),
              ("projects","Also ongoing project context, like what you're working on and where you left off.","Ongoing project context.")],
 "mem_notes": ["Your companion does not keep guesses about what you believe, your politics, or your health.", "You can see, change, or clear what's kept at any time."],
 "be_l": "How would you like your companion to be with you?",
 "info_l": "Anything about how you take in information best?",
 "info_hint": "Optional. For example: short lists, a few sentences, an example first, or the big picture first.",
 "slow_l": "Anything you'd rather your companion take slow — for now?",
 # step 5
 "s5_h": "Name and look",
 "s5_lede": "Last part before your card. All of it is optional, and you can change it later.",
 "cname_l": "What would you name them?", "cname_hint": "No name yet is fine.",
 "vibe_l": "What's your ideal companion's vibe?", "vibe_pick": "Choose one (optional)",
 "vibe_opts": [("steady_friend","A steady friend"),("fierce_advocate","A fierce advocate"),("close_partner","A close partner"),("muse","A muse"),("teacher","A teacher"),("work_help","Help with the work"),("dragon","A dragon"),("something_else","Something else")],
 "look_l": "How do you picture them?",
 "look_hint": "A style, a mood, colors, an animal, a place. Please don't name or describe a real person.",
 "notes_l": "Anything else we should know before we start?",
 # step 6
 "s6_h": "Your card",
 "s6_lede": "Here's what you told us, in plain words. Tap Edit to change anything.",
 "edit": "Edit",
 "c_about": "About you", "c_words": "In your words", "c_scenes": "How you'd like to hear things", "c_choices": "Your choices", "c_look": "Name and look",
 "c_clear": "A clear day", "c_loves": "What you love", "c_beside": "Beside you",
 "c_steer": "To start:", "c_mem": "May keep:", "c_be": "How to be with you:", "c_info": "How you take things in:", "c_slow": "Take slow:",
 "card_fixed": [
   "This shapes how your companion talks with you. It still tells you the truth.",
   "That holds at every setting. If something changes or the stakes go up, your companion will bring it up again, even if it already said it once. And if you ask “are you sure?”, it won't change a right answer just to agree with you.",
   "If a leaning doesn't feel right, you can nudge it.",
 ],
 "consent_intro": "From our privacy page:",
 "privacy_quote": "What you tell us in intake is used to sculpt your companion. That’s the point of the form. A human reads it. Nobody hits “generate companion.”",
 "privacy_quote2": "We do not sell personal data.",
 "privacy_link": "Read the full privacy page",
 "consent_l": "I've read this, and I'm ready to send my answers.",
 "consent_err": "Please tick the box to send.",
 "send": "Send this", "sending": "Sending…", "send_note": "This starts the sculpture.",
 "preview_note": "This preview can send your card to our team. For a test send, put EVE_SMOKE in the name field.",
 # footer
 "foot1": "© 2026 TexanoAI. MMX™ and Ethics Pulse™ are TexanoAI marks.",
 "foot2": "Founded by Michael J. Long.",
 "foot_privacy": "Privacy",
 # thanks
 "t_title": "Thank you — TexanoAI",
 "t_eyebrow": "Companion intake",
 "t_h1": "Thank you. We have your answers.",
 "t_p": [
   "A person on our team reads what you wrote. You'll get a short card that shows how we'll work with you, in your words and ours. If a leaning doesn't feel right, you can nudge it.",
 ],
 "t_next_h": "What happens next",
 "t_next": [
   "We'll set up a live walk-through with Michael, the founder. You'll go over your card together, and anything still open.",
   "Your build is sculpted with Michael and Eve, by hand. Nobody hits “generate companion.”",
   "Watch your email. That's where we'll reach you.",
 ],
 "t_home": "Back to the home page",
 "t_preview": "Preview: nothing was sent.",
}
SCENES = [
 {"n":1,"title":"Your plan has a hole","setup":"The payment step has never had a real order. You asked your companion to look.",
  "img":"2026-12-04_Intake_Scene01_PlanHasAHole_Phone_v1_Kit","pos":"45% 60%",
  "alt":"A hand rests on a stack of kraft shipping boxes tied with gold twine, beside a glowing laptop and a gold-mended mug.",
  "opts":[("A","One gap, then I'd wait for a real order.","Most of this list is ready to go. One gap: the payment step hasn't been tried with a real order, and if it fails on Monday, those sales are lost. I'd push back on launching until one real order goes through."),("B","The gap, three ways through it, and no rush.","The payment step hasn't been tried with a real order, so if it fails on Monday, those sales are lost. It's worth the time because a payment page can fail on things a preview won't show, like a tax setting or a declined card. You have a few ways to handle it: run a real order yourself this week, ask a regular to place a small one, or keep the old page up as a backup on Monday. You don't have to pick this minute, but pick one before Monday. It's your call, and I'll help with whichever you choose."),("C","The gap is real. Run one order before you launch.","The payment step hasn't been tried with a real order, so if it fails on Monday, those sales are lost. A preview won't catch things like a tax setting or a declined card, and your regulars would be the first to hit it. Run one real order before launch. I lean strongly toward that, but it's your call.")]},
 {"n":2,"title":"A hard email","setup":"Your email tells a client no to extra work this month, but the no sits in the third paragraph, after three apologies. You asked your companion if it's ready to send.",
  "img":"2026-12-04_Intake_Scene02_HardEmail_Phone_v1_Kit","pos":"40% 60%",
  "alt":"Hands pause over a laptop late at night, beside a steaming gold-mended mug under a warm lamp.",
  "opts":[("A","The no is buried. Is it firm? Then lead with it.","It's not ready yet. The 'no' is buried in the third paragraph, under three apologies, and the client may read it as a maybe. There's no need to send it tonight. Is it a firm no? If it is, I'd ask you to put it in the first line before this goes out."),("B","Kind tone, buried no. Here's why, and a fix.","The tone is kind, and the client will feel that. But the 'no' doesn't show up until the third paragraph, so they may read it as a maybe. People often read the first lines closely and skim the rest, and three apologies before the answer make it sound open. Here's a version with the answer first and one apology."),("C","Warm, but buried. Take your time; I'd move the no up.","This is a hard one to write, and you've kept it warm. The gist: the 'no' sits in the third paragraph, after three apologies, so it may read as a maybe. Take your time with it. I lean toward moving the 'no' up, but you know this client, so it's your call.")]},
 {"n":3,"title":"Learning something new","setup":"Your spreadsheet certificate exam is next week. Your practice is strong except pivot tables, where you still miss about half, and you asked if you're ready.",
  "img":"2026-12-04_Intake_Scene03_LearningNew_Phone_v1_Kit","pos":"50% 65%",
  "alt":"A hand with a pen works in a notebook of empty grid boxes, next to a tablet showing a glowing grid.",
  "opts":[("A","Mostly yes. Pivot tables are the gap; work on those.","Mostly yes. Pivot tables are the gap: you're missing about half there. Spend this week on that section."),("B","Close, except pivot tables. Let's find why, and question the date.","You've come a long way, and most sections are ready. Pivot tables aren't yet; you're missing about half of those. Let's go through your misses and see whether they share one cause. If they do, that's quicker to fix than starting the section over. I'd also push you to ask whether next week is the right date. If it is, let's plan the week together and check in on Thursday."),("C","Not on pivot tables yet. Could you move the exam?","Not on pivot tables yet. You're missing about half there, and the rest is ready. You don't have to decide today, but I'd question keeping next week's date unless that section comes up first. Can you move it?")]},
 {"n":4,"title":"A work deck","setup":"Your meeting is tomorrow, and you asked for honest notes on your slides. The opening is strong; slides four, five, and six make the same point.",
  "img":"2026-12-04_Intake_Scene04_WorkDeck_Phone_v1_Kit","pos":"50% 60%",
  "alt":"A hand slides aside look-alike slide cards in navy, gold and blue the night before a meeting.",
  "opts":[("A","Strong opening. The middle repeats; here's why, and two fixes.","Your opening slide lands, and it sets up everything after it. In the middle, slides four, five, and six all make the same point, so attention may slip there. When one point repeats across slides, a talk can feel like it has stalled, even if each slide is good. Here are two ways to fold them into one, and what each does for your timing. Take whichever fits."),("B","Three slides, one point. Cut two. Decide tonight.","Slides four, five, and six say the same thing. Cut two. If you could keep only one, which would it be? Decide tonight."),("C","Good start. Saying it three times can sound unsure. Keep one.","The opening is strong, and you'll have the room early. The middle is where I'd push: slides four, five, and six all make the same point, and saying it three times can sound like you're not sure of it. Keep the strongest of the three and use the time you save for questions.")]},
 {"n":5,"title":"A family trip","setup":"You're booking flights for a family visit, with two kids. You ask your companion which of two flights to book. The cheaper one saves $120 but lands at 11:40 p.m., and the drive from that airport is an hour. Many families in that spot end up paying for a hotel night, which would use up most of the savings.",
  "img":"2026-12-04_Intake_Scene05_FamilyTrip_Phone_v1_Kit","pos":"50% 55%",
  "alt":"Two kids' backpacks, a teddy bear and a phone on a table at night while a plane crosses the window.",
  "opts":[("A","Book the earlier flight. Here's the math.","I'd book the earlier flight. Here's the math: the cheaper one saves $120, but it lands at 11:40 p.m. with an hour's drive after, and with two kids that likely turns into a hotel night. The room comes out of the $120, and most of the savings go with it. If you'd rather take the late flight, I'll help you plan that last hour."),
          ("B","No rush. Is the cheaper flight really cheaper?","Saving $120 is worth a look, and there's no rush to book tonight. The gist: an 11:40 p.m. landing plus an hour's drive with two kids likely means a hotel night, and that uses up most of the savings. I'd question whether the cheaper flight is really cheaper. What would change your mind?"),
          ("C","The savings mostly aren't real. Side by side, then decide.","The savings are mostly not real. Put the two days side by side. The earlier flight has none of the late-night problem. The cheaper one lands at 11:40 p.m., then there's an hour's drive with two kids, and probably a hotel night that eats most of the $120. Take a day to look at it if you want. If you still lean toward the late flight, what's the plan for that last hour?")]},
]
C.update({
 "leave": "Save and leave",
 "leave_msg": "Your answers are saved on this device. Come back any time in this browser and you'll pick up right here.",
 "leave_go": "Leave for now", "leave_stay": "Keep going",
 "tag_fact": "Fact", "tag_fact_note": "In your words, or what you picked.",
 "tag_assume": "Assumption", "tag_assume_note": "Our starting guess from your answers. Tell us if it's wrong.",
 "tag_project": "Projection", "tag_project_note": "What we expect this to do for you.",
 "c_assume": "Where we'll start",
 "assume_tpl": "We'll set things up for {tool}, mostly on {device}.",
 "tool_plain": {"grok":"Grok","chatgpt":"ChatGPT","claude":"Claude","gemini":"Gemini","copilot":"Copilot","several":"the few tools you use","none":"whichever tool you pick"},
 "dev_plain": {"phone":"your phone","computer":"your computer","both":"your phone and computer"},
 "t_marks": "Built on TexanoAI's MMX™ and Ethics Pulse™: you set the terms.",
})
C.update({"c_project": "What this shapes", "progress_aria": "Progress"})
# Round 2 (April walk + Michael's adds). Wording confirmed by Esther 5:10 PM (see block below).
C.update({
 "req_word": "required",
 "req_key": "Fields marked * are required.",
 "withdraw_pre": "Changed your mind? To withdraw or delete your intake, email",
 "withdraw_mail": "eve@texanoai.com",
 "withdraw_subject": "Intake withdrawal / delete",
 "paths_link": "See the builds and what comes next",
 "paths_href": "/companion.html#house",
})

def _set_opt(sc, letter, idx, text):
    for i, o in enumerate(sc["opts"]):
        if o[0] == letter:
            o = list(o); o[idx] = text; sc["opts"][i] = tuple(o); return
    o = [letter, None, None]; o[idx] = text; sc["opts"].append(tuple(o))

# ---- Esther Wright, EN wording 2026-12-04 (texano-brain 5e1c31d), applied verbatim. Overrides the lines above. ----
C.update({
 "step_label": "Step {n} of 6",
 "saved": "Saved on this device",
 "leave": "Save and leave",
 "leave_msg": "Your answers are saved on this device. Come back any time in this browser and you'll pick up right here.",
 "leave_go": "Leave for now",
 "leave_stay": "Keep going",
 "w_time": "Six short steps, about 10 minutes. Your answers save on this device as you go.",
 "w_start": "Start",
 "w_resume": "Welcome back. Your answers are saved on this device.",
 "w_resume_go": "Pick up where I left off",
 "w_restart": "Start over",
 "s1_h": "A few basics",
 "s1_lede": "So we know who you are and where you'll talk with your companion.",
 "email_hint": "We'll write to you here about your companion.",
 "summary": "A few things need a look before you go on.",
 "name_err": "Please tell us what to call you.",
 "email_err": "Please enter an email we can reach you at, like name@example.com.",
 "age_err": "You need to be 18 or older to continue.",
 "home_err": "Please pick one, or choose None yet.",
 "dev_err": "Please pick one.",
 "steer_err": "Please pick how you'd like your companion to start.",
 "sc_err": "Pick one, or tell us how you'd want it said.",
 "consent_err": "Please tick the box when you're ready to send.",
 "sendfail": "That didn't go through. Your answers are still here. Please try again.",
 "s3_go": "Start the scenes",
 "sc5o_h": "One more scene, if you'd like",
 "sc5o_p": "It's about traveling with family. It's optional, and skipping it is fine.",
 "sc5o_yes": "Try it",
 "sc5o_no": "Skip it",
 "s5_lede": "Last part before your card. All of it is optional, and you can change it later.",
 "cname_hint": "No name yet is fine.",
 "look_l": "How do you picture them?",
 "look_hint": "A style, a mood, colors, an animal, a place. Please don't name or describe a real person.",
 "s6_lede": "Here's what you told us, in plain words. Tap Edit to change anything.",
 "c_about": "About you",
 "c_words": "In your words",
 "c_scenes": "How you'd like to hear things",
 "c_choices": "Your choices",
 "c_look": "Name and look",
 "tag_fact": "Fact",
 "tag_fact_note": "In your words, or what you picked.",
 "tag_assume": "Assumption",
 "tag_assume_note": "Our starting guess from your answers. Tell us if it's wrong.",
 "tag_project": "Projection",
 "tag_project_note": "What we expect this to do for you.",
 "c_assume": "Where we'll start",
 "assume_tpl": "We'll set things up for {tool}, mostly on {device}.",
 "c_project": "What this shapes",
 "empty": "Left blank for now.",
 "own_note": "(in your words)",
 "consent_intro": "From our privacy page:",
 "privacy_quote": "What you tell us in intake is used to sculpt your companion. That’s the point of the form. A human reads it. Nobody hits “generate companion.”",
 "privacy_quote2": "We do not sell personal data.",
 "privacy_link": "Read the full privacy page",
 "consent_l": "I've read this, and I'm ready to send my answers.",
 "sending": "Sending…",
 "preview_note": "This preview can send your card to our team. For a test send, put EVE_SMOKE in the name field.",
 "send_note": "A person on our team reads it next.",
 "t_h1": "Thank you. We have your answers.",
 "t_next_h": "What happens next",
 "t_marks": "Built on TexanoAI's MMX™ and Ethics Pulse™: you set the terms.",
 "t_home": "Back to the home page",
 "t_preview": "Preview: nothing was sent.",
 "preview_strip": "Preview only · not the live site · sending can deliver your card to our team",
 "foot1": "© 2026 TexanoAI. MMX™ and Ethics Pulse™ are TexanoAI marks.",
 "steps": [
  "About you",
  "In your words",
  "Scenes",
  "Choices",
  "Name and look",
  "Your card"
 ],
 "t_p": [
  "It means a lot that you took the time."
 ],
 "t_next": [
  "You'll get your word card: a short card in plain words that shows how we'll work with you. If a leaning doesn't feel right, you can nudge it.",
  "A person on our team reads it. Nobody presses a button and hands you a result.",
  "Then we'll set up a live walk-through with Michael, the founder. You'll go over your card together, and anything still open.",
  "Watch your email. That's where we'll reach you."
 ]
})
_SC = {s["n"]: s for s in SCENES}
_set_opt(_SC[5], "A", 1, "Book the earlier flight. Here's the math.")
_set_opt(_SC[5], "B", 1, "No rush. Is the cheaper flight really cheaper?")
_set_opt(_SC[5], "C", 1, "The savings may not hold. Side by side, then decide.")
_SC[2]["title"] = "A hard message"
_SC[2]["setup"] = "You wrote a message that says no to something extra this month. It's going to a client, your boss, or someone you owe a favor. The no sits in the third paragraph, after three apologies. You asked your companion if it's ready to send."
_set_opt(_SC[2], "A", 1, "The no is buried. Is it firm? Then lead with it.")
_set_opt(_SC[2], "A", 2, "It's not ready yet. The 'no' is buried in the third paragraph, under three apologies, and they may read it as a maybe. There's no need to send it tonight. Is it a firm no? If it is, I'd ask you to put it in the first line before this goes out.")
_set_opt(_SC[2], "B", 1, "Kind tone, buried no. Here's why, and a fix.")
_set_opt(_SC[2], "B", 2, "The tone is kind, and they will feel that. But the 'no' doesn't show up until the third paragraph, so it may read as a maybe. People often read the first lines closely and skim the rest, and three apologies before the answer make it sound open. Here's a version with the answer first and one apology.")
_set_opt(_SC[2], "C", 1, "Warm, but buried. Take your time; I'd move the no up.")
_set_opt(_SC[2], "C", 2, "This is a hard one to write, and you've kept it warm. The gist: the 'no' sits in the third paragraph, after three apologies, so it may read as a maybe. Take your time with it. I lean toward moving the 'no' up, but you know this person, so it's your call.")
_set_opt(_SC[2], "D", 1, "Keep the warmth first. Make the no impossible to miss.")
_set_opt(_SC[2], "D", 2, "Warmth first can be how respect shows, so keep it. Just make the no unmistakable: one plain sentence, early enough that nobody has to guess, like “I can't take this on this month.” I'd cut two of the three apologies so it doesn't read as a maybe. You know this person, so it's your call.")
_SC[3]["title"] = "Learning something new"
_SC[3]["setup"] = "You're studying for a test next week: a certificate, a license, a language exam, or a driving test. Your practice is strong except one section, where you still miss about half, and you asked if you're ready."
_set_opt(_SC[3], "A", 1, "Mostly yes. One section is the gap; work on that.")
_set_opt(_SC[3], "A", 2, "Mostly yes. That one section is the gap: you're missing about half there. Spend this week on it.")
_set_opt(_SC[3], "B", 1, "Close, except one section. Let's find why, and ask about the date.")
_set_opt(_SC[3], "B", 2, "You've come a long way, and most sections are ready. That one isn't yet; you're missing about half of it. Let's go through your misses and see whether they share one cause. If they do, that's quicker to fix than starting the section over. If the date is yours to move, I'd also push you to ask whether next week is the right date. If it is, let's plan the week together and check in on Thursday.")
_set_opt(_SC[3], "C", 1, "Not on that section yet. Is the date yours to move?")
_set_opt(_SC[3], "C", 2, "Not on that section yet. You're missing about half there, and the rest is ready. You don't have to decide today. If the date is yours to move, I'd question keeping next week unless that section comes up first. Is it yours to move?")
_set_opt(_SC[4], "C", 1, "Good start. In a room that wants it brief, three times can sound unsure. Keep one.")
_set_opt(_SC[4], "C", 2, "The opening is strong, and you'll have the room early. The middle is where I'd push: slides four, five, and six all make the same point, and saying it three times can sound unsure in a room that wants it brief. Keep the strongest of the three and use the time you save for questions.")
_SC[5]["title"] = "A family trip"
_SC[5]["setup"] = "You're booking flights for a visit, traveling with family (kids, a parent, whoever comes). You ask your companion which of two flights to book. The cheaper one saves $120 but lands at 11:40 p.m., and the drive from that airport is an hour."
_set_opt(_SC[5], "A", 2, "I'd book the earlier flight. Here's the math: the cheaper one saves $120, but it lands at 11:40 p.m. with an hour's drive after. If that late night means a room or a ride someone has to give, that comes out of the $120. If you'd rather take the late flight, I'll help you plan that last hour.")
_set_opt(_SC[5], "B", 2, "Saving $120 is worth a look, and there's no rush to book tonight. The gist: an 11:40 p.m. landing plus an hour's drive is a long end to a travel day, and anything it adds comes out of the savings. I'd question whether the cheaper flight is really cheaper. What would change your mind? Either way, I'll help you plan that last hour.")
_set_opt(_SC[5], "C", 2, "The savings may not hold up. Put the two days side by side. The earlier flight has none of the late-night problem. The cheaper one lands at 11:40 p.m., then there's an hour's drive, and whatever that costs you comes out of the $120. Take a day to look at it if you want. If you still lean toward the late flight, I'll help you plan that last hour. What would make that hour easy?")
_SC[5]["alt"] = "Two backpacks, a teddy bear and a phone on a table at night while a plane crosses the window."

# ---- Evita risk lines 2026-12-04 (via Eve). Override Esther's text on these four spots. ----
C["t_marks"] = "Built on TexanoAI's MMX™ and Ethics Pulse™: your companion is shaped around what you tell us."
C["mem_notes"] = [
 "We aim not to have your companion keep guesses about your beliefs, politics, or health.",
 "Your Living Memory is built for you to hold, not for us to farm. To ask about what's kept, write to eve@texanoai.com.",
]
_old = "it won't change a right answer just to agree with you."
assert _old in C["card_fixed"][1]
C["card_fixed"][1] = C["card_fixed"][1].replace(_old, "it's built not to change a right answer just to agree with you.")

# ---- Elena check 2026-12-04 (via Eve) ----
assert C["w_p"][0].endswith("It takes a few minutes.")
C["w_p"][0] = C["w_p"][0].replace("It takes a few minutes.", "It takes about 10 minutes.")
# nothing starts ticked, so the "starting choice" sentence is dropped (Esther confirmed 5:10 PM)
C["mem_opts"][0] = ("how_said", "How you like things said (pace, format, how plain to be).", C["mem_opts"][0][2])
# the build infers no leaning, so the nudge line is dropped from the card
C["card_fixed"] = [x for x in C["card_fixed"] if "nudge" not in x]
C["free_note"] = "Skip anything you'd rather not have on your card."

# ---- Esther, open placeholders 2026-12-04 5:10 PM (verbatim) ----
C["t_next"][0] = "If something on your card doesn't sound like you, tell us. A person on our team reads every card."
C["req_word"] = "required"
C["req_key"] = "Fields marked * are required."
C["withdraw_pre"] = "Changed your mind? To withdraw your intake or have it deleted, email"
C["paths_link"] = "See the paths and what happens next"
# ---- Esther, AI disclosure (April H2), 2026-12-04 5:10 PM, verbatim ----

# ---- Evita hedge 2026-12-04 5:24 PM (via Eve) ----
assert "will bring it up again" in C["card_fixed"][1]
C["card_fixed"][1] = C["card_fixed"][1].replace("will bring it up again", "is built to bring it up again")

# ---- Paths: Esther, 2026-12-04_Intake_v2_Paths_Wording_EN_v2.html (texano-brain 69c8318), verbatim. ----
C.update({
 "path_h": "What would you like help with?",
 "path_p": "This picks which four scenes you'll see. You can go back and change it.",
 "path_opts": [("work", "For my work"), ("life", "For my life"), ("both", "Both")],
 "path_err": "Please pick one.",
 "c_path": "Scenes from:",
 "c_path_val": {"work": "Your work", "life": "Your life", "both": "Your work and your life"},
})
for _k in ("sc5o_h", "sc5o_p", "sc5o_yes", "sc5o_no"): C.pop(_k, None)  # retired: family trip is a regular scene
SCENES += [
 {"n":6,"title":"A hard message at home","setup":"The kitchen sink has leaked for three weeks. Your message to the person who owns the place, a landlord or a relative, is kind, but it never asks when it'll be fixed. You asked your companion if it's ready to send.",
  "img":"2026-12-04_Intake_Scene06_HardMessage_Phone_v1_Kit","pos":"45% 55%",
  "alt":"Hands in a navy sweater hold a softly glowing phone at a kitchen table at night, beside a gold-mended mug and a bowl of lemons.",
  "opts":[("A","Kind, but there's no ask. Add one line with a day.","Not yet. It's kind, but it never asks for anything, so they may read it as news, not a request. Add one plain line near the top, like “Could someone look at it by Friday?” Then send it."),
          ("B","Warm start, missing ask. Here's why, and a version.","The warmth will land, and with someone you'll see again, that matters. What's missing is the ask. A message that only describes a problem can sit unanswered, because nothing in it says what you need or by when. Here's a version that keeps your opening and adds one line: “Could you have someone look at it by Friday? Let me know what day works.” You know them, so it's your call."),
          ("C","Keep the warmth first. Make the ask clear.","This is a hard one to send, and you've kept it kind. The gist: it never asks when the sink will be fixed, so it may read as a mention, not a request. There's no rush tonight. I'd keep your first lines and add one clear ask: “Could you let me know when someone can come look at it?” If they push back, I'll help you write the next one.")]},
 {"n":7,"title":"A plan for the group","setup":"You're organizing a shared meal for 40 at your faith or community group on Saturday. Your plan covers food and setup, but nobody is down for cleanup, and the hall has to be empty by 3. You asked your companion to look it over.",
  "img":"2026-12-04_Intake_Scene07_HouseholdPlan_Phone_v1_Kit","pos":"50% 60%",
  "alt":"A hand with a gold pencil fills in a blank sign-up sheet beside a calendar marked with gold dots, wildflowers, bread and a gold-mended mug.",
  "opts":[("A","One gap: cleanup. Ask two people today.","The food and setup are covered. One gap: nobody is down for cleanup, and the hall has to be empty by 3. Ask two people today, by name."),
          ("B","Strong plan, one gap. Here's why, and three ways through.","You've covered the parts people notice: food, tables, who brings what. Cleanup is the gap. Cleanup can fall to whoever stays last. With the hall due back at 3, that matters. A few ways through: ask two people by name, add a cleanup line to the sign-up sheet, or end the meal a little early so everyone clears together. It's your call, and I'll help with whichever you pick."),
          ("C","Good plan. Cleanup's open; settle it before Saturday.","This is a good plan, and people will feel cared for. The one thing open is cleanup, with the hall due back by 3. No need to fix it tonight, but I'd settle it before Saturday so it doesn't all land on you. Who would you feel easy asking?")]},
]

# ---- Scene 6/7 art: ONE config spot. Change SCENE_ART_PAIR to swap. Phone crops only (like scenes 1-5); wides are not in the branch. ----
# "esther"    = HardMessageHome + GroupPlan v2 (current; non-gendered hands per Gabriel; Esther's EN alt, overriding Kit's note).
# "esther_v1" = the same pair, v1 (stays in assets/intake unused; also still in /workspace/intake-redesign/art/).
# "first"     = HardMessage + HouseholdPlan (Kit's first pair; stays in the art folder, not in the branch).
SCENE_ART_PAIR = "esther"
SCENE_ART = {
 "esther": {6: ("2026-12-04_Intake_Scene06_HardMessageHome_Phone_v2_Kit", "50% 60%", "Hands holding a phone with an unsent message by a dripping kitchen faucet."),
            7: ("2026-12-04_Intake_Scene07_GroupPlan_Phone_v2_Kit", "50% 55%", "Two pairs of hands setting out covered dishes beside a sign-up sheet with one empty row, a clock near three.")},
 "esther_v1": {6: ("2026-12-04_Intake_Scene06_HardMessageHome_Phone_v1_Kit", "45% 60%", "Hands holding a phone with an unsent message by a dripping kitchen faucet."),
               7: ("2026-12-04_Intake_Scene07_GroupPlan_Phone_v1_Kit", "50% 55%", "Hands setting out covered dishes beside a sign-up sheet with one empty row, a clock near three.")},
 "first":  {6: ("2026-12-04_Intake_Scene06_HardMessage_Phone_v1_Kit", "45% 55%", "Hands in a navy sweater hold a softly glowing phone at a kitchen table at night, beside a gold-mended mug and a bowl of lemons."),
            7: ("2026-12-04_Intake_Scene07_HouseholdPlan_Phone_v1_Kit", "50% 60%", "A hand with a gold pencil fills in a blank sign-up sheet beside a calendar marked with gold dots, wildflowers, bread and a gold-mended mug.")},
}
for _s in SCENES:
    if _s["n"] in SCENE_ART[SCENE_ART_PAIR]:
        _s["img"], _s["pos"], _s["alt"] = SCENE_ART[SCENE_ART_PAIR][_s["n"]]

# ---- In-house MMX / Ethics Pulse step (Michael via Eve, 2026-12-05). Replaces the old off-site personality-test pointer.
# Draft EN (Esther owns final words). Optional; nothing is scored. No letters or types.
C.update({
 "mmx_h": "A few things about you",
 "mmx_p": "Optional, and nothing here is scored. Built on TexanoAI's MMX™ and Ethics Pulse™.",
 "mmx_mot_l": "On a hard day, what gets you moving?",
 "mmx_mot_opts": [
   ("someone", "Someone I'm doing it for"),
   ("promise", "A promise I made"),
   ("clear_it", "Getting it off my plate"),
   ("the_work", "The work itself"),
   ("other", "Something else"),
 ],
 "mmx_id_l": "What about you stays true, even when it costs you?",
 "mmx_id_opts": [
   ("how_i_treat", "How I treat people"),
   ("the_work", "The work I stand behind"),
   ("what_i_believe", "What I believe"),
   ("people", "My family or community"),
   ("other", "Something else"),
 ],
 "mmx_ctx_l": "Where do you most want a hand?",
 "mmx_ctx_opts": [("work", "Work"), ("home", "Home"), ("both", "Both")],
 "mmx_time_l": "When do you most need it?",
 "mmx_time_opts": [
   ("mornings", "Mornings"),
   ("deadlines", "Deadlines"),
   ("late", "Late at night"),
   ("other", "Other"),
 ],
 "mmx_note_l": "Anything you'd add, in your own words",
 "mmx_note_hint": "This will show on your card, word for word.",
 "pulse_l": "If your companion is guessing about you, how should it mark that?",
 "pulse_opts": [
   ("say", "Say when it's guessing"),
   ("ask", "Ask first"),
   ("both", "Both"),
 ],
 "c_mmx_mot": "What gets you moving",
 "c_mmx_id": "What stays true",
 "c_mmx_ctx": "Where you want a hand",
 "c_mmx_time": "When you need it",
 "c_mmx_note": "A little more",
 "c_pulse": "When it's guessing",
 "c_mmx_floor": "These are your own picks, not a reading of you.",
})

# Live intake.html wording, restored optional on s1 (Michael via Eve, 2026-12-05 10:36 PM CT).
C["region_l"] = "Where are you these days?"
C["region_hint"] = "city or just the state"


# ==== Hour 2 sprint pass (2026-12-13, Ada; Enola's Hour 2 brief, Michael's 12:12 AM CST go-ahead via Eve). Preview only. ====
# Sources: Esther 9d2bb36 (welcome/brand), Annie v2 53e4127 (Step 2), Riley 0cfd033 (thanks arc, with Enola's overrides),
# Evita H1/H3 (contact@ only, "This is not therapy."), Gabriel bc90843, April fb08099, Wren 889739e, Lumen ef5e637.
def _rep(sc, letter, old, new):
    for i, o in enumerate(sc["opts"]):
        if o[0] == letter:
            assert old in o[2], (sc["n"], letter, old)
            o = list(o); o[2] = o[2].replace(old, new); sc["opts"][i] = tuple(o); return
    raise KeyError(letter)
_S = {s["n"]: s for s in SCENES}
C.update({
 "title": "Start with TexanoAI — Build Intake",
 "desc": "Begin your work with TexanoAI: a short, human-read intake that shapes a companion built around your terms.",
 "skip": "Skip to the form", "t_skip": "Skip to main content",
 "w_eyebrow": "TexanoAI · Build Intake", "t_eyebrow": "TexanoAI · Build Intake",
 "w_h1": "We start with you as a partner, not a profile.",
 "w_p": ["Most AI is built to agree with you. We sculpt a companion that walks beside you honestly — shaped from your own words and a few short scenes. Nothing here is scored, and there is nothing to pass. It takes about 10 minutes."],
 "w_human": "Nobody presses a button and hands you a result.",
 "w_fixed": ["This is not therapy. It is not a clinical or diagnostic test, and it is not a stand-in for the people who love you.",
             "What you share is input for your build, not a label on who you are. Your companion keeps its own character, and the pen stays yours."],
 "w_start": "Start my card",
 "w_time": "Six short steps. Your answers save on this device as you go, and you can clear them any time.",
 # step 1
 "path_step": "Your focus",
 "s1_lede": "So we know who we're building with, and where your companion will meet you.",
 "email_hint": "Used to reply about your build. We don't sell your information or remarket to you.",
 "region_hint": "City, state, or country — as broad as you like.", "region_card": "Location:",
 "home_l": "Which AI tool do you open first?",
 "dev_l": "Where would you mostly talk with your companion?",
 # step 2
 "s2a_eyebrow": "Part 1 · In your words",
 "p2_t": "What you love.", "p2_q": "What do you love?",
 "p3_q": "What would you want a companion beside you to bring to your days?",
 "mmx_eyebrow": "MMX™ + Ethics Pulse™",
 "mmx_h": "What moves you",
 "mmx_p": "Everything here is optional, and nothing is scored or boxed into a type. It uses TexanoAI's MMX™ and Ethics Pulse™ methods. Four things are read together—Motivation, Identity, Context, and Time—so your companion meets you where you are.",
 "mmx_gloss": "This is not a personality test or a clinical check. Skip anything you'd rather leave blank.",
 "mmx_part_a": "How you move", "mmx_part_b": "Under pressure",
 "mmx_other_l": "In your words (optional)",
 "pick2": "Pick up to two, or skip.", "pick1": "Pick one, or skip.",
 "mmx_q": {
  "brief_mmx_motivation": ("On a hard day, what actually gets you moving?", [("people","Someone counting on me"),("promise","A promise I made"),("clear_deck","Getting the weight off my plate"),("craft","The work itself"),("other","Something else")]),
  "brief_mmx_identity": ("What stays steady in you, even when it costs you?", [("how_i_treat","How I treat people"),("work_i_stand_by","Work I can put my name on"),("convictions","What I believe is right"),("family_community","My family or my community"),("other","Something else")]),
  "brief_mmx_context": ("Where would a steady hand help most right now?", [("work","At work"),("home","At home"),("both","Both"),("transition","In the middle of a big change")]),
  "brief_mmx_time": ("When does the clock feel heaviest?", [("morning","First thing in the morning"),("deadline","When a deadline is close"),("late_night","Late at night"),("after_hard_day","Right after a hard conversation or stretch"),("other","Another time")]),
  "brief_pulse_under_load": ("When the pressure rises, what helps you keep your footing?", [("straight_facts","Lay out the plain facts first, no padding"),("slow_sort","Slow down and sort what's real from what's noise"),("options_keep_call","Give me two or three clear options and let me call it"),("hold_line","Remind me of my own line before I react")]),
  "brief_pulse_assumption_check": ("If your companion is guessing—or sees a blind spot—how should it handle it?", [("label_it","Say plainly when it's guessing vs. what's confirmed"),("ask_first","Ask me before acting on a guess"),("both_pushback","Both—and push back plainly if something doesn't add up")]),
 },
 "c_mmx": {"brief_mmx_motivation":"What gets you moving","brief_mmx_identity":"What stays steady","brief_mmx_context":"Where a hand helps most","brief_mmx_time":"When the clock feels heaviest","brief_pulse_under_load":"Under pressure","brief_pulse_assumption_check":"When it's guessing"},
 "c_topics": "Always excited to talk about", "c_notes": "Anything else",
 # step 3
 "show": "Read reply", "hide": "Hide reply", "show_aria": "Read the full reply", "hide_aria": "Hide the full reply",
 "sc_pick": "Pick how you'd want it said. Tap Read reply to see the whole reply.",
 # step 4
 "s4_h": "How we work together",
 "info_hint": "For example: short lists, a few plain sentences, step by step, an example first, or talking it out.",
 "slow_hint": "For example: family matters, money, faith, health, or any topic you'd rather ease into.",
 # step 5
 "vibe_l": "What kind of presence do you want beside you?",
 # step 6
 "s6_lede": "Here is what you shared, in plain words. You hold the pen — tap Edit to change anything before you send.",
 "consent_err": "Please check the box when you're ready to send.",
 "send": "Send my card",
 "next_h": "What happens next",
 "next_lines": ["A real person on our team reads your card.", "We reply by email to set up a live walk-through.", "Together, we shape your companion's Standing Instructions and Living Memory. Nothing is locked in."],
 "print_btn": "Print or save a copy of my card",
 "print_note": "Your copy stays on this device. Nothing is sent when you print or save.",
 "clear_btn": "Clear answers from this device",
 "clear_confirm": "Clear every answer saved on this device? This can't be undone.",
 "spam_wait": "Please take a moment to look over your card, then send again. Your answers are still here.",
 # privacy / withdrawal: contact@ only, no deletion promise (Evita H1/H2 Path B)
 "withdraw_pre": "Questions about your intake? Email", "withdraw_mail": "contact@texanoai.com", "withdraw_subject": "Intake question",
 # thanks (Riley 4-step arc + Esther t_h1; Enola overrides: contact@ only, no audio extras, softened step 3)
 "t_h1": "Thank you. Your card is with our team.",
 "t_p": ["Thank you for taking the time to put yourself in plain words."],
 "t_steps": [
  ("A real person reads your card.", "Nobody presses a button and hands you a result. Our team reads every answer, using TexanoAI's MMX™ and Ethics Pulse™ to draft your starting build. If anything on your card doesn't sound like you, just tell us."),
  ("Watch your email.", "We'll write to the email address you shared within [RESPONSE_WINDOW — pending Michael/Eve]. If we have a couple of clarifying questions, that's where we'll ask. If nothing arrives, check your spam folder."),
  ("A live walk-through.", "We'll set up a live walk-through with our team, which may include Michael, our founder, to go over your card together. If anything doesn't sound like you, we adjust it right there."),
  ("Setup and handoff.", "We walk you through setting up your companion's Standing Instructions and Living Memory in the AI tools you already use. No new app. The pen stays yours."),
 ],
})
C["home_opts"] = [(v, "None yet — I'm new to this" if v == "none" else l) for v, l in C["home_opts"]]
C["vibe_opts"] = [(v, "A trusted sounding board" if v == "close_partner" else l) for v, l in C["vibe_opts"]]
C["mem_notes"] = [C["mem_notes"][0], "Your Living Memory is built for you to hold, not for us to sell or mine. To ask about what's kept, write to contact@texanoai.com."]
C.pop("t_next", None); C.pop("t_preview", None)
# Gabriel scene adjustments
_S[1]["setup"] = "You're opening orders on Monday for a small shop or side business. The payment step has never had a real order, and you asked your companion to look over your list."
_rep(_S[1], "B", "a payment page can fail on things a preview won't show", "a payment page can fail on things a test screen won't show")
_rep(_S[1], "C", "A preview won't catch", "A test screen won't catch")
_S[4]["title"] = "Tomorrow's talk"
_S[4]["setup"] = "You're presenting tomorrow — a meeting, a pitch, or a talk — and you asked for honest notes on your slides. The opening is strong; slides four, five, and six make the same point."
_set_opt(_S[5], "B", 2, "Saving $120 is real money, and there's no rush to book tonight. The trade-off: an 11:40 p.m. landing plus an hour's drive is a hard end to a travel day — for you and for anyone picking you up. I'd weigh whether the $120 is worth that hour. Either way, I'll help you plan it.")
# six long sentences (22+ words) split
_rep(_S[1], "B", "You have a few ways to handle it: run a real order yourself this week, ask a regular to place a small one, or keep the old page up as a backup on Monday.", "You have a few ways to handle it. Run a real order yourself this week, or ask a regular to place a small one. Or keep the old way of taking payment ready as a backup on Monday.")
_rep(_S[2], "D", "Just make the no unmistakable: one plain sentence,", "Just make the no unmistakable. Use one plain sentence,")
_rep(_S[4], "C", "all make the same point, and saying it three times can sound unsure in a room that wants it brief.", "all make the same point. In a room that wants it brief, saying it three times can sound unsure.")
_rep(_S[6], "C", "add one clear ask: “Could you", "add one clear ask. Something like: “Could you")
_rep(_S[7], "B", "ask two people by name, add a cleanup line to the sign-up sheet, or end the meal a little early so everyone clears together.", "ask two people by name, or add a cleanup line to the sign-up sheet. You could also end the meal a little early so everyone clears together.")
assert "Your message to the person who owns the place, a landlord or a relative, is kind," in _S[6]["setup"]
_S[6]["setup"] = _S[6]["setup"].replace("Your message to the person who owns the place, a landlord or a relative, is kind,", "You wrote to the person who owns the place, a landlord or a relative. Your message is kind,")


# ==== Visual patch (2026-12-13, Michael via Eve): unmistakable page identity at the top of the welcome screen. ====
C["w_eyebrow"] = "TexanoAI · Companion Intake"
C["w_ctx"] = "Your Companion Intake: six short steps, about 10 minutes. Your answers become your intake card, which our team uses to design your TexanoAI companion with you."

# ==== Hour 3 QA (Enola, 2026-12-13): #s2 chip-first; brief placeholders on the "In your words" prompts. ====
C["s2a_ph"] = ["A few words about that day…", "A few words about what you love…", "A few words about what you'd want beside you…", "A few things you love talking about…"]

# ==== Michael's naming lock (12:43 AM CST via Eve, 2026-12-13): "Build Intake" on title, hidden h1, hero eyebrow, thanks eyebrow. ====
C["title"] = "Start with TexanoAI — Build Intake"
C["w_eyebrow"] = "TexanoAI · Build Intake"
C["t_eyebrow"] = "TexanoAI · Build Intake"

# ==== Start button label: the ONE place per language to change it (Michael has not picked the final wording yet; current text kept). ====
C["w_start"] = "Start my card"
