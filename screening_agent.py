# =====================================================================
#  SCREENING AGENT - a two-step AI helper for recruiters
# =====================================================================
#  What this program does:
#    STEP 1: Reads a job description and lists every AI / technical skill it needs.
#    STEP 2: Checks a candidate's answers against that list of skills,
#            gives a score out of 10, a verdict, and 3 follow-up questions.
#
#  How to run it (in the terminal, from this folder):
#    pip install anthropic python-dotenv
#    python screening_agent.py
# =====================================================================


# #####################################################################
#  >>> PASTE YOUR DATA HERE <<<
# #####################################################################

# ---------------------------------------------------------------------
#  PASTE #1: THE JOB DESCRIPTION
#  Paste the full job description between the two sets of triple quotes.
# ---------------------------------------------------------------------
JOB_DESCRIPTION = """
About the job
Outbuild is building the new industry-standard scheduling and planning platform for construction. Modern, intuitive, and built for the superintendents and project teams who run the jobsite, it brings scheduling, coordination, and field collaboration into one place, with AI already running on real projects. We're here to redefine how scheduling and planning happen on the world's most impactful projects.

We're growing fast, with clear product-market fit, and CB Insights has named us one of the top 100 startups revolutionizing construction. Our culture is rooted in accountability and collaboration, and high performers have real room to make their mark.

Our Mission: Reshape how the world builds by empowering construction field teams with best-in-class scheduling and planning software and processes.

Responsibilities

AI product leadership

Define, build, and ship AI-powered products and agents that solve real scheduling and planning problems for construction teams
Stay at the frontier of model capabilities, and know when a new model, technique, or tool opens up something we couldn't do before
Make sound calls on model selection, prompting, context and retrieval design, tool use, cost, and latency together with Engineering
Design and run evals to measure output quality, reliability, and user trust, and decide when a capability is ready for the field

Field adoption

Design AI experiences around how superintendents and field teams actually work: on mobile, on the jobsite, under time pressure
Build trust into the product through transparency, human review and control, and clear explanations of what the AI did and why
Go to jobsites and spend time with field users to watch AI in use, find where adoption stalls, and fix it
Define and track adoption, retention, and trust metrics for AI features, and treat low usage as a product problem to solve
Partner with Customer Success, our field specialists, and Product Marketing on rollout, onboarding, and change management with customer teams

Prototyping and rapid development

Build working prototypes yourself with AI coding tools, APIs, and design tools to validate ideas quickly with users and stakeholders
Run a rapid, iterative development process: discover, prototype, test, ship, measure, repeat
Write clear, lightweight requirements that give teams context without slowing them down

Strategy and discovery

Shape the AI roadmap with the VP of Product and the wider product team, bringing a clear point of view on customer needs, business impact, and technical feasibility
Work with our field specialists and construction experts to make sure what we build fits how projects actually run
Use qualitative feedback and product data to prioritize, measure impact, and decide what to do next

Collaboration

Partner closely with Engineering and Design to scope, sequence, and deliver work quickly without sacrificing quality
Work with Sales to bring AI capabilities into the customer conversation and capture feedback from prospects
Communicate decisions, tradeoffs, and progress clearly to leadership and the wider team

Required Qualifications

5+ years in product management at a B2B SaaS company, ideally an early-stage startup
A track record of launching AI or LLM-powered products end to end, from concept through production and adoption
A deep, current understanding of model capabilities and limits, including agents, tool use, retrieval, context design, evals, and cost and latency tradeoffs
Experience driving adoption of AI or new technology with non-technical or frontline users, and a real understanding of what earns their trust
A builder's habit: you've built your own AI projects, prototypes, or tools, and you use AI coding tools hands-on
A track record of moving fast in ambiguous environments and delivering results with small teams
Strong product intuition and a customer-obsessed approach to discovery
A collaborative, scrappy, low-ego approach, and comfort wearing multiple hats

Preferred Qualifications

Background in construction or construction technology 
Experience building products used by frontline workers or field teams, and an understanding of what drives their software adoption
Time at an early-stage startup (Series A through C) where you wore multiple hats
Experience with scheduling, planning, or project management software
Technical background in engineering, data science, or machine learning
A public portfolio of AI projects, demos, or writing you can share

Benefits

We take pride in offering an extensive array of benefits to our team:

Flexible Schedule
Competitive Compensation
25 paid vacation days + 10 floating holidays + 5 sick days per year
An extra day off for your birthday
MacBook Pro provided
Vacation rollover and time-off flexibility

Join us at Outbuild to be part of a supportive and close-knit team committed to changing the construction industry for the better!

Compensation & Pay Transparency

The base salary range for this position in the United States is $140,000 – $180,000 USD.

Actual compensation within this range will be determined based on factors such as experience, skills, role scope, and business needs, in accordance with applicable pay transparency laws. This range represents Outbuild's good-faith estimate for this role at the time of posting.

WORK LOCATION & ELIGIBILITY

This Is a Remote Position Open Only To Candidates Currently Located In And Authorized To Work From The Following U.S. States

Arizona, California, Colorado, Connecticut, Florida, Illinois, Indiana, Louisiana, Michigan, Missouri, Nevada, New Jersey, New York, Pennsylvania, Texas, Virginia, and Wisconsin.

Candidates must reside in one of the listed states at the time of application. Applications from outside these locations will not be considered.

Join us at Outbuild and help redefine how the world builds.

The Pay Range For This Role Is

140,000 - 180,000 USD per year(Remote)
"""

