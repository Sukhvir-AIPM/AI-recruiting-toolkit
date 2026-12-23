# =====================================================================
#  RESUME GAP AGENT - a three-step AI helper for recruiters
# =====================================================================
#  What this program does:
#    STEP 1: Reads a job description and lists every AI / technical skill it needs.
#    STEP 2: Checks a resume against that list. Each skill gets HAS, PARTIAL,
#            or MISSING, and each gap is marked as a dealbreaker or nice-to-have.
#    STEP 3: For every PARTIAL or MISSING skill, suggests one training action
#            and a realistic time to close the gap. Ends with a readiness
#            score out of 10 and a one-line verdict.
#
#  How to run it (in the terminal, from this folder):
#    python3 resume_gap_agent.py
# =====================================================================


# #####################################################################
#  >>> PASTE YOUR DATA HERE <<<
# #####################################################################

# ---------------------------------------------------------------------
#  PASTE #1: THE JOB DESCRIPTION
#  Replace the sample text between the two sets of triple quotes
#  with the real job description.
# ---------------------------------------------------------------------
JOB_DESCRIPTION = """
Senior Product Manager, AI at Rec Technologies, San Francisco, in-office most days. Own the agentic platform end to end: roadmap and prioritization, prompt engineering, and evaluation work to improve agent quality and reliability. Define how AI agents behave, escalate to humans, and earn staff trust. Partner closely with the AI engineering pod, design, and go-to-market teams to ship AI features that solve real recreation workflows. Requirements: 5+ years of product management, ideally including AI/ML-powered products. Hands-on experience with prompt engineering, evals, or working directly with LLMs in production. Strong technical fluency, comfortable in the details with engineers. Track record of shipping and iterating on AI features based on real usage and quality signals. Excellent judgment on when AI should act autonomously versus escalate to a human. Bias toward action in a fast-moving startup. Base salary $150,000-$240,000 plus equity.
"""

# ---------------------------------------------------------------------
#  PASTE #2: THE RESUME
#  Replace the sample text between the two sets of triple quotes
#  with the candidate's resume.
# ---------------------------------------------------------------------
RESUME = """
Senior Product Manager with 8 years experience. Led AI initiatives across
three companies. Built RAG pipelines and agent workflows. Partnered with
engineering on ML model features. Drove roadmap and KPIs. Familiar with evals
and model monitoring.
"""

# #####################################################################
#  >>> YOU DON'T NEED TO CHANGE ANYTHING BELOW THIS LINE <<<
# #####################################################################


# "import" brings in tools other people wrote, so we don't have to.
import anthropic                 # the official library for talking to Claude
from dotenv import load_dotenv   # reads secret settings from the .env file

# Read the .env file. It holds your ANTHROPIC_API_KEY,
# so the key never has to be typed into this code.
load_dotenv()

# Create a "client" - think of it as a phone line to Claude.
# It automatically picks up the API key that load_dotenv() just loaded.
client = anthropic.Anthropic()

# The exact Claude model we will use for every step.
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


def print_header(title):
    """Print a clear banner so each step is easy to spot in the output."""
    print("=" * 60)
    print(title)
    print("=" * 60)


# =====================================================================
#  STEP 1: EXTRACT THE SKILLS FROM THE JOB DESCRIPTION
# =====================================================================
print_header("STEP 1: SKILLS REQUIRED BY THE JOB")

step1_instructions = (
    "You are an expert technical recruiter. Read the job description and "
    "list every AI skill and technical skill the job requires. "
    "Include AI and product-building skills, tools, methods, and technical "
    "knowledge. Do not include soft skills, location, or office rules. "
    "Write the result as a numbered list (1., 2., 3., ...), one skill per "
    "line, in plain everyday words. Output only the list, with no intro "
    "and no extra commentary."
)

skills_list = ask_claude(
    step1_instructions,
    "Here is the job description:\n\n" + JOB_DESCRIPTION,
)

