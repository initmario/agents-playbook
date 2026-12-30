#!/usr/bin/env python3
"""Generate index.html and fail if a quoted prompt is missing from its source."""

from __future__ import annotations

import html
from pathlib import Path

from principles import section_html
import workshop as w
from illustrations import hero
from challenges import pieces
from workshop import REFS

from sources import source as src, must_contain, sources_html

ROOT = Path(__file__).resolve().parent


def prompt_block(quote: str, source: dict, label: str = "Prompt") -> str:
    must_contain(source, quote)
    escaped = html.escape(quote).replace(" \n", "&#32;\n")
    return (
        f'<details class="original"><summary>Ver original · {html.escape(label)}</summary>'
        f'<div class="prompt"><div class="prompt-bar"><span>@{source["handle"]} · {source["date"]}</span>'
        '<button class="copy" type="button" data-copy>Copiar cita</button></div>'
        f'<pre data-source="{source["status"]}">{escaped}</pre></div></details>'
    )


def card(title: str, body: str, items: list[dict], number: str | None = None) -> str:
    prefix = f'<span class="num">{html.escape(number)}</span>' if number else ""
    return (
        '<article class="card">'
        f"<h3>{prefix}{title}</h3>"
        f"{body}"
        f"{sources_html(items)}"
        "</article>"
    )


# Sources used on the page
S = {
    "verify": src("poteto", "2026-08-31-2094457600259842065.md", "2094457600259842065"),
    "audit": src("poteto", "2026-12-03-2128593148456898836.md", "2128595523787431957"),
    "correct": src("poteto", "2026-08-16-2089067865098113024.md", "2089067865098113024"),
    "voice": src("poteto", "2026-09-28-2104744961904394699.md", "2104745542828122358"),
    "restate": src("poteto", "2026-09-28-2104744961904394699.md", "2104744961904394699"),
    "verifiable": src("mattpocockuk", "2026-11-05-2118313863917564136.md", "2118313863917564136"),
    "goals": src("poteto", "2026-12-28-2137630422595231887.md", "2137630422595231887"),
    "proto": src("poteto", "2026-09-09-2097732320606507506.md", "2097732320606507506"),
    "botgoal": src("poteto", "2026-11-18-2123159537016533493.md", "2123159537016533493"),
    "retro": src("mattpocockuk", "2026-10-02-2105951409887949107.md", "2105951409887949107"),
    "t3remote": src("theo", "2026-09-25-2103704797237096741.md", "2103710437951131865"),
    "plan": src("mattpocockuk", "2026-10-08-2108216899439894574.md", "2108216899439894574"),
    "empirical": src("poteto", "2026-11-29-2127183911050690606.md", "2127183911050690606"),
    "loop": src("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276"),
    "rstack": src("Rasmic", "2026-11-24-2125404841325293892.md", "2125404841325293892"),
    "formal": src("poteto", "2026-11-08-2119521036660314339.md", "2119521036660314339"),
    "shift": src("poteto", "2026-12-20-2134680206749352047.md", "2134680206749352047"),
    "feedback": src("poteto", "2026-10-16-2111133080526495985.md", "2111133080526495985"),
    "comments": src("mattpocockuk", "2026-11-20-2123798388227403983.md", "2123798388227403983"),
    "agentsmd": src("mattpocockuk", "2026-10-06-2107433940638457866.md", "2107433940638457866"),
    "taxonomy": src("mattpocockuk", "2026-09-24-2103038241578397823.md", "2103108890787299645"),
    "home": src("mattpocockuk", "2026-11-10-2120260969750540327.md", "2120260969750540327"),
    "tokens": src("mattpocockuk", "2026-10-18-2111708560715292675.md", "2111708560715292675"),
    "prretro": src("mattpocockuk", "2026-10-05-2107077843859513769.md", "2107077843859513769"),
    "shallow": src("mattpocockuk", "2026-10-01-2105563604384915639.md", "2105563604384915639"),
    "wait": src("mattpocockuk", "2026-10-08-2108175792945676313.md", "2108175792945676313"),
    "compact": src("theo", "2026-09-17-2100762304862384257.md", "2100762304862384257"),
    "ste": src("mattpocockuk", "2026-08-07-2085681281795232026.md", "2085681281795232026"),
    "astra": src("theo", "2026-09-04-2095966874010046621.md", "2095966874010046621"),
    "prompts": src("theo", "2026-12-24-2136193752117252340.md", "2136193754206015597"),
    "delusion": src("poteto", "2026-11-28-2126754224843473374.md", "2126754224843473374"),
    "door": src("mattpocockuk", "2026-10-26-2114749427889979405.md", "2114749427889979405"),
    "mcp": src("theo", "2026-12-29-2137803098911539676.md", "2137803098911539676"),
    "delegate": src("theo", "2026-11-09-2119994608516276256.md", "2119994608516276256"),
    "webhook": src("theo", "2026-12-24-2136175494228033739.md", "2136175494228033739"),
    "triage": src("theo", "2026-12-29-2138052724508012592.md", "2138052724508012592"),
    "hw": src("Rasmic", "2026-12-27-2137410238957400519.md", "2137410238957400519"),
    "swarm": src("Rasmic", "2026-12-12-2131750815505285161.md", "2131750815505285161"),
    "setup": src("Rasmic", "2026-12-02-2128276510863757348.md", "2128276510863757348"),
    "gemini": src("theo", "2026-11-22-2124665075638411641.md", "2124665075638411641"),
    "loopbot": src("poteto", "2026-10-06-2107510472601985336.md", "2107510472601985336"),
    "bots": src("poteto", "2026-10-31-2116576229319233596.md", "2116576229319233596"),
    "vector": src("mattpocockuk", "2026-11-20-2123810087361810663.md", "2123810087361810663"),
    "release": src("poteto", "2026-10-06-2107527180263829827.md", "2107527180263829827"),
    "design": src("Rasmic", "2026-12-06-2129614689327816756.md", "2129614689327816756"),
    "boris_verify": src("bcherny", "2026-12-23-2135821781680509089.md", "2135821789733499201"),
    "boris_routines": src("bcherny", "2026-12-23-2135821781680509089.md", "2135821792099041602"),
    "boris_flaky": src("bcherny", "2026-12-23-2135821781680509089.md", "2135821793848156191"),
    "boris_docs": src("bcherny", "2026-12-23-2135821781680509089.md", "2135821797371326959"),
    "boris_review": src("bcherny", "2026-12-23-2135821781680509089.md", "2135821799330050445"),
    "boris_goals": src("bcherny", "2026-12-23-2135821781680509089.md", "2135821801209184764"),
    "boris_claude": src("bcherny", "2026-12-23-2135821781680509089.md", "2135852965693190250"),
    "boris_edge": src("bcherny", "2026-12-23-2135821781680509089.md", "2135853371508814317"),
    "boris_ci": src("bcherny", "2026-12-25-2136639215517786301.md", "2136639215517786301"),
    "boris_fuzz": src("bcherny", "2026-08-13-2088014489438621990.md", "2088022665017901167"),
    "boris_prompt": src("bcherny", "2026-10-06-2107565388250874193.md", "2107565388250874193"),
    "boris_adversarial": src("bcherny", "2026-08-11-2087284684103537011.md", "2087284684103537011"),
    "boris_lean": src("bcherny", "2026-09-22-2102543349102338309.md", "2102898067133595992"),
    "boris_style": src("bcherny", "2026-08-23-2091589586405429638.md", "2091589586405429638"),
    "boris_tag": src("bcherny", "2026-09-25-2103538666597691552.md", "2103538666597691552"),
    "dex_show": src("dexhorthy", "2026-10-06-2107557043565666502.md", "2107557043565666502"),
    "dex_showuse": src("dexhorthy", "2026-08-12-2087569590268391897.md", "2087569590268391897"),
    "dex_grill": src("dexhorthy", "2026-11-17-2122805408230429095.md", "2122805408230429095"),
    "dex_resume": src("dexhorthy", "2026-10-05-2107211004132368843.md", "2107211004132368843"),
    "dex_tokens": src("dexhorthy", "2026-11-22-2124624191563698426.md", "2124624191563698426"),
    "dex_fields": src("dexhorthy", "2026-11-22-2124624191563698426.md", "2124626368499794190"),
    "dex_plan": src("dexhorthy", "2026-12-06-2129689840921006381.md", "2129689840921006381"),
    "dex_visual": src("dexhorthy", "2026-09-17-2100558413314859118.md", "2100558413314859118"),
    "dex_rpi": src("dexhorthy", "2026-11-30-2127507969290195366.md", "2127507969290195366"),
    "dex_factory": src("dexhorthy", "2026-12-07-2130044688296214741.md", "2130044688296214741"),
    "dex_hooks": src("dexhorthy", "2026-10-25-2114408588991222156.md", "2114408588991222156"),
    "dex_ablate": src("dexhorthy", "2026-10-25-2114411775550693527.md", "2114411775550693527"),
    "dex_own": src("dexhorthy", "2026-11-27-2126446998543118515.md", "2126446998543118515"),
    "dex_states": src("dexhorthy", "2026-12-17-2133608171038216453.md", "2133608171038216453"),
    "dex_focus": src("dexhorthy", "2026-10-01-2105698983142449180.md", "2105698983142449180"),
    "dex_loops": src("dexhorthy", "2026-07-29-2082615161819717857.md", "2082615161819717857"),
    "dex_measure": src("dexhorthy", "2026-10-23-2113777513675801074.md", "2113777513675801074"),
    "dex_skills": src("dexhorthy", "2026-10-24-2114117782111752262.md", "2114118885750521875"),
    "dex_props": src("dexhorthy", "2026-12-20-2134725522223509833.md", "2134725522223509833"),
    "dex_effort": src("dexhorthy", "2026-10-27-2115115507183685850.md", "2115115507183685850"),
}