# ---------------------------------------------------------------------
#  PASTE #2: THE CANDIDATE'S ANSWERS
#  Paste the candidate's answers (interview notes, screening form, etc.)
#  between the two sets of triple quotes.
# ---------------------------------------------------------------------
CANDIDATE_ANSWERS = """
1. AI product leadership: "Tell me about an AI product you shipped end to end."
"I led an LLM agent that drafted weekly lookahead schedules from the master schedule and daily logs. I scoped it to one job: flag tasks at risk in the next three weeks. We started with retrieval over schedule data plus tool calls into the scheduling API. I shipped to 5 pilot projects in 8 weeks. Weekly active use hit 60% of superintendents by month three."

2. Model decisions: "How do you choose a model and manage cost and latency?"
"I start with the user's tolerance. A super on a jobsite will wait 3 seconds, not 30. I test the strongest model first to prove the task is possible. Then I step down to cheaper models and measure quality loss on my eval set. On my last product, routing simple queries to a small model cut cost 70% with no measurable quality drop."

3. Evals: "How do you decide a capability is ready for the field?"
"I build the eval set before the feature. I had 200 real cases labeled by domain experts, split by failure severity. A wrong date on a critical-path task is a blocker. A clumsy summary is not. We shipped when critical errors were under 2% and experts preferred the AI output to the baseline in blind review. After launch I tracked edit rate and override rate as live signals."

4. Field adoption: "Usage of your AI feature is low. What do you do?"
"I treat it as a product problem, not a training problem. I go to the jobsite and watch. Last time, I found supers didn't trust a suggestion they couldn't trace. We added 'why this was flagged' with a link to the source task and a one-tap accept or reject. Adoption went from 15% to 45% in six weeks."

5. Trust: "How do you build trust with non-technical users?"
"I follow three rules. Show the source. Keep the human in control of anything that changes the schedule. Admit uncertainty instead of guessing. Frontline users forgive a tool that says 'I'm not sure.' They don't forgive one that is confidently wrong once."

6. Prototyping: "Show me something you built yourself."
"I built a working prototype in Claude Code over a weekend. It ingests a schedule export and answers plain-language questions by voice on mobile. I put it in front of four superintendents the next week. Two of my assumptions died in the first session. That saved the team a sprint."

7. Strategy: "How do you prioritize the AI roadmap?"
"I score ideas on three things: frequency of the pain, cost of a wrong answer, and whether today's models can do it reliably. High-frequency, low-risk tasks ship first to build trust. High-stakes automation comes later, behind human review."

8. Collaboration: "How do you work with Sales and Customer Success?"
"I join sales calls monthly to hear objections firsthand. I give CS a one-page rollout guide per feature: who it's for, what it does, where it fails. I get their field feedback into a shared log I review weekly."

"""

# #####################################################################
#  >>> YOU DON'T NEED TO CHANGE ANYTHING BELOW THIS LINE <<<
# #####################################################################


# "import" brings in tools other people wrote, so we don't have to.
import anthropic                 # the official library for talking to Claude
from dotenv import load_dotenv   # reads secret settings from the .env file

# Read the .env file in this folder. It holds your ANTHROPIC_API_KEY,
# so the key never has to be typed into this code.
load_dotenv()

# Create a "client" - think of it as a phone line to Claude.
# It automatically picks up the API key that load_dotenv() just loaded.
client = anthropic.Anthropic()

# The exact Claude model we will use for both steps.
MODEL = "claude-haiku-5-5"

# These two counters keep a running total of tokens (the "words" Claude
# reads and writes) so we can show the total usage at the very end.
total_input_tokens = 0
total_output_tokens = 0