print(skills_list)
print()


# =====================================================================
#  STEP 2: COMPARE THE RESUME AGAINST THOSE SKILLS
# =====================================================================
print_header("STEP 2: RESUME VS. REQUIRED SKILLS")

step2_instructions = (
    "You are a strict, fair technical recruiter. You will get a numbered "
    "list of required skills, the job description, and a resume.\n\n"
    "For EACH skill in the list, give one rating:\n"
    "- HAS: the resume clearly shows the candidate did this.\n"
    "- PARTIAL: some evidence, but thin, vague, or only part of the skill.\n"
    "- MISSING: no evidence in the resume.\n\n"
    "Rules:\n"
    "- Use only what the resume says. Never guess or assume experience.\n"
    "- No evidence means MISSING.\n"
    "- Words like 'familiar with' or 'exposure to' are weak evidence: "
    "PARTIAL at most.\n"
    "- For HAS and PARTIAL, quote or closely paraphrase one line from the "
    "resume as evidence.\n"
    "- For every PARTIAL or MISSING skill, mark it DEALBREAKER if the job "
    "description treats it as a must-have, or NICE-TO-HAVE if not.\n\n"
    "Format your answer exactly like this:\n\n"
    "1. <skill> - <HAS / PARTIAL / MISSING>\n"
    "   Evidence: <one line from the resume, or 'No evidence in resume.'>\n"
    "   Gap type: <DEALBREAKER / NICE-TO-HAVE / n/a if HAS>\n"
    "(repeat for every skill)"
)

step2_message = (
    "REQUIRED SKILLS:\n" + skills_list
    + "\n\nJOB DESCRIPTION:\n" + JOB_DESCRIPTION
    + "\n\nRESUME:\n" + RESUME
)

comparison = ask_claude(step2_instructions, step2_message)

print(comparison)
print()


# =====================================================================
#  STEP 3: TRAINING PLAN, READINESS SCORE, AND VERDICT
# =====================================================================
print_header("STEP 3: HOW TO CLOSE THE GAPS")

step3_instructions = (
    "You are a practical career coach for product managers moving into AI "
    "roles. You will get a skill-by-skill comparison of a resume against a "
    "job.\n\n"
    "For EVERY skill rated PARTIAL or MISSING (skip the ones rated HAS):\n"
    "- Recommend ONE specific training action: a type of course, a project "
    "to build, or a practice routine. Be concrete, not generic.\n"
    "- Give a realistic time to close the gap (for example '2-3 weeks, "
    "about 5 hours a week').\n"
    "- List dealbreakers first.\n\n"
    "Then score how ready this candidate is for THIS role today, out of 10. "
    "Base the score on the comparison only. Dealbreaker gaps should pull "
    "the score down more than nice-to-have gaps.\n\n"
    "Format your answer exactly like this:\n\n"
    "1. <skill> (<DEALBREAKER / NICE-TO-HAVE>)\n"
    "   Action: <one training action>\n"
    "   Time to close: <realistic estimate>\n"
    "(repeat for every PARTIAL or MISSING skill)\n\n"
    "READINESS SCORE: <number>/10\n"
    "VERDICT: <one line>"
)

step3_message = (
    "JOB DESCRIPTION:\n" + JOB_DESCRIPTION
    + "\n\nSKILL-BY-SKILL COMPARISON:\n" + comparison
)

training_plan = ask_claude(step3_instructions, step3_message)

print(training_plan)
print()


# =====================================================================
#  TOTAL TOKEN USAGE (how much "reading" and "writing" Claude did)
# =====================================================================
print_header("TOTAL TOKEN USAGE")
print(f"Input tokens  (what Claude read):  {total_input_tokens}")
print(f"Output tokens (what Claude wrote): {total_output_tokens}")
print(f"Total tokens:                      {total_input_tokens + total_output_tokens}")