Q = {
    "create": "/create-verification-skill",
    "maintain": "/maintain-verification-skill",
    "audit": """Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window.

1. Inventory: list every doc, rule, and skill file, its byte size, and classify each claim into:
   - Restates code or types (delete)
   - Mechanically enforceable (convert into a linter, compiler check, typed API, or test, then delete the prose)
   - Irreducible judgment call (candidate to keep, only if concise)

2. Prune and enforce: move enforceable rules into CI/lints/tests first, delete the dead prose, and shrink root instructions to only what automated checks cannot catch.

3. Run a blinded ablation eval before keeping any remaining instructions/skills:
   - Pick 1 to 2 representative real tasks from this repo with an objective rubric and stress tests.
   - Pre-register a prune rule before running (for example: drop the larger text set unless its median beats the smaller set by at least 2 points).
   - Run 3 fresh isolated replicates per condition on clean commits that differ ONLY in the text under test:
     - A: full current instructions/skills
     - B: domain-only instructions
     - C: minimal root instructions only (0 skills/extra docs)
   - Audit transcripts for leaks (verify which files were actually opened vs just sitting in the system prompt).
   - Grade blinded diffs + built artifacts only (strip branch names, SHAs, and notes) using a separate judge model + automated probe tests.

4. Report the scorecard, which docs/skills were never opened, where extra text hurt or helped, and delete everything that fails the pre-registered prune rule. Turn any recurring failure modes into tests or lints, not new prose.""",
    "correct": """in order of value:
1. categorically eliminate the problem through better architecture or choice of data structures
2. turn it into a lint rule or test so CI catches it
3. turn it into a skill or rule
4. have humans review the code to catch it (ngmi)""",
    "restate": "restate in your own words what you think my goals are and what the problem i'm trying to solve is",
    "voice": "just yap for 10 minutes over voice and then ask it to restate the problem and your goals",
    "verifiable": "How do we make this change fully verifiable?",
    "goals": """- /design-principles: durable principles that you use to make decisions
- /project-goals: how do you measure success of the overall project and its subsystems?
- /empirical-research: research new asks and ideas against your principles and skills, empirically checked""",
    "proto": "/poteto-mode prototype a few options for <feature request>. use /control-app* and take videos/screenshots for me to review and choose from",
    "botgoal": "Hi Potato, this is the goal I want you to be responsible for: <goal>. Pick out a name and picture for yourself based on it.",
    "botgoal2": "Hi Potato, I'd like you to be responsible for a goal, but I'm not sure how to best describe it. Can you ask me some questions and interview me until we have a goal that I'm happy with?",
    "retro": "/retro read my last 10 coding agent sessions and find ways to make my repo easier to navigate. Find where agents take too long to find relevant information, or rely on out-of-date docs.",
    "t3": '"npx t3 connect"',
    "slack": "/poteto-mode read this slack thread. restate in your own words and in plain english what you think the underlying issue is",
    "teach": "/teach me why you implemented it this way and not <other way>. what were the tradeoffs you made and why?",
    "recall": "/recall the work i did yesterday on virtualization and then read this bug report on slack",
    "planbig": """(1) /recall my work fixing virtualization bugs and perf issues from the past 7 days. use /how and /why to understand how our current virtualization implementation works.

(2) then use /poteto-mode planning and /technical-writing to come up with a new virtualization engine that categorically eliminates flickering and jittering. let's start by writing a tutorial on how i would use this new package to virtualize a React app

(3) after you write the plan, /teach me and prove to me why this new approach is superior to our current engine""",
    "wayfinder": '/wayfinder let\'s turn this into a map',
    "empirical": """• be empirical
• prove empirically""",
    "loop": """1) preview links
2) agent tests feature out (should be recording)
3) agent gives pass or fail
4) if fail loop
5) if pass make pr and use @greptile for review
6) if 5/5 score ready to merge 
7) if not loop till 5/5""",
    "formal": "use /create-formal-verification-skill to model these state machines, one skill per subsystem. and use /statechart to visualize my most important user flows",
    "shift": 'whenever you find yourself correcting your agent, tell it to "shift left"',
    "feedback": """1. look through my slack/chat messages and code review comments where i've given feedback on PRs, code, architecture
2. use /recall on my past transcripts to learn how i steer agents
3. /poteto-mode use /correct and /architect on past commits to find the most common pitfalls agents fall into, then propose a plan to rearchitect the code i own so it's more agent friendly. answer open questions with prototyping rather than defer to me, and back the plan with real data. 
4. before you begin, use /sharpen + /in-your-own-words and confirm this prompt with me""",
    "comments": """Take a look at every code comment in <my codebase | this section of the code>.

Categorise each comment as:

- Tautology: simply repeats what is already visible from the code
- Excuse: many comments allow the agent to get away with a hacky implementation, which then gets propagated through the code
- Stale: references code or implementation information that is no longer relevant
- Decision Record: documents an important, non-obvious decision about the code

For each comment, take this action:

- Tautology/Stale: delete the comment
- Excuse: delete the comment and file an issue to fix the hacky implementation
- Decision Record: move it into an ADR

Once this is done:

- Create a lint rule banning comments for <my codebase | this section of the code>
- Take a ratchet approach, assuming not all comments will be deleted this PR
- Create a /delete-comment skill in this repository so we can repeat this process later
- Estimate for me how many lines of code we'll shed by deleting all comments""",
    "agentsmd": """/writing-for-agents my AGENTS.md is a hot mess, propose a series of restructurings that:

- Remove no-ops
- Use progressive disclosure
- Move instructions to CODING_STANDARDS.md

Apply your work over three subagents, each more radical than the last. Create a single PR.""",
    "taxonomy": """Check - automated check
Pointer - navigation pointer in AGENTS.md
Standard - CODING_STANDARDS.md""",
    "home": """For skills, clone mattpocock/skills to ~/repos/skills.
For Sandcastle, clone mattpocock/sandcastle to ~/repos/sandcastle""",
    "tokens": """Create a pre-commit hook that prevents files over 5,000 tokens. Tokens = bytes/4.

Run only on staged files. Ignore files which are not authored by agents, like lockfiles or codegen.

Provide explicit instructions on how to split files in the error message.""",
    "prretro": "/retro take a look at as many GitHub PR review comments as you have access to from my team. Create suggestions for updates to CODING_STANDARDS.md (breaking into multiple files as needed).",
    "shallow": "/codebase-design Take a look in the repo for shallow modules, applying the deletion test and look for candidates for deletion.",
    "wait": "/wait-what questions did you have for me",
    "compact": "It should be used sparingly when context gets too long, not constantly to keep context small.",
    "defaults": "I highly recommend you just use the defaults in tools like Claude Code and Codex.",
    "ste": "BTW this didn't work",
    "history": "Go through all the agent configs on all my machines for the code agents I use, such as Claude Code, Codex, Antigravity etc. Make sure they all preserve history for at least 6 months.",
    "compute": 'Audit my history using agents in this codebase and find places where we were bottlenecked by CPU, RAM and compute availability. How can we optimize our codebase and our workflows to use less compute? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "COMPUTE WINS" at the top of the description.',
    "tools": 'Audit my history using agents in this codebase and find places where tool calls were slow. How much time is spent waiting on things? What things can we speed up by 10x? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "TOOL CALL WINS" at the top of the description.',
    "tenx": """I have a fun job for you. I want you to make another Opus thread and gaslight it into thinking there's a hidden 10x win in the codebase. This strategy is really powerful for finding lots of wins.

Start by making a new thread with the following prompt:

'My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.

Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.

When you're confident in one, give it its own agent and worktree to build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.

File PRs for the wins you find. Label all of them "10WH (10x Win Hunt)" at the top of the description.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each)'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'""",
    "evals": """I want you to go through my entire history across the fleet, take all the failure cases you see popping up regularly, and help me turn them into an eval we can use to improve the quality of the tooling inside of this project. Ideally, we should be able to recreate the specific failure points our agents ran into with everything from the skills to the tools to the system prompt to the Claude and agentmd all included in a simple to edit and modify test environment.

Once you have stripped these use cases out and turned them into an eval, confirm that they still fail the way they did in my real-world usage. Once you have succeeded in this, I want to make them better. We should start iterating on those system prompts, on the skills, on the tools, in order to take a bad score in our own eval up to be as high as possible.

Make sure you actually use Claude Code directly in this eval because I want to take advantage of my subsidized tokens through my subscription. It resets in 4 hours, so do as much of this as you can until then and parallelize heavily.""",
    "slop": """I'm sending you deep on a SLOP AUDIT. Use a workflow with tons of subagents. Leave no stone unturned.

1. Search the web for real examples of the junk LLMs add to codebases and turn them into a catalog: tests that can't fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that can't happen, the same logic written three times.
2. Read every source and test file in full against that catalog. No sampling.
3. Give every finding to a second agent whose job is to prove the code is needed. Imports aren't the only callers. Check config, entry points, build scripts, dynamic loading and anything other people install or fork.
4. Merge duplicates so each line is only counted once.

Don't change any code yet. Come back with the types of slop, where they are, how many lines can go, how risky each group is and any real bugs you found along the way.""",
    "money": '''Dig through this codebase for everything that costs us money or makes users wait: repeated database trips, queries that fetch more than they use, missing caches, huge payloads, noisy logs, jobs that run when nobody needs them. Check the providers and bills where you can, ask me asap if you're unable to find this information.

Before any work starts, have a separate agent try to prove each idea wrong. Only build the ones that survive.

Make one small PR per win. Each gets its own subagent, before and after numbers, and someone watching it until CI is green and review comments are handled.

Merge the easy wins with no downside yourself. Anything that touches billing, auth, migrations or deleting data waits for me.

When you run out of ideas, ask a fresh subagent "how else can we trim database trips?" and go again. Stop when two rounds in a row find nothing worth shipping.''',
    "prs": """This repo has too many PRs and open issues right now. Help me close as many as possible without losing anything important. Code is cheap nowadays thanks to agents, operate accordingly.

Review every issue and PR currently open in this repo. Every single one. Use workflows, with about 30 agents at a time so you don't take down this machine. Be conscious of ram and cpu usage.

Make sure each reviewer reads the whole pr/issue, checks it against the current code, recent commits and past closed items. Close it if it's fixed, a duplicate, stale, out of scope or too small to matter. Lean toward closing. We can always reopen.

Anything that was touched by a maintainer in the last 7 days should be left alone.

Before you close anything, show me the totals, 20 examples including the ones you're least sure about, and 3 sample comments.

Once I approve, recheck each one for new activity right before closing it. Leave a short reason, and say it was an automated pass and we'll reopen it if we got it wrong. Try to be efficient with GitHub rate limits (look at T3 Code's repo if you want help being more efficient with them). Finish with the open items I should look at first.""",
    "tests": '''The tests in this repo are slow, flaky and full of junk. I want a purge. I bet half of them could go and nobody would notice.

Get a baseline first: total test time, CI wall time and how often CI fails for no good reason. Run the full suite 10 times to catch the flakes.

After that, I want you to hunt through all the CI failures we've had in real PRs and my own agent use locally over the last 30 days. Find tests that actually caught mistakes or prevented regressions. Flag those as "good tests"

Then use a workflow with a swarm of small, cheap agents to mark remaining tests as keep, trim or delete. Delete tests that can't fail, repeat what the types already prove, test the framework instead of our code or check that a removed feature is still gone (yes those really exist).

Don't come back until you have one PR with before and after numbers. If CI wall time didn't drop, find out what's holding it up and fix that too.''',
    "ci": '''I am tired of our CI being so slow. I know we can make it at least 2x faster. Aim for 4x.

Find places to break things up and parallelize. Use the T3 Code repo on Github for inspiration, they've managed to get releases across half a dozen platforms built in under 10 minutes.

If we're still on stock Github Actions or something similarly slow, evaluate faster platforms like Blacksmith and Depot to help speed things up even further.

Open PRs for the wins you find. Label each one "CI Win" at the top of the description, and clearly state the following near the top:

1. The immediate improvement, i.e. "2m31s -> 1m54s (x% reduction)
2. Estimated time and cost savings over 30 days in the codebase (30 days: 852 hours -> 205 hours (~$85 in savings)
3. Risk associated with merging (high, medium or low)

Rank all the PRs you open in your response to me, sorted by size of win and risk (high win low risk at top). If you find enough wins, ask me for permission and I'll let you start to auto merge the low risk ones''',
    "delusion": """• make this 100x faster
• delete half the codebase without breaking anything
• turn every bug we've ever fixed into a property test
• find all implicit invariants, formally prove them or find counterexamples""",
    "door": '''Split this "one-way door" PR into two:

1. A PR that implements everything, except it can be easily reverted (a two-way door)
2. A followup PR (stacked on top) that actually goes through the one-way door

AKA expand/contract. Use feature flags as needed.''',
    "mcp": 'cmd+k "mcp"',
    "delegate": 'Tell Grok Bot "call T3 Code with Opus 5.5 for any task where it is applicable"',
    "triage": 'Best starting point: cmd+k "triage" and ask what\'s using so much resource',
    "hw": "I'd get a mini pc with at least 96gb, 2 tb and can handle some threads... boot linux and ur good",
    "gemini": """T3 Code -> Antigravity binary -> Google API ✅
Pi -> (fake antigravity shim) -> Google API ❌""",
    "process": """Potato, this is how I usually do this goal myself: <process>

I want you to think about how you can take this over completely from me. Before you begin, restate what you think my goal and process is in simple English so I can give you feedback and confirm it. I don't want you to start executing on this yet, let's focus on getting the process planned first.""",
    "interview": "Potato, help me figure out what I haven't told you about this process yet. Ask me questions about how I make decisions, where I get my information, how I check the work, and when you should ask me for help. Ask one question at a time, then walk me through a few examples so I can give you feedback before we automate this.",
    "reviewproc": "Review our process against my original goal, and if you see a way to make it better or more efficient, let me know.",
    "loopbot": """1. watch this slack channel for feedback about our app
2. create a ticket for this in Linear
3. create a Cursor cloud agent to triage and reproduce the issue on its own computer, using pstack
4. if the issue clearly reproduces, put up a fix and fuzz the pull request with a small swarm of agents
5. if the fuzz has a no issues, ping me on Slack, and rebase and auto-merge the PR after 1 hour unless i request changes""",
    "restatebot": "restate this in your own words",
    "design": """Step 1: find inspo on mobbin
Step 2: use extract taste to build a design system with said inspo from mobbin
Step 3: tweak design system to liking (use paper comment feature)
Step 4: tell agent to build""",
}

