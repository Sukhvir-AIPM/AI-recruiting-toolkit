# =====================================================================
#  QUESTION BANK AGENT - an interview-prep helper for recruiters
# =====================================================================
#  What this program does:
#    STEP 1: Reads a job description and lists every AI / technical skill
#            it requires, as a numbered list in plain words.
#    STEP 2: For each skill, writes two story-based interview questions,
#            what a STRONG answer must include, and two red flags that
#            show the candidate is just repeating buzzwords.
#    FINAL:  Adds three overall PM and culture questions, plus a short
#            note on which skills to probe hardest and why.
#
#  How to run it (in the terminal, from this folder):
#    python3 question_bank_agent.py
# =====================================================================


# #####################################################################
#  >>> PASTE YOUR DATA HERE <<<
# #####################################################################

# ---------------------------------------------------------------------
#  PASTE: THE JOB DESCRIPTION
#  Replace the text between the two sets of triple quotes
#  with the real job description.
# ---------------------------------------------------------------------
JOB_DESCRIPTION = """
Product Manager, AI at Indigo, San Francisco, hybrid three days per week in office. Lead end-to-end development of new 0-to-1 products from problem definition through launch and iteration. Define product strategy and roadmap, make clear trade-offs in ambiguous environments. Partner with engineering and design to prototype quickly using foundation models, agents, and retrieval systems. Design human-in-the-loop experiences with review, escalation, and operational controls. Build evaluation frameworks to measure product quality, model performance, reliability, safety, and business impact. Use data and customer feedback to prioritize. Requirements: 4 to 9+ years of product management, including launching a product or major product area from zero to one. Experience building with AI systems, or strong track record of quickly developing technical fluency. Strong customer empathy, bias toward action, comfort using data to define success. Nice to have: healthcare or operationally complex environments, AI evaluation framework experience, startup experience.
"""

# #####################################################################
#  >>> YOU DON'T NEED TO CHANGE ANYTHING BELOW THIS LINE <<<
# #####################################################################


# "import" brings in tools other people wrote, so we don't have to.
import anthropic                 # the official library for talking to Claude
from dotenv import load_dotenv   # reads secret settings from the .env file

# Read the .env file. It holds your ANTHROPIC_API_KEY, so the key never
# has to be typed into this code. (It looks in this folder first, then
# in the folders above it.)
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
print_header("STEP 1: AI AND TECHNICAL SKILLS REQUIRED")

step1_instructions = (
    "You are an expert technical recruiter. Read the job description and "
    "list every AI skill and technical skill the job requires, including "
    "the nice-to-haves. Include AI and product-building skills, tools, "
    "methods, and technical knowledge. Do not include soft skills, years "
    "of experience, location, or office rules. "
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
#  STEP 2: BUILD THE QUESTION BANK, ONE SKILL AT A TIME
# =====================================================================
print_header("STEP 2: INTERVIEW QUESTIONS FOR EACH SKILL")

step2_instructions = (
    "You are a senior AI product hiring manager helping a recruiter "
    "prepare for interviews. You will get the job description and a "
    "numbered list of required skills.\n\n"
    "For EACH skill in the list, write:\n"
    "- Two interview questions that ask the candidate to tell a concrete "
    "story from their own past work (for example 'Tell me about a time "
    "you...' or 'Walk me through how you...'). Never ask for a definition "
    "or a textbook explanation.\n"
    "- What a STRONG answer must include: the specific details, decisions, "
    "numbers, or trade-offs that prove they really did the work.\n"
    "- Two red flags that signal the candidate is repeating buzzwords "
    "instead of speaking from experience.\n\n"
    "Write in plain English a non-technical recruiter can follow. "
    "Keep every point short.\n\n"
    "Format your answer exactly like this:\n\n"
    "1. <skill>\n"
    "   Q1: <story question>\n"
    "   Q2: <story question>\n"
    "   STRONG answer includes: <what to listen for>\n"
    "   Red flag 1: <buzzword warning sign>\n"
    "   Red flag 2: <buzzword warning sign>\n"
    "(repeat for every skill, keeping the same numbering)"
)

step2_message = (
    "JOB DESCRIPTION:\n" + JOB_DESCRIPTION
    + "\n\nREQUIRED SKILLS:\n" + skills_list
)

question_bank = ask_claude(step2_instructions, step2_message)

print(question_bank)
print()


# =====================================================================
#  FINAL: OVERALL PM / CULTURE QUESTIONS AND WHERE TO PROBE HARDEST
# =====================================================================
print_header("FINAL: PM AND CULTURE QUESTIONS + WHERE TO PROBE HARDEST")

final_instructions = (
    "You are a senior AI product hiring manager helping a recruiter. You "
    "will get a job description and the list of skills it requires.\n\n"
    "Write two things:\n"
    "1. Three overall product-management and culture-fit questions for "
    "this role. Each must ask for a concrete story, not an opinion or a "
    "definition. Base them on what the job description stresses (for "
    "example ambiguity, bias toward action, customer empathy, using data "
    "to define success).\n"
    "2. A short note (3 to 5 sentences) naming which skills the recruiter "
    "should probe hardest and why - for example, the ones most central "
    "to the role, or the ones candidates most often fake with buzzwords.\n\n"
    "Write in plain English. Format your answer exactly like this:\n\n"
    "PM AND CULTURE QUESTIONS\n"
    "1. <question>\n"
    "2. <question>\n"
    "3. <question>\n\n"
    "WHERE TO PROBE HARDEST\n"
    "<short note>"
)

final_message = (
    "JOB DESCRIPTION:\n" + JOB_DESCRIPTION
    + "\n\nREQUIRED SKILLS:\n" + skills_list
)

final_section = ask_claude(final_instructions, final_message)

print(final_section)
print()


# =====================================================================
#  TOTAL TOKEN USAGE (how much "reading" and "writing" Claude did)
# =====================================================================
print_header("TOTAL TOKEN USAGE")
print(f"Input tokens  (what Claude read):  {total_input_tokens}")
print(f"Output tokens (what Claude wrote): {total_output_tokens}")
print(f"Total tokens:                      {total_input_tokens + total_output_tokens}")