def ask_claude(instructions, message):
    """Send one request to Claude and return only its written answer.

    instructions = the rules Claude should follow (its "job brief")
    message      = the actual material we want Claude to work on
    """
    # "global" lets this function add to the counters defined above.
    global total_input_tokens, total_output_tokens

    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,      # the most Claude is allowed to write back
        system=instructions,   # the rules Claude follows
        messages=[{"role": "user", "content": message}],
    )

    # Add this call's token usage to our running totals.
    total_input_tokens += response.usage.input_tokens
    total_output_tokens += response.usage.output_tokens

    # Claude's reply comes back in "blocks". Some blocks are its private
    # thinking; we only want the blocks that are plain text answers.
    answer = ""
    for block in response.content:
        if block.type == "text":
            answer += block.text

    # If Claude declined, or ran out of room, say so instead of failing silently.
    if response.stop_reason == "refusal":
        answer += "\n[Claude declined to answer this request.]"
    elif response.stop_reason == "max_tokens":
        answer += "\n[Note: the answer was cut off because it hit the length limit.]"

    return answer


# =====================================================================
#  STEP 1: EXTRACT THE SKILLS FROM THE JOB DESCRIPTION
# =====================================================================
print("=" * 60)
print("STEP 1: SKILLS REQUIRED BY THE JOB")
print("=" * 60)

step1_instructions = (
    "You are an expert technical recruiter. Read the job description and "
    "list every AI skill and technical skill the job requires. "
    "Include tools, programming languages, platforms, methods and technical "
    "knowledge. Do not include soft skills like communication or teamwork. "
    "Write the result as a clean numbered list (1., 2., 3., ...), one skill "
    "per line, in plain everyday words. Output only the list - no intro, "
    "no headings, no extra commentary."
)

skills_list = ask_claude(
    step1_instructions,
    "Here is the job description:\n\n" + JOB_DESCRIPTION,
)

print(skills_list)
print()


# =====================================================================
#  STEP 2: EVALUATE THE CANDIDATE AGAINST THOSE SKILLS
# =====================================================================
print("=" * 60)
print("STEP 2: CANDIDATE EVALUATION")
print("=" * 60)

step2_instructions = (
    "You are a strict, fair technical recruiter screening a candidate. "
    "You will get a numbered list of required skills and the candidate's "
    "own answers.\n\n"
    "For EACH skill in the list, give a rating:\n"
    "- MET: the candidate describes concretely doing this (a real project, "
    "what they built or did, and ideally a result).\n"
    "- PARTIAL: some real evidence, but thin, indirect, or only part of the skill.\n"
    "- NOT SHOWN: no evidence in the candidate's answers.\n\n"
    "Rules for evidence:\n"
    "- Under each rating, write one line of evidence quoting or closely "
    "paraphrasing the candidate's OWN words.\n"
    "- If there is no evidence, the rating MUST be NOT SHOWN and the evidence "
    "line should say 'No evidence in candidate's answers.'\n"
    "- Be strict: confident buzzwords, claims, or tool names WITHOUT a concrete "
    "story of what they actually did do NOT count as evidence. Rate those NOT "
    "SHOWN (or PARTIAL at most if there is a small concrete detail).\n"
    "- Never invent or assume experience the candidate did not describe.\n\n"
    "Format your answer exactly like this:\n\n"
    "SKILL-BY-SKILL\n"
    "1. <skill> - <MET / PARTIAL / NOT SHOWN>\n"
    "   Evidence: <one line>\n"
    "(repeat for every skill)\n\n"
    "OVERALL SCORE: <number>/10\n\n"
    "VERDICT: <Advance / More info needed / Reject> - <one short reason>\n\n"
    "FOLLOW-UP QUESTIONS (targeting the weakest areas)\n"
    "1. <question>\n"
    "2. <question>\n"
    "3. <question>"
)

step2_message = (
    "REQUIRED SKILLS:\n" + skills_list
    + "\n\nCANDIDATE'S ANSWERS:\n" + CANDIDATE_ANSWERS
)

evaluation = ask_claude(step2_instructions, step2_message)

print(evaluation)
print()


# =====================================================================
#  TOTAL TOKEN USAGE (how much "reading" and "writing" Claude did)
# =====================================================================
print("=" * 60)
print("TOTAL TOKEN USAGE")
print("=" * 60)
print(f"Input tokens  (what Claude read):  {total_input_tokens}")
print(f"Output tokens (what Claude wrote): {total_output_tokens}")
print(f"Total tokens:                      {total_input_tokens + total_output_tokens}")