# The loopbot quote in HALLAZGOS omitted "a" — verify the real post text.
Q["loopbot"] = """1. watch this slack channel for feedback about our app
2. create a ticket for this in Linear
3. create a Cursor cloud agent to triage and reproduce the issue on its own computer, using pstack
4. if the issue clearly reproduces, put up a fix and fuzz the pull request with a small swarm of agents
5. if the fuzz has no issues, ping me on Slack, and rebase and auto-merge the PR after 1 hour unless i request changes"""

Q.update({
    "boris_verify": 'The best way to do this is to create a skill called "verify" with instructions. Put the skill in the relevant .claude/skills/ folder. You can have as many of these as you want in your codebase, and they can even nest. Claude will know to reach for the right one.',
    "boris_e2e": "It's super important that Claude has a way to test its work end-to-end, whether that's the iOS simulator built into the Claude Desktop app, or the Claude Chrome extension so it can click around your website, or a way to start a Docker container with your service running.",
    "boris_routines": """- Deleting dead code
- Fuzzing the app to find crashes
- Inlining shipped experiments
- Fixing flaky tests
- Optimizing CI speed
- Reducing bundle size
- Keeping docs up to date
- etc.""",
    "boris_flaky_bad": 'Bad prompt: "audit every unit test in tests/unit/ and run them 5 times to find flaky tests. record results in results.txt. then start a new agent to check each result. then give me the list so I can confirm and tell you which tests to fix."',
    "boris_flaky_good": 'Good prompt: "fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."',
    "boris_docs": """- docs/PRODUCT.md
- docs/DESIGN.md
- docs/SECURITY.md""",
    "boris_review": 'You can decide what effort level to use, or run review in your session with "/code-review medium" (or whatever effort). For a cheap and fast review use low effort. Personally I run all my reviews in CI, but some people prefer doing it as part of their Code session.',
    "boris_ci_goal": '"optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly"',
    "boris_page_goal": '"make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that"',
    "boris_claude": "Don’t overthink it. Start by deleting your CLAUDE.md’s and other scaffolding, and turning off graph MCPs. Then see how the latest model does. Introduce it back bit by bit if you see Claude making the same mistakes repeatedly. Modern models need way less of this.",
    "boris_edge": "Have Claude check for edge cases: “use a workflow + my verify.md to check for edge cases”",
    "boris_verify_md": "Make sure Claude tests your changes end to end, usually a verify.md is enough",
    "boris_ci": "Look at every past bug and regression, and implement the ci checks that would have prevented them. Prefer simple checks like using types and lint rules where possible. Make sure your fixes are robust and won’t quickly regress as the codebase evolves. Hill climb until you find the guardrails that would have prevented 90% of past breakages.",
    "boris_fuzz": "lets start new daily routines for crash fuzzing ios, android, and desktop apps e2e. make routines for each that use workflows to run the real apps (no mocks) and fuzz them to trigger crashes, then put up fix prs for those crashes. each pr must run /verify and post a repro and truth table to the pr. post updates in a new top level Fuzzer thread in this channel",
    "boris_prompt": """1. What you want it to do
2. How much effort you want it to spend
3. How it should verify that it did the right thing""",
    "boris_adversarial": "use a dynamic workflow to adversarial test every edge case in an iOS simulator",
    "boris_lean": """1. Building a model of the program, targeting a tricky state machine or race-prone part of the code
2. Finding counter-examples in the model. These are suspected bugs
3. Reproducing the bugs
4. Fixing the bugs in the code""",
    "boris_style": "claude /config outputStyle=concise",
    "boris_tag": '"@Claude from now on, attempt to repro every bug in this channel end to end, running the full app. once you reproduce the bug, put up a pr to fix it and tag the right team for code review"',
    "dex_show": "npx skills add humanlayer/skills --skill show-me",
    "dex_showuse": "After installing the skill, invoke /show-me or ask the agent to use the show-me skill. Point it at a route, service, feature, pull request, or current topic, or just use it to ask the model to restate a question or statement.",
    "dex_show_html": "/show-me as an html explainer",
    "dex_grill": "/grill-me is popular because it extracts intent from human to agent",
    "dex_showwhy": "/show-me is popular because it extracts intent (or status) from agent to human",
    "dex_resume": """1. make sure all context/decisions are into a doc in the artifacts (design, research, etc)
2. you can use a `/rpi:iterate-*` skill, e.g. `/rpi:iterate-design-discussion` to tell the agent in a new session to load context from artifacts
2b. You can also just @-mention the artifacts that matter in a new session""",
    "dex_offload": 'But the core approach is "offload all context to artifacts so resume / handoff is really easy" - nothing that matters should ever live ONLY in your context window',
    "dex_tokens": """245k tokens to 23k 
7 minutes to 36 seconds""",
    "dex_fields": "mostly about making sure the model only sees the linear fields that matter to decision making, instead of the giant gobs of json that usually come out",
    "dex_plan": "3) plan before you build - 30 minutes up front saves hours during review",
    "dex_overplan": "4) don't over plan - specs etc are great but there are diminishing returns, and certain things can only be decided upon direct contact with the code / problem",
    "dex_visual": "npx skills add humanlayer/skills --skill visual-pr",
    "dex_rpi": "npx skills add humanlayer/skills --skill rpi",
    "dex_test": "6) help agents test their work (browsers, sims, local stacks, ios emulators, etc)",
    "dex_slop": "7) fight slop with deterministic tools. much has been said on this and my favorite takes are from @poteto @GeoffreyHuntley @badlogicgames @dillon_mulroy",
    "dex_hooks": "Behavior? Depends. Adherence can decay over a long session. Fine to split or combine, but if it’s important, you want some way of repeating important rules, either by including rules in all the steps of a process, or by something more deterministic like hooks",
    "dex_ablate": """Alternative - ask the model to make a detailed skill for some task, with very light steering. Basically just the natural language message you would normally expect to activate the skill. 

Read the created skill contents (primarily from the weights and whatever light harness-supplied context it may have eg about your codebase)

If the skill contents look correct, delete the skill. It’s in the weights.""",
    "dex_own": 'what happens to code quality when you tell fable 5.2 "you own this codebase and will be working in it over time"',
    "dex_own_bad": "in at least one case, the tests written early locked in bad behavior that caused worse performance over time, compared to the stock \"just build the feature\" prompt without the ownership line",
    "dex_states": "If you're trying to enumerate every case, things will go a lot faster if you can use deterministic algorithms to test the whole state space!",
    "dex_focus": "Do fewer things in parallel, do them very well, optimize for getting incremental value out to users, FOCUS",
    "dex_loops": "is it possible that the idea of “loops” can be detangled into “forward pressure” (events, crons, while true loops, /goal nudges) that pushes new work / iteration, and “back pressure” (tests, verification, performance testing) that drives model inside a particular task/goal",
    "dex_measure": "- a good software factory starts with measurement, then self improvement against those metrics",
    "dex_evals": "- turning successful agent runs into evals for testing future models / harnesses / etc",
    "dex_skills": "Now, skills serve as the best method of instruction modules - steering a behavior or process. In most harnesses, they can be invoked from a parent agent or a subagent.",
    "dex_props": "the more tests you write, the more brittle your software becomes.",
    "dex_props2": "gave me and @vaibcode a master class on how to test the properties of your software, rather than the exact logic",
    "dex_effort": "One interesting thing here that I'll dig into - medium effort performed better than XHigh for some newer models. XHigh costs 2.11-4.22x as much as Medium in the three complete pairs, and most notably, opus 5.5 did BETTER on medium effort than on xhigh. (Note: Astra/Sol models *do* seem to perform better on xhigh, for this benchmark)",
})

WEBHOOK = "webhooks for agents are super underrated"
VECTOR = [
    ("Prueba", "¿Qué resultado vas a comprobar?"),
    ("Proceso", "¿Cómo lo haces hoy?"),
    ("Datos", "¿Qué información mínima necesita el agente?"),
    ("Permisos", "¿Qué acciones quedan fuera?"),
    ("Orden", "¿Cuándo debe detenerse para preguntar?"),
    ("Memoria", "¿Cómo reconocerá una entrada repetida?"),
]


def p(text: str) -> str:
    return f"<p>{text}</p>"


def note(text: str) -> str:
    return f'<p class="note">{text}</p>'


def build() -> str:
    start = []
    start.append(card(
        "Crea una skill de verificación",
        p("Primero observa en qué se atora el agente. Si usas pstack y te falta una prueba repetible, revisa este comando. Luego dale al agente una forma de manejar tu app, una CLI pequeña y datos de prueba.")
        + prompt_block(Q["create"], S["verify"], "Comando")
        + prompt_block(Q["maintain"], S["verify"], "Mantenimiento diario")
        + note("Lista de revisión de la CLI, tomada del mismo post: comandos combinables, <code>--dry-run</code> en acciones destructivas, subcomandos, errores que digan qué hacer, <code>--help</code> y salida JSON."),
        [S["verify"], REFS["inicio"]],
        "1",
    ))
    start.append(card(
        "Convierte instrucciones en pruebas, tipos y lints",
        p("El original pide cambiar el repo y hacer varias corridas. Empieza en modo lectura con una sola regla y un presupuesto. <a href='dia-11.html'>Usa el pedido acotado</a>.")
        + prompt_block(Q["audit"], S["audit"]),
        [S["audit"]],
        "2",
    ))
    start.append(card(
        "Cuando corrijas al agente, elimina la causa",
        p("Aplica este orden cada vez que tengas que intervenir.")
        + prompt_block(Q["correct"], S["correct"], "Orden")
        + prompt_block(Q["shift"], S["shift"], "Frase corta"),
        [S["correct"], S["shift"]],
        "3",
    ))
    start.append(card(
        "Alinea al agente antes de que escriba código",
        p("Habla unos 10 minutos y pide que repita el problema. Corrige el resumen antes de dejarlo programar.")
        + prompt_block(Q["voice"], S["voice"], "Paso previo")
        + prompt_block(Q["restate"], S["restate"]),
        [S["voice"], S["restate"]],
        "4",
    ))
    start.append(card(
        "Pide que cada cambio sea verificable",
        p("Añade esta pregunta al final del encargo.")
        + prompt_block(Q["verifiable"], S["verifiable"]),
        [S["verifiable"]],
        "5",
    ))
    start.append(card(
        "Define principios y objetivos del proyecto",
        p("Crea o usa estas tres skills y participa en las decisiones hasta que los principios y objetivos estén escritos.")
        + prompt_block(Q["goals"], S["goals"], "Skills"),
        [S["goals"]],
        "6",
    ))
    start.append(card(
        "Prueba varias opciones con prototipos",
        p("Sustituye <code>&lt;feature request&gt;</code>. El asterisco de <code>/control-app*</code> es la nota del post: quítalo y usa el nombre real de tu skill de verificación.")
        + prompt_block(Q["proto"], S["proto"]),
        [S["proto"]],
        "7",
    ))
    start.append(card(
        "Dale a tu bot de Grok Bot un objetivo y un proceso",
        p("Crea el bot, define el objetivo y no lo dejes ejecutar hasta que confirme el proceso.")
        + prompt_block(Q["botgoal"], S["botgoal"])
        + prompt_block(Q["process"], S["botgoal"]),
        [S["botgoal"]],
        "8",
    ))
    start.append(card(
        "Haz el repo más fácil de recorrer",
        p("Ejecuta esta retrospectiva sobre tus últimas sesiones.")
        + prompt_block(Q["retro"], S["retro"]),
        [S["retro"]],
        "9",
    ))
    start.append(card(
        "Conecta T3 Code a otra máquina",
        p("En una computadora con Ubuntu a la que entras por SSH, ejecuta:")
        + prompt_block("npx t3 connect", S["t3remote"], "Comando")
        + note("El post escribe el comando entre comillas: <code>\"npx t3 connect\"</code>. El comando a ejecutar es <code>npx t3 connect</code>.")
        + note('<span class="interp">(interpretación)</span> Úsalo en una máquina que no necesites en el escritorio, como indica el mismo hilo.'),
        [S["t3remote"]],
        "10",
    ))
    must_contain(S["t3remote"], Q["t3"])

    sections = []

    sections.append(("planear", "1. Definir el problema y planear", "Antes de pedir código, deja el problema y el tamaño del cambio por escrito.", [
        w.lesson("El mesero pide cambiar una cuenta", "¿Es corregir un texto, ajustar una pantalla o cambiar qué significa pagada? Para el texto pide el cambio directo. Para la pantalla compara dos prototipos. Para la cuenta aclara la regla y quién autoriza antes de programar.", "ruta prototipo separar", "se modifica el cobro por error. Con ella, se aclara la intención"),
        card(
            "Repite un reporte antes de investigarlo",
            prompt_block(Q["slack"], S["proto"])
            + prompt_block(Q["teach"], S["proto"])
            + prompt_block(Q["recall"], S["proto"]),
            [S["proto"]],
        ),
        card(
            "Elige cuánto planear",
            p("Elige el nivel de detalle según el cambio.")
            + "<ol class=\"steps\">"
            + "<li>Si el diff es pequeño y puedes revisarlo rápido, pídelo y revisa el resultado.</li>"
            + "<li>Si no, empieza con <code>/grill-with-docs</code>.</li>"
            + "<li>Si la sesión se vuelve más grande o confusa de lo esperado, pasa a <code>/wayfinder</code>.</li>"
            + "</ol>"
            + prompt_block(Q["wayfinder"], S["plan"], "Frase para cambiar de modo")
            + note("Separa la decisión de planear de la revisión antes de publicar."),
            [S["plan"], REFS["separar"]],
        ),
        card(
            "Planea un cambio grande escribiendo primero el tutorial",
            prompt_block(Q["planbig"], S["proto"]),
            [S["proto"]],
        ),
        card(
            "Para un cambio de arquitectura, usa /architect",
            p("El post describe este flujo: entender el sistema con <code>/how</code> y <code>/why</code>, generar varios diseños, evaluarlos con otro modelo, implementar el elegido y descartar el diseño si la implementación demuestra que estaba mal.")
            + prompt_block("/architect this new <feature request>", S["proto"]),
            [S["proto"]],
        ),
        card(
            "Di qué quieres, cuánto esfuerzo y cómo comprobarlo",
            p("Boris pide comunicar tres cosas al modelo:")
            + prompt_block(Q["boris_prompt"], S["boris_prompt"], "Lista")
            + note("El mismo post dice que hablarle como a un compañero basta en la mayoría de tareas."),
            [S["boris_prompt"]],
        ),
        card(
            "Pide el resultado y deja el procedimiento al agente",
            p("Para arreglar pruebas inestables, el post contrasta estos dos prompts:")
            + prompt_block(Q["boris_flaky_bad"], S["boris_flaky"], "Prompt demasiado prescrito")
            + prompt_block(Q["boris_flaky_good"], S["boris_flaky"], "Prompt de objetivo"),
            [S["boris_flaky"]],
        ),
        card(
            "Planea unos 30 minutos y para a tiempo",
            prompt_block(Q["dex_plan"], S["dex_plan"], "Cita")
            + prompt_block(Q["dex_overplan"], S["dex_plan"], "Cita")
            + note("El post también pide mantener la comprensión del sistema, porque los modelos no mantienen solos un código a lo largo del tiempo."),
            [S["dex_plan"]],
        ),
        card(
            "Haz menos cosas en paralelo",
            prompt_block(Q["dex_focus"], S["dex_focus"], "Cita"),
            [S["dex_focus"]],
        ),
        card(
            "Investiga y planea con o sin /rpi",
            prompt_block(Q["dex_rpi"], S["dex_rpi"], "Comando")
            + note("Referencia histórica. Dex anunció en noviembre la transición de HumanLayer a Factory. Verifica la disponibilidad antes de instalar. También puedes investigar, planear y probar a mano."),
            [S["dex_rpi"], REFS["transicion"]],
        ),
    ]))

    sections.append(("verificar", "2. Verificar el trabajo", "Pide una señal observable y un caso que deba fallar.", [
        w.lesson("Una propiedad del POS", "Una propiedad es algo que siempre debe cumplirse. Aunque pulses dos veces, un folio aceptado genera un solo cargo. Un diagrama ayuda a entenderlo. Verifícalo contando los efectos en un proveedor falso antes de aprobar.", "propiedad sospecha", "se cuentan pantallas. Con ella, se cuentan cargos"),
        card(
            "Pide evidencia empírica",
            prompt_block(Q["empirical"], S["empirical"]),
            [S["empirical"]],
        ),
        card(
            "Cierra el ciclo con preview, prueba y revisión",
            prompt_block(Q["loop"], S["loop"], "Lista"),
            [S["loop"]],
        ),
        card(
            "Aísla, construye, demuestra y publica",
            p("Ejercicio inspirado en el aislamiento, la verificación y la vista previa de rstack.")
            + "<ol class=\"steps\">"
            + "<li>Si la tarea es de solo lectura, no crees worktree, PR ni revisión.</li>"
            + "<li>Actualiza desde origin y crea worktree y rama desde <code>origin/main</code>.</li>"
            + "<li>Implementa siguiendo la arquitectura del proyecto.</li>"
            + "<li>Si cambió el comportamiento, guarda evidencia del fallo antes y del éxito después.</li>"
            + "<li>Prepara la evidencia para revisión. Tras dos intentos sin resolver un hallazgo, detente.</li>"
            + "<li>Haz merge solo si se pidió.</li>"
            + "</ol>"
            + note("El orden y el límite son una adaptación para practicar en local."),
            [S["rstack"]],
        ),
        card(
            "Modela estados y flujos importantes",
            prompt_block(Q["formal"], S["formal"]),
            [S["formal"]],
        ),
        card(
            "Dale al agente una skill verify",
            p("Boris dice que esto sigue siendo el consejo más relevante:")
            + prompt_block(Q["boris_e2e"], S["boris_verify"], "Cita")
            + prompt_block(Q["boris_verify"], S["boris_verify"], "Cita")
            + prompt_block(Q["boris_verify_md"], S["boris_edge"], "Cita")
            + prompt_block(Q["boris_edge"], S["boris_edge"], "Cita"),
            [S["boris_verify"], S["boris_edge"]],
        ),
        card(
            "Prueba casos límite y revisión adversarial",
            prompt_block(Q["boris_adversarial"], S["boris_adversarial"], "Prompt")
            + prompt_block(Q["boris_review"], S["boris_review"], "Cita"),
            [S["boris_adversarial"], S["boris_review"]],
        ),
        card(
            "Pon una meta medible y deja que itere",
            prompt_block(Q["boris_ci_goal"], S["boris_goals"], "Prompt")
            + prompt_block(Q["boris_page_goal"], S["boris_goals"], "Prompt")
            + note("El mismo post pide combinar la optimización con una forma de perfilar y probar el cambio de punta a punta."),
            [S["boris_goals"]],
        ),
        card(
            "Modela la parte difícil y reproduce el contraejemplo",
            p("Boris describe así el uso de Lean o TLA+ para encontrar fallos:")
            + prompt_block(Q["boris_lean"], S["boris_lean"], "Pasos"),
            [S["boris_lean"]],
        ),
        card(
            "Pide /show-me para que el agente te explique el estado",
            prompt_block(Q["dex_show"], S["dex_show"], "Comando")
            + prompt_block(Q["dex_showuse"], S["dex_showuse"], "Uso")
            + prompt_block(Q["dex_show_html"], S["dex_showuse"], "Uso")
            + prompt_block(Q["dex_grill"], S["dex_grill"], "Cita")
            + prompt_block(Q["dex_showwhy"], S["dex_grill"], "Cita")
            + note("El comando de instalación está en el post del 6 de octubre. El uso está en el post del 12 de agosto. El post del 6 de octubre añade un enlace acortado después del comando; el comando a ejecutar es el de arriba."),
            [S["dex_show"], S["dex_showuse"], S["dex_grill"]],
        ),
        card(
            "Pide un PR visual y menos ruido",
            prompt_block(Q["dex_visual"], S["dex_visual"], "Comando")
            + note("El post describe <code>/show-me</code> junto con indicaciones para recortar el ruido de muchos PRs hechos por agentes."),
            [S["dex_visual"]],
        ),
        card(
            "Dale al agente un navegador, un simulador o el stack local",
            prompt_block(Q["dex_test"], S["dex_factory"], "Cita")
            + prompt_block(Q["dex_states"], S["dex_states"], "Cita")
            + prompt_block(Q["dex_props"], S["dex_props"], "Cita")
            + prompt_block(Q["dex_props2"], S["dex_props"], "Cita"),
            [S["dex_factory"], S["dex_states"], S["dex_props"]],
        ),
        card(
            "Separa el empuje de trabajo y la comprobación",
            prompt_block(Q["dex_loops"], S["dex_loops"], "Cita")
            + note('<span class="interp">(interpretación)</span> Usa un disparador para empezar el trabajo y pruebas o verificación para decidir si el cambio quedó bien.'),
            [S["dex_loops"]],
        ),
    ]))

    sections.append(("reglas", "3. Convertir correcciones en reglas", "Cada corrección repetida debe terminar en código, una prueba o una skill.", [
        w.lesson("Corrige también el ejemplo viejo", "Lauren combina reglas y correcciones de casos existentes. Introduce un ejemplo que debe fallar y otro permitido que debe seguir pasando.", "copiar cuadro", "se copia el patrón viejo. Con ella, la prueba lo bloquea"),
        card(
            "Usa tus correcciones anteriores",
            prompt_block(Q["feedback"], S["feedback"]),
            [S["feedback"]],
        ),
        card(
            "Limpia comentarios y deja solo decisiones",
            prompt_block(Q["comments"], S["comments"]),
            [S["comments"]],
        ),
        card(
            "Convierte bugs pasados en checks de CI",
            prompt_block(Q["boris_ci"], S["boris_ci"])
            + note("El post dice que Claude llegó con facilidad a un 30-40% en el código de Claude Code, y que el 90% le cuesta."),
            [S["boris_ci"]],
        ),
        card(
            "Combate el desorden con herramientas deterministas",
            prompt_block(Q["dex_slop"], S["dex_factory"], "Cita")
            + prompt_block(Q["dex_hooks"], S["dex_hooks"], "Cita"),
            [S["dex_factory"], S["dex_hooks"]],
        ),
        card(
            "Pon a prueba una skill antes de quitarla",
            prompt_block(Q["dex_ablate"], S["dex_ablate"], "Pasos")
            + note("Compara la misma tarea con y sin la skill en copias separadas. Conserva el resultado antes de decidir."),
            [S["dex_ablate"]],
        ),
        card(
            "Prueba la frase de propiedad del código",
            prompt_block(Q["dex_own"], S["dex_own"], "Cita")
            + prompt_block(Q["dex_own_bad"], S["dex_own"], "Cita")
            + note("Dex reporta menos duplicación y más pruebas, y también un caso en el que las pruebas tempranas fijaron un comportamiento malo. Revisa el resultado antes de dejar esa frase fija."),
            [S["dex_own"]],
        ),
    ]))

    sections.append(("contexto", "4. AGENTS.md, contexto y navegación", "Pon cada instrucción donde el agente o CI la pueda usar.", [
        w.lesson("Ponle nombre al concepto", "Matt renombró CONTEXT.md a GLOSSARY.md en sus skills. En tu repo acuerda con quien recibe mercancía si recibido y disponible significan lo mismo. Usa la distinción en una prueba.", "glosario dominio", "se mezclan dos estados. Con ella, cada uno tiene una regla"),
        card(
            "Reestructura AGENTS.md",
            prompt_block(Q["agentsmd"], S["agentsmd"]),
            [S["agentsmd"]],
        ),
        card(
            "Dónde poner cada instrucción",
            prompt_block(Q["taxonomy"], S["taxonomy"], "Taxonomía")
            + note("Check va a una prueba o check automático. Pointer va a AGENTS.md. Standard va a CODING_STANDARDS.md."),
            [S["taxonomy"]],
        ),
        card(
            "Un repo central para varios proyectos",
            p("Guarda skills e instrucciones en un repo y apunta a los demás desde AGENTS.md. El post muestra este ejemplo de punteros:")
            + prompt_block(Q["home"], S["home"], "Ejemplo de AGENTS.md"),
            [S["home"]],
        ),
        card(
            "Limita archivos enormes",
            prompt_block(Q["tokens"], S["tokens"]) + note("Matt aclaró que 5,000 es una heurística. Primero comprueba si cuesta encontrar lo que buscas."),
            [S["tokens"], REFS["intuicion"]],
        ),
        card(
            "Convierte comentarios de PR en estándares",
            prompt_block(Q["prretro"], S["prretro"]),
            [S["prretro"]],
        ),
        card(
            "Busca módulos que se pueden borrar",
            prompt_block(Q["shallow"], S["shallow"]),
            [S["shallow"]],
        ),
        card(
            "Recupera preguntas pendientes",
            prompt_block(Q["wait"], S["wait"]),
            [S["wait"]],
        ),
        card(
            "Compacta solo cuando el contexto ya es largo",
            p("El post dice:")
            + prompt_block(Q["compact"], S["compact"], "Cita")
            + prompt_block(Q["defaults"], S["compact"], "Cita")
            + note("No borres a mano partes antiguas del historial: el mismo post explica que eso invalida la caché."),
            [S["compact"]],
        ),
        card(
            "No copies esta instrucción a CLAUDE.md",
            p("Matt probó pedir Simplified Technical English en su CLAUDE.md global y después escribió:")
            + prompt_block(Q["ste"], S["ste"], "Cita")
            + note("Acción: no añadas esa regla. El post de seguimiento dice que no funcionó ni como CLAUDE.md ni como estilo de salida."),
            [S["ste"], src("mattpocockuk", "2026-08-04-2084753070437609606.md", "2084753070437609606")],
        ),
        card(
            "Guarda principios de producto, diseño y seguridad",
            p("Boris documenta estos archivos en el repo:")
            + prompt_block(Q["boris_docs"], S["boris_docs"], "Archivos")
            + note("El post dice que el modelo de amenazas ayuda a que el agente tome decisiones de seguridad acordes a lo que el equipo sí cuida."),
            [S["boris_docs"]],
        ),
        card(
            "Guarda decisiones en documentos para poder retomar",
            prompt_block(Q["dex_resume"], S["dex_resume"], "Pasos")
            + prompt_block(Q["dex_offload"], S["dex_resume"], "Cita"),
            [S["dex_resume"]],
        ),
        card(
            "Devuelve al agente solo los datos que necesita",
            p("Dex bajó una revisión diaria de Linear con llamadas procedurales a herramientas:")
            + prompt_block(Q["dex_tokens"], S["dex_tokens"], "Resultado")
            + prompt_block(Q["dex_fields"], S["dex_fields"], "Cita")
            + note("Los números son de su implementación en Factory, no una medición de este sitio."),
            [S["dex_tokens"], S["dex_fields"]],
        ),
        card(
            "Empieza con poco andamiaje",
            prompt_block(Q["boris_claude"], S["boris_claude"], "Cita")
            + prompt_block(Q["boris_style"], S["boris_style"], "Comando")
            + note("El comando de estilo conciso es la respuesta de Boris a quien pedía un tono más agradable."),
            [S["boris_claude"], S["boris_style"]],
        ),
        card(
            "Usa skills para dirigir un proceso",
            prompt_block(Q["dex_skills"], S["dex_skills"], "Cita")
            + note("El mismo hilo pide no confundir la gestión de contexto con los módulos de instrucciones."),
            [S["dex_skills"]],
        ),
    ]))

    # Verify the follow-up source too.
    must_contain(src("mattpocockuk", "2026-08-04-2084753070437609606.md", "2084753070437609606"), "Always talk in ASD-STE100 Simplified Technical English.")

    def audit_card(title, key, status, extra=""):
        item = src("theo", "2026-12-24-2136193752117252340.md", status)
        return card(title, prompt_block(Q[key], item) + extra, [item])

    sections.append(("auditar", "5. Auditar un código existente", "Los originales pueden ordenar cambios amplios. Limita el diagnóstico a un caso antes de decidir si autorizas un parche.", [
        w.lesson("Laboratorio · 15 minutos, una ruta", "Theo compartió diez ejemplos al acercarse un reinicio de cuota. Empieza con un diagnóstico de lectura. Registra tiempo y errores antes de tocar algo. Detente al agotar el presupuesto o si empeoran los errores. Aprobar un diagnóstico, editar y publicar son decisiones separadas.", "presupuesto evaluar", "el agente agota la cuota. Con ella, se detiene en el límite"),
        card(
            "Lista corta para un modelo capaz",
            p("El post enumera: auditorías de código sobrante, búsqueda de rendimiento con herramientas para verificar, preguntar qué necesita el agente para verificar su trabajo, revisar PRs e issues abiertos, y retomar trabajo atascado permitiendo empezar de cero.")
            + note("Abre el archivo si quieres el texto completo de esos seis puntos."),
            [S["astra"]],
        ),
        card("Decide qué historial conservar", prompt_block(Q["history"], S["prompts"]) + note("El original pide seis meses en todas las máquinas. Revisa qué datos puedes conservar y evita guardar conversaciones privadas del cliente."), [S["prompts"]]),
        audit_card("Busca cuellos de CPU, RAM y cómputo", "compute", "2136193755938222190"),
        audit_card("Acelera las llamadas a herramientas", "tools", "2136193757372686745"),
        audit_card("Caza una mejora grande de rendimiento", "tenx", "2136193758953976207"),
        audit_card("Convierte fallos repetidos en evals", "evals", "2136193760891724100"),
        audit_card("Audita código sobrante", "slop", "2136193762397438207"),
        audit_card("Baja costo y tiempo de espera", "money", "2136193763924226372"),
        audit_card("Cierra PRs e issues inútiles", "prs", "2136193765660610755", note("El prompt pide tu aprobación antes de cerrar nada.")),
        audit_card("Purga pruebas lentas o inútiles", "tests", "2136193767246094538"),
        audit_card("Acelera CI", "ci", "2136193768747589704"),
        card("Pide metas más ambiciosas", prompt_block(Q["delusion"], S["delusion"]), [S["delusion"]]),
        card("Separa un cambio difícil de revertir", prompt_block(Q["door"], S["door"]), [S["door"]]),
        card(
            "Mide y convierte ejecuciones buenas en evals",
            prompt_block(Q["dex_measure"], S["dex_measure"], "Cita")
            + prompt_block(Q["dex_evals"], S["dex_measure"], "Cita"),
            [S["dex_measure"]],
        ),
        card(
            "Prueba esfuerzo medio antes de subir",
            prompt_block(Q["dex_effort"], S["dex_effort"], "Cita")
            + note("Es un resultado de SlopCodeBench en ese post. Otros modelos del mismo texto sí mejoraron con esfuerzo xhigh."),
            [S["dex_effort"]],
        ),
    ]))

    sections.append(("t3", "6. T3 Code y máquinas remotas", "Comandos y comprobaciones para trabajar con T3 Code, Grok Bot y varias máquinas.", [
        card(
            "Conecta Grok Bot con T3 Code",
            p("En T3 Code:")
            + prompt_block(Q["mcp"], S["mcp"], "Atajo")
            + note("El post dice que toma unos 4 clics."),
            [S["mcp"]],
        ),
        card(
            "Pide a Grok Bot que delegue en T3 Code",
            p("El ejemplo del post usa un plan y un modelo concretos. Para una sola tarea usa el pedido de lectura del día 23.")
            + prompt_block(Q["delegate"], S["delegate"]),
            [S["delegate"]],
        ),
        card(
            "Avisa a un hilo cuando falle CI en main",
            prompt_block(WEBHOOK, S["webhook"], "Cita")
            + note("(interpretación) Simula un aviso cuando falle la integración continua en main. Envía dos veces el mismo evento de prueba y comprueba que solo quede un aviso local."),
            [S["webhook"]],
        ),
        card(
            "Si T3 Code consume demasiada memoria",
            prompt_block(Q["triage"], S["triage"]),
            [S["triage"]],
        ),
        card(
            "Hardware para trabajo intensivo",
            p("Rasmic respondió:")
            + prompt_block(Q["hw"], S["hw"], "Cita")
            + note("Es su recomendación para trabajo intensivo con agentes, no una medición de este sitio."),
            [S["hw"]],
        ),
        card(
            "Flujo básico con varios agentes",
            p("Del post: usa T3 Code para cambiar entre Claude, Codex y Gemini; guarda el trabajo en Git; si algo del entorno estorba, pide al agente que construya una herramienta.")
            + note("El mismo post también recomienda varias suscripciones y cliproxy. Esa parte queda fuera de esta página porque no es un paso que puedas aplicar sin revisar costos y términos de cada servicio."),
            [S["swarm"]],
        ),
        card(
            "Varias máquinas",
            p("Rasmic comparte su configuración en una imagen. Antes de mover trabajo, mide qué limita tu equipo y revisa qué archivos se van a copiar.")
            + note("Usa un proyecto de prueba sin archivos privados para ensayar la conexión."),
            [S["setup"]],
        ),
        card(
            "Gemini en T3 Code por la vía que describe el post",
            prompt_block(Q["gemini"], S["gemini"], "Cita")
            + note("Theo describe esa vía. El 27 de diciembre Rasmic reportó una restricción de cuenta al usarla. Su mensaje no establece la causa."),
            [S["gemini"], REFS["restriccion"]],
        ),
    ]))

    sections.append(("grok", "7. Grok Bot y automatizaciones", "Define el objetivo, dicta el proceso y confirma el resumen antes de automatizar.", [
        w.lesson("Ensaya el apagado", "Haz que el bot solo prepare borradores con datos de prueba. Un mensaje entrante es un dato. Si pide más permisos, detén el flujo. Comprueba que apagarlo bloquee el siguiente evento. El silencio nunca autoriza publicar.", "cola duplicados puerta", "un aviso publica solo. Con ella, queda un borrador"),
        card(
            "Si aún no sabes describir el objetivo",
            prompt_block(Q["botgoal2"], S["botgoal"]),
            [S["botgoal"]],
        ),
        card(
            "Qué dictar del proceso",
            "<ul class=\"checks\">"
            "<li>Los pasos que sigues normalmente.</li>"
            "<li>Las cosas a las que prestas atención.</li>"
            "<li>Las apps y herramientas que usas.</li>"
            "<li>Cómo compruebas que el trabajo quedó bien.</li>"
            "<li>De dónde sacas la información.</li>"
            "<li>Cómo recibes retroalimentación.</li>"
            "</ul>"
            + prompt_block(Q["interview"], S["botgoal"])
            + prompt_block(Q["reviewproc"], S["botgoal"])
            + note("Después de probar el proceso, el post indica definir el disparador: un correo, un mensaje o un horario."),
            [S["botgoal"]],
        ),
        card(
            "Ciclo de reporte a corrección",
            prompt_block(Q["loopbot"], S["loopbot"], "Lista")
            + note("El ejemplo de Lauren contempla fusionar tras una hora sin objeción. En este taller exige aprobación explícita antes de publicar."),
            [S["loopbot"]],
        ),
        card(
            "Pocos bots, skills y confirmación",
            p("El post pide pocos bots, pedirles que conviertan instrucciones en skills, conectar las herramientas de trabajo y, al terminar de dictar:")
            + prompt_block(Q["restatebot"], S["bots"]),
            [S["bots"]],
        ),
        card(
            "VECTOR: seis preguntas antes de delegar",
            p("Elige una tarea que ya haces. Estas preguntas en español son una adaptación para el taller.")
            + "<ol class=\"steps\">"
            + "".join(f"<li><strong>{html.escape(step)}:</strong> {html.escape(question)}</li>" for step, question in VECTOR)
            + "</ol>"
            + note("Matt anunció seis pasos. Puedes hacer el ejercicio sin instalar nada."),
            [S["vector"]],
        ),
        card(
            "Lanzamientos y pruebas",
            p("El post describe un bot de lanzamientos que avisa qué PRs entran, vigila la compilación y lanza agentes que prueban la app con la skill de verificación y el Feature Map. Si encuentran errores, avisa a un bot que clasifica y corrige lo prioritario.")
            + note("Úsalo cuando ya exista una skill de verificación. El mismo hilo dice que el proceso fue posible por esa skill."),
            [S["release"]],
        ),
        card(
            "Programa rutinas de mantenimiento",
            p("Boris usa rutinas semanales para tareas de mantenimiento:")
            + prompt_block(Q["boris_routines"], S["boris_routines"], "Lista")
            + note("El post dice que basta con pedírselo a Claude o a Tag, sin redactar un prompt perfecto."),
            [S["boris_routines"]],
        ),
        card(
            "Fuzz diario de la app real y PR con repro",
            prompt_block(Q["boris_fuzz"], S["boris_fuzz"])
            + note("El texto está citado dentro del hilo. Cada PR debe correr <code>/verify</code> y publicar un repro y una tabla de verdad."),
            [S["boris_fuzz"]],
        ),
        card(
            "Reproduce cada bug de punta a punta",
            prompt_block(Q["boris_tag"], S["boris_tag"], "Prompt"),
            [S["boris_tag"]],
        ),
    ]))

    sections.append(("diseno", "8. Diseño", "Prueba si alguien puede terminar la tarea y recuperarse de un error.", [
        w.lesson("Dos diseños y un cliente con prisa", "Dibuja dos variantes de un formulario. Sin decir cuál prefieres, observa a alguien completar y corregir un envío con teclado en pantalla angosta. Conserva la variante que permita recuperarse sin perder los datos. Anota qué pasó durante la carga.", "diseño prototipo escuchar", "gana la vista bonita. Con ella, pruebas la recuperación"),
        card(
            "Referencias, sistema de diseño y construcción",
            prompt_block(Q["design"], S["design"], "Pasos"),
            [S["design"]],
        ),
    ]))

    sections.append(("stack", "9. Para tu stack", "Una sola prueba para retomar el trabajo en otra sesión.", w.stack()))
    sections.extend(extra_sections())
    sections.insert(0, ("recetas", "Diez prácticas para consultar", "Empieza por aclarar y comprobar. Abre los originales solo como referencia. Pueden instalar herramientas, delegar o publicar cambios.", start))
    sections[:0] = [
        ("arcade", "Mesa de revisión", "Apuesta antes de abrir la explicación. Cambia tu elección para volver a intentar.", w.arcade()),
        ("conexiones", "Conexiones entre autores", "Usa una idea para comprobar otra en tu proyecto.", w.bridges()),
    ]
    nav, library = w.library(sections)
    principles_section = section_html(must_contain)

    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Cómo construir con agentes de IA</title>
  <meta name="description" content="Guía práctica en español para construir software con agentes de IA: prompts, comandos y listas de revisión con enlace a la fuente.">
  <script src="theme.js"></script>
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="simulators.css">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
</head>
<body class="guide">
  <a class="skip" href="#empieza">Saltar al contenido</a>
  <header>
    <div class="wrap theme-bar"><p class="kicker"><img src="favicon.svg" width="29" height="30" alt="">Taller de Mario · 30 días</p><div class="theme-picker"></div></div>
    <div class="wrap hero">
      <!-- ilustracion: Aprender a verificar. Sin una prueba el agente solo declara éxito, con ella el fallo se reproduce. Interacción sugerida, cambia la versión y corre el caso. -->
      <div class="cover">
      <h1>Cómo construir con <em>agentes de IA</em></h1>
      <p class="lede">Elige un proyecto, intenta romper la solución y guarda la prueba para mañana.</p>
      </div>
      {hero()}
    </div>
  </header>
  {nav}
  <main class="wrap">
    {w.workshop()}
    {principles_section}
    {library}
  </main>
  <footer>
    <div class="wrap">
      <p>3,016 archivos · 29 de julio al 29 de diciembre de 2026. Las fechas corresponden a los mensajes guardados. Los originales conservan su idioma. Las prácticas y los ejemplos son interpretaciones para el taller.</p>
    </div>
  </footer>
  {pieces(library + principles_section)}
  <script src="challenges.js"></script>
  <script src="app.js"></script>
  <script src="simulations/workshop.js"></script>
  <script src="simulations/practices.js"></script>
  <script src="simulations/guide.js"></script>
  <script src="simulators.js"></script>
</body>
</html>
"""


def point(text: str, items: list[dict], quote: str | None = None) -> str:
    if quote is not None:
        text += prompt_block(quote, items[0], "Cita")
    return f'<article class="card"><div>{text}</div>{sources_html(items)}</article>'


def extra_sections() -> list[tuple[str, str, str, list[str]]]:
    def S_(handle: str, filename: str, status: str) -> dict:
        return src(handle, filename, status)

    timeline = [
        ("Julio", [
            point(
                "Matt ya trabajaba con skills de planeación. Ese día dijo que renombraba una skill a <code>/writing-for-agents</code> para usarla sobre AGENTS.md.",
                [S_("mattpocockuk", "2026-07-29-2082369395616075927.md", "2082369395616075927")],
                "Yep, I'm renaming it /writing-for-agents and blessing it for exactly that use case",
            ),
            point(
                "Theo anunció T3 Code en iOS y Android, con un comando para controlar Claude y Codex a distancia.",
                [S_("theo", "2026-07-29-2082613200441524514.md", "2082613200441524514")],
                "Run “npx t3 connect” in your terminal, install the app, and now you can control Claude and Codex fully remotely.",
            ),
            point(
                "Lauren sumó a pstack dos skills de verificación: una crea la skill y otra la mantiene.",
                [S_("poteto", "2026-07-30-2082874054483255805.md", "2082874054483255805")],
                "/create-verification-skill",
            ),
            point(
                "Dex separó el empujón de trabajo nuevo de la comprobación que frena un cambio.",
                [S_("dexhorthy", "2026-07-29-2082615161819717857.md", "2082615161819717857")],
                "“forward pressure” (events, crons, while true loops, /goal nudges)",
            ),
        ]),
        ("Agosto", [
            point(
                "Boris dijo que su equipo usaba Auto mode y ya no quería aprobar cada permiso a mano. En diciembre explicó que otro Claude decide si permite la llamada a una herramienta.",
                [S_("bcherny", "2026-08-07-2085807103382519872.md", "2085807103382519872"), REFS["auto"]],
                "The team and I use Auto mode exclusively, and have been for many months.",
            ),
            point(
                "Lauren anunció Grok Bot: bots que trabajan en su propia computadora mientras tú haces otra cosa.",
                [S_("poteto", "2026-08-11-2087227636590465030.md", "2087227636590465030")],
                "Extremely excited to share that we just launched Grok Bot!",
            ),
            point(
                "Rasmic dejó de usar su MacBook para trabajo con agentes y pasó todo a una máquina Linux.",
                [S_("Rasmic", "2026-08-20-2090561533889614195.md", "2090561533889614195")],
                "I now run everything on a linux machine",
            ),
            point(
                "Dex recomendó pedir ASD-STE100 si el tono del modelo molestaba. ASD-STE100 es un inglés técnico controlado. Días después, Matt escribió que a él no le funcionó.",
                [
                    S_("dexhorthy", "2026-08-03-2084306520955912548.md", "2084306520955912548"),
                    S_("mattpocockuk", "2026-08-07-2085681281795232026.md", "2085681281795232026"),
                ],
            ),
        ]),
        ("Septiembre", [
            point(
                "Dex mostró cómo usar <code>/show-me</code> para revisar PRs hechos por agentes.",
                [S_("dexhorthy", "2026-09-01-2094923474426900687.md", "2094923474426900687")],
                "With the /show-me skill in @humanlayer_dev, we’re making agent-authored PRs as easy to review as possible",
            ),
            point(
                "Rasmic resumió su fábrica de software en un archivo de agentes y cinco skills.",
                [S_("Rasmic", "2026-09-01-2094961656082079811.md", "2094961656082079811")],
                "My software factory = agents.md + 5 skills",
            ),
            point(
                "Theo criticó compactar el contexto todo el tiempo. Compactar es resumir una sesión larga.",
                [S_("theo", "2026-09-17-2100762304862384257.md", "2100762304862384257")],
                "It should be used sparingly when context gets too long, not constantly to keep context small.",
            ),
            point(
                "Lauren publicó el prompt de repetir el problema antes de seguir.",
                [S_("poteto", "2026-09-28-2104744961904394699.md", "2104744961904394699")],
                "restate in your own words what you think my goals are and what the problem i'm trying to solve is",
            ),
        ]),
        ("Octubre", [
            point(
                "Boris dijo que el prompt importa menos que antes. Lo que pide es el objetivo, el esfuerzo y la forma de verificar.",
                [S_("bcherny", "2026-10-06-2107565388250874193.md", "2107565388250874193")],
                "3. How it should verify that it did the right thing",
            ),
            point(
                "Matt publicó el criterio para pedir el código directo, hacer preguntas o pasar a un mapa.",
                [S_("mattpocockuk", "2026-10-08-2108216899439894574.md", "2108216899439894574")],
                "So one-shotting is absolutely fine when you're only making small changes.",
            ),
            point(
                "Dex pidió sacar las decisiones del chat para poder retomar la sesión.",
                [S_("dexhorthy", "2026-10-05-2107211004132368843.md", "2107211004132368843")],
                'nothing that matters should ever live ONLY in your context window',
            ),
            point(
                "Dex publicó que, en su benchmark, Opus 5.5 sacó más pases estrictos con esfuerzo medio que con xhigh. El mismo texto dice que otros modelos sí mejoraron con xhigh.",
                [S_("dexhorthy", "2026-10-27-2115115507183685850.md", "2115115507183685850")],
                "opus 5.5 did BETTER on medium effort than on xhigh",
            ),
        ]),
        ("Noviembre", [
            point(
                "Dex anunció que HumanLayer se unía a Factory.",
                [S_("dexhorthy", "2026-11-04-2118034430543417382.md", "2118034430543417382")],
                "HumanLayer is joining Factory",
            ),
            point(
                "Rasmic dijo que ya casi no le hablaba directo a Claude Code: usaba Grok Bot para mover esas sesiones.",
                [S_("Rasmic", "2026-11-05-2118344923175096485.md", "2118344923175096485")],
                "I been using Grok Bot to orchestrate claude code sessions all over my network",
            ),
            point(
                "Theo propuso mandar trabajo de Grok Bot a T3 Code cuando se acababa el límite de uso.",
                [S_("theo", "2026-11-09-2119994608516276256.md", "2119994608516276256")],
                'call T3 Code with Opus 5.5 for any task where it is applicable',
            ),
            point(
                "Dex bajó una revisión diaria de Linear de 245k tokens a 23k. Un token es un pedazo de texto que el modelo lee.",
                [S_("dexhorthy", "2026-11-22-2124624191563698426.md", "2124624191563698426")],
                "245k tokens to 23k",
            ),
            point(
                "Los posts guardados de Matt llegan hasta el 25 de noviembre. En diciembre no hay archivos suyos en esta recolección.",
                [S_("mattpocockuk", "2026-11-25-2125567797656977783.md", "2125567797656977783")],
            ),
        ]),
        ("Diciembre", [
            point(
                "Lauren pidió pasar las rutinas de Grok Bot a eventos, para que el bot despierte solo cuando hace falta.",
                [S_("poteto", "2026-12-01-2127826975704088770.md", "2127826975704088770")],
                "convert your routines to event based ones so it only wakes when it needs to!",
            ),
            point(
                "Rasmic publicó el ciclo de preview, prueba, revisión y repetir hasta 5/5.",
                [S_("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276")],
                "1) preview links",
            ),
            point(
                "Lauren escribió que casi todo el texto suelto del repo es un riesgo, y publicó el prompt para pasarlo a checks.",
                [S_("poteto", "2026-12-03-2128593148456898836.md", "2128593148456898836")],
                "increasingly feel like most if not all of the unstructured text you have in your codebase is a liability",
            ),
            point(
                "Boris contó que habla su lista con Duet y al volver encuentra un PR o el cambio ya aplicado.",
                [S_("bcherny", "2026-12-10-2131105499487887415.md", "2131105499487887415")],
                "I talk through my to-do list with Duet on walks",
            ),
            point(
                "Boris describió el paso a la nube y mantuvo sesiones locales para tareas de su propia máquina.",
                [S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821785723757018")],
                "About six months ago I switched all my work to running in the cloud and haven't looked back.",
            ),
            point(
                "Theo mostró cómo conectar T3 Code con Grok Bot.",
                [S_("theo", "2026-12-29-2137803098911539676.md", "2137803098911539676")],
                'cmd+k "mcp"',
            ),
        ]),
    ]

    revisions = {
        "Septiembre": ("¿Instalar primero?", "Compara el mapa de julio con el consejo posterior de Lauren de observar fallos antes de elegir skills.", "mapa inicio", "se instalan todas. Con ella, eliges por necesidad"),
        "Diciembre-docs": ("Un archivo más corto", "En septiembre Boris recomendaba invertir en CLAUDE.md. Compara con la poda que propone en diciembre. Prueba quitar una instrucción solo en una copia.", "invertir boris", "se borra a ciegas. Con ella, se compara el resultado"),
        "Noviembre": ("La revisión con evidencia", "Contrasta la revisión automática de Boris en octubre con la precisión de Lauren en noviembre sobre ejecutar y comprobar.", "review matiz", "se acepta una opinión. Con ella, se reproduce el caso"),
        "Diciembre": ("Del hábito a la medición", "El 21 Theo solía usar esfuerzo alto. El 24 reportó mejor resultado en medio para su evaluación. Repite con tus casos antes de cambiar la configuración.", "alto medio", "el hábito manda. Con ella, decide la prueba"),
    }
    timeline_cards = []
    for month, cards in timeline:
        timeline_cards.append(f'<h3 class="month">{html.escape(month)}</h3>')
        timeline_cards.extend(cards)
        if month == "Diciembre":
            timeline_cards.append(w.lesson(*revisions["Diciembre-docs"]))
        if month in revisions:
            timeline_cards.append(w.lesson(*revisions[month]))

    agree = [
        card(
            "El agente tiene que poder comprobar su trabajo",
            p("Lauren, Boris, Rasmic y Dex lo piden con palabras distintas: skill de verificación, skill verify, un ciclo de preview y prueba, y darle al agente un navegador o un simulador.")
            + prompt_block("/create-verification-skill", S_("poteto", "2026-07-30-2082874054483255805.md", "2082874054483255805"), "Comando")
            + prompt_block('The best way to do this is to create a skill called "verify" with instructions.', S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821789733499201"), "Cita")
            + prompt_block("1) preview links", S_("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276"), "Cita")
            + prompt_block("6) help agents test their work (browsers, sims, local stacks, ios emulators, etc)", S_("dexhorthy", "2026-12-07-2130044688296214741.md", "2130044688296214741"), "Cita"),
            [
                S_("poteto", "2026-07-30-2082874054483255805.md", "2082874054483255805"),
                S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821789733499201"),
                S_("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276"),
                S_("dexhorthy", "2026-12-07-2130044688296214741.md", "2130044688296214741"),
            ],
        ),
        card(
            "Una corrección repetida debe volverse automática",
            p("Lauren pone el lint o el test antes que la revisión humana. Boris pide checks de CI para bugs pasados. Dex pide herramientas deterministas contra el código de baja calidad.")
            + prompt_block("2. turn it into a lint rule or test so CI catches it", S_("poteto", "2026-08-16-2089067865098113024.md", "2089067865098113024"), "Cita")
            + prompt_block("Look at every past bug and regression, and implement the ci checks that would have prevented them.", S_("bcherny", "2026-12-25-2136639215517786301.md", "2136639215517786301"), "Cita")
            + prompt_block("7) fight slop with deterministic tools.", S_("dexhorthy", "2026-12-07-2130044688296214741.md", "2130044688296214741"), "Cita"),
            [
                S_("poteto", "2026-08-16-2089067865098113024.md", "2089067865098113024"),
                S_("bcherny", "2026-12-25-2136639215517786301.md", "2136639215517786301"),
                S_("dexhorthy", "2026-12-07-2130044688296214741.md", "2130044688296214741"),
            ],
        ),
        card(
            "El contexto que importa vive en archivos",
            p("Dex pide sacar las decisiones del chat. Boris guarda principios en docs del repo. Matt trata AGENTS.md como el archivo que hay que ordenar.")
            + prompt_block("nothing that matters should ever live ONLY in your context window", S_("dexhorthy", "2026-10-05-2107211004132368843.md", "2107211004132368843"), "Cita")
            + prompt_block("- docs/DESIGN.md", S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821797371326959"), "Cita")
            + prompt_block("AGENTS.md is the most common source of token inefficiency.", S_("mattpocockuk", "2026-10-06-2107433940638457866.md", "2107433940638457866"), "Cita"),
            [
                S_("dexhorthy", "2026-10-05-2107211004132368843.md", "2107211004132368843"),
                S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821797371326959"),
                S_("mattpocockuk", "2026-10-06-2107433940638457866.md", "2107433940638457866"),
            ],
        ),
    ]

    clash = [
        card(
            "Cuánto planear antes de codear",
            p("Matt: un cambio chico se puede pedir directo; uno mediano o grande empieza con preguntas.")
            + prompt_block("So one-shotting is absolutely fine when you're only making small changes.", S_("mattpocockuk", "2026-10-08-2108216899439894574.md", "2108216899439894574"), "Cita")
            + p("Boris: habla como con un compañero y no dictes cada paso.")
            + prompt_block("Nowadays, just give Claude a high level prompt the way you would a coworker.", S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821793848156191"), "Cita")
            + p("Dex: planea unos 30 minutos y no te pases.")
            + prompt_block("3) plan before you build - 30 minutes up front saves hours during review", S_("dexhorthy", "2026-12-06-2129689840921006381.md", "2129689840921006381"), "Cita")
            + note('<span class="interp">(interpretación)</span> Ensaya el mismo cambio en dos sesiones limpias, una con entrevista y otra directa. Usa la misma prueba y compara el retrabajo.'),
            [
                S_("mattpocockuk", "2026-10-08-2108216899439894574.md", "2108216899439894574"),
                S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821793848156191"),
                S_("dexhorthy", "2026-12-06-2129689840921006381.md", "2129689840921006381"),
            ],
        ),
        card(
            "Cuánto texto de instrucciones dejar en el repo",
            p("Rasmic describe su fábrica como agents.md más cinco skills.")
            + prompt_block("My software factory = agents.md + 5 skills", S_("Rasmic", "2026-09-01-2094961656082079811.md", "2094961656082079811"), "Cita")
            + p("Boris pide empezar borrando CLAUDE.md y volver a meter solo lo que el modelo sigue fallando.")
            + prompt_block("Start by deleting your CLAUDE.md’s and other scaffolding, and turning off graph MCPs.", S_("bcherny", "2026-12-23-2135821781680509089.md", "2135852965693190250"), "Cita")
            + p("Lauren dice que el texto suelto del repo es un riesgo.")
            + prompt_block("increasingly feel like most if not all of the unstructured text you have in your codebase is a liability", S_("poteto", "2026-12-03-2128593148456898836.md", "2128593148456898836"), "Cita")
            + note('<span class="interp">(interpretación)</span> Prueba: en una copia del repo, corre la misma tarea con tus instrucciones actuales y con la mitad. Quédate con la que deje menos correcciones.'),
            [
                S_("Rasmic", "2026-09-01-2094961656082079811.md", "2094961656082079811"),
                S_("bcherny", "2026-12-23-2135821781680509089.md", "2135852965693190250"),
                S_("poteto", "2026-12-03-2128593148456898836.md", "2128593148456898836"),
            ],
        ),
        card(
            "Un agente o varios a la vez",
            p("Dex pide hacer menos cosas en paralelo.")
            + prompt_block("Do fewer things in parallel, do them very well, optimize for getting incremental value out to users, FOCUS", S_("dexhorthy", "2026-10-01-2105698983142449180.md", "2105698983142449180"), "Cita")
            + p("Boris deja que Claude arme subagentes dentro de un Project. Un subagente es otro agente que el principal lanza para una parte del trabajo.")
            + prompt_block("Claude then orchestrates subagents to do the work, and bubbles up to me when it needs help.", S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821783450460597"), "Cita")
            + p("En otra respuesta del mismo hilo, Boris dice que ya no usa agentes separados para construir y verificar.")
            + prompt_block("I don’t use separate agents anymore. Let Claude figure it out.", S_("bcherny", "2026-12-23-2135821781680509089.md", "2135829829660647748"), "Cita")
            + note('<span class="interp">(interpretación)</span> Son decisiones compatibles. Puedes concentrarte en una entrega y dividir las pruebas entre agentes.'),
            [
                S_("dexhorthy", "2026-10-01-2105698983142449180.md", "2105698983142449180"),
                S_("bcherny", "2026-12-23-2135821781680509089.md", "2135821783450460597"),
                S_("bcherny", "2026-12-23-2135821781680509089.md", "2135829829660647748"),
            ],
        ),
        card(
            "Pedir inglés técnico controlado",
            p("Dex dijo que pedir ASD-STE100 era probablemente la mejor palanca en ese momento.")
            + prompt_block('asking a model to use ASD-STE100 is probably your best lever for now', S_("dexhorthy", "2026-08-03-2084306520955912548.md", "2084306520955912548"), "Cita")
            + p("Matt lo probó en su CLAUDE.md y como estilo de salida, y escribió que no funcionó.")
            + prompt_block("BTW this didn't work", S_("mattpocockuk", "2026-08-07-2085681281795232026.md", "2085681281795232026"), "Cita")
            + note('<span class="interp">(interpretación)</span> Prueba: pide el mismo resumen dos veces, una con esa regla y otra sin ella. Quédate con la que entiendas más rápido.'),
            [
                S_("dexhorthy", "2026-08-03-2084306520955912548.md", "2084306520955912548"),
                S_("mattpocockuk", "2026-08-07-2085681281795232026.md", "2085681281795232026"),
            ],
        ),
        card(
            "Mirar el código o confiar en el flujo",
            p("Theo le dijo a alguien que en un clip había mirado más archivos de código que él en todo su tiempo usando T3 Code.")
            + prompt_block("You looked at code files more in this clip than I have in my entire time using T3 Code lol", S_("theo", "2026-08-03-2084164134187532522.md", "2084164134187532522"), "Cita")
            + p("Dex pide mantener la comprensión del sistema, porque los modelos no mantienen solos un código con el tiempo.")
            + prompt_block("you should maintain system understanding", S_("dexhorthy", "2026-12-06-2129689840921006381.md", "2129689840921006381"), "Cita")
            + note('<span class="interp">(interpretación)</span> Prueba: después de un cambio del juego, explícale a alguien el flujo sin abrir el chat. Si no puedes, lee el diff antes del siguiente cambio.'),
            [
                S_("theo", "2026-08-03-2084164134187532522.md", "2084164134187532522"),
                S_("dexhorthy", "2026-12-06-2129689840921006381.md", "2129689840921006381"),
            ],
        ),
        card(
            "Qué leer de un PR",
            p("Dex escribió que ya no lee las descripciones de los PR. Su frase no identifica por sí sola qué lee en su lugar.")
            + prompt_block("I don’t read the pr descriptions anymore I just read this", S_("dexhorthy", "2026-07-30-2082869797688320364.md", "2082869797688320364"), "Cita")
            + p("Rasmic pide preview, prueba y revisión antes de dar el cambio por listo.")
            + prompt_block("2) agent tests feature out (should be recording)", S_("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276"), "Cita")
            + note('<span class="interp">(interpretación)</span> Son complementarias. Lee la descripción y abre la vista previa del mismo cambio. Anota cuál de las dos te mostró un problema.'),
            [
                S_("dexhorthy", "2026-07-30-2082869797688320364.md", "2082869797688320364"),
                S_("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276"),
            ],
        ),
        card(
            "Esfuerzo medio o esfuerzo alto",
            p("Dex hizo una corrida por combinación. Reportó que Opus 5.5 pasó más casos estrictos en esfuerzo medio que en xhigh, en ese benchmark.")
            + prompt_block("opus 5.5 did BETTER on medium effort than on xhigh", S_("dexhorthy", "2026-10-27-2115115507183685850.md", "2115115507183685850"), "Cita")
            + p("Boris, ante un modelo que se saltaba pasos, pidió esfuerzo medio o alto.")
            + prompt_block("make sure you’re using medium/high effort", S_("bcherny", "2026-12-23-2135821781680509089.md", "2135848839303327922"), "Cita")
            + note('<span class="interp">(interpretación)</span> Prueba: corre la misma tarea del juego en esfuerzo medio y en alto. Compara si la prueba pasó y cuánto tardó.'),
            [
                S_("dexhorthy", "2026-10-27-2115115507183685850.md", "2115115507183685850"),
                S_("bcherny", "2026-12-23-2135821781680509089.md", "2135848839303327922"),
            ],
        ),
        card(
            "Prototipo rápido o verificación desde el inicio",
            p("Dex dice que programar a lo rápido sirve para prototipos, aprendizaje y proyectos personales.")
            + prompt_block("vibe coding is great for prototypes, learning, side projects, feature-flagged previews, etc", S_("dexhorthy", "2026-12-07-2130044688296214741.md", "2130044688296214741"), "Cita")
            + p("Lauren pide una skill para que el agente pueda verificar su propio trabajo.")
            + prompt_block("/create-verification-skill creates a skill that teaches your agent how to run, control, and debug your app.", S_("poteto", "2026-07-30-2082874054483255805.md", "2082874054483255805"), "Cita")
            + note('<span class="interp">(interpretación)</span> Son compatibles. Prueba a mano el prototipo y automatiza el recorrido si lo vas a repetir.'),
            [
                S_("dexhorthy", "2026-12-07-2130044688296214741.md", "2130044688296214741"),
                S_("poteto", "2026-07-30-2082874054483255805.md", "2082874054483255805"),
            ],
        ),
    ]

    # These two August summaries do not render a literal.
    must_contain(S_("dexhorthy", "2026-08-03-2084306520955912548.md", "2084306520955912548"), "asking a model to use ASD-STE100 is probably your best lever for now")
    must_contain(S_("mattpocockuk", "2026-08-07-2085681281795232026.md", "2085681281795232026"), "BTW this didn't work")
    return [
        (
            "linea",
            "Línea de tiempo (jul-dic 2026)",
            "Mes por mes, cambios de herramientas y de práctica que sí están en los posts guardados. Matt no tiene posts de diciembre en esta recolección. Rasmic empieza el 7 de agosto. Boris empieza el 1 de agosto.",
            timeline_cards,
        ),
        (
            "choques",
            "Coincidencias y choques",
            'Vota en los dos primeros casos. Después compara dónde discrepan los autores y qué prácticas puedes combinar.',
            w.debates() + agree + clash,
        ),
        (
            "plan",
            "Plan de 30 días",
            "Un día, una práctica, 30-45 minutos. Los días 7, 14, 21 y 28 son repaso.",
            [
                '<article class="card"><p><a href="plan.html">Abrir el plan de 30 días</a></p>'
                "<p>Cada día trae un pedido acotado, la fuente, una comprobación y un espacio para guardar el resultado.</p></article>"
            ],
        ),
    ]


def main() -> None:
    html_out = build()
    (ROOT / "index.html").write_text(html_out, encoding="utf-8")
    print(f"wrote index.html ({len(html_out)} bytes)")


if __name__ == "__main__":
    main()
