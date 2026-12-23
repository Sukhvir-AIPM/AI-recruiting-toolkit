# AI Recruiting Agents

Three small Python agents that help a recruiter hire for **AI Product Manager** roles. Each one takes text pasted in by the recruiter, such as a job description, a resume or a candidate's answers. It sends that text to Claude in a short chain of steps and prints a structured report in the terminal.

| Agent | File | What it answers for the recruiter |
|---|---|---|
| Screening Agent | [screening_agent.py](screening_agent.py) | *Did this candidate's answers show the skills the job needs?* |
| Resume Gap Agent | [resume_gap_agent.py](resume_gap_agent.py) | *Where does this resume fall short, and how fast could the gaps close?* |
| Question Bank Agent | [question_bank_agent.py](question_bank_agent.py) | *What should I ask in the interview to test each skill?* |

Together they cover three stages of hiring: **prepare** (question bank), **screen** (resume gaps) and **evaluate** (candidate answers).

---

## The agents

### 1. Screening Agent
**Purpose:** Checks whether a candidate's written screening answers actually back up the skills in the job description.

**Sample data:** Senior AI PM role at Outbuild, a construction scheduling software company, plus eight answers from a candidate.

| Step | What happens |
|---|---|
| Step 1 | Pulls every AI and technical skill out of the job description into a numbered list. |
| Step 2 | Rates each skill **MET / PARTIAL / NOT SHOWN**, quoting the candidate's own words as evidence. Ends with a score out of 10, a verdict (**Advance / More info needed / Reject**) and 3 follow-up questions aimed at the weakest areas. |

**Key rule:** Confident buzzwords without a concrete story don't count as evidence.

### 2. Resume Gap Agent
**Purpose:** Compares a resume with a job and turns each gap into a training plan.

**Sample data:** Senior AI PM role at Rec Technologies, plus a short resume.

| Step | What happens |
|---|---|
| Step 1 | Pulls the required AI and technical skills out of the job description. |
| Step 2 | Rates each skill **HAS / PARTIAL / MISSING** with evidence from the resume, and marks each gap as a **DEALBREAKER** or **NICE-TO-HAVE**. |
| Step 3 | For every gap, gives one specific training action and a realistic time to close it, dealbreakers first. Ends with a **readiness score out of 10** and a one-line verdict. |

**Key rule:** Phrases like "familiar with" count as PARTIAL at most, and the agent never assumes experience the resume doesn't state.

### 3. Question Bank Agent
**Purpose:** Builds a ready-to-use interview guide before the interview. The questions ask for stories, so they test real experience rather than memorized definitions.

**Sample data:** Product Manager, AI role at Indigo, covering 0-to-1 products, human-in-the-loop design and evaluation frameworks.

| Step | What happens |
|---|---|
| Step 1 | Pulls every AI and technical skill out of the job description, nice-to-haves included. |
| Step 2 | For each skill, writes two "tell me about a time…" questions, what a **strong answer** must include, and **two red flags** that show the candidate is repeating buzzwords. |
| Final | Adds three overall PM and culture questions and a short note on **which skills to probe hardest and why**. |

**Test run:** The agent ran without errors. It found 21 skills and used 8,563 tokens in total.

---

## Architecture

All three agents use the same pipeline. Each step is one call to Claude, and the output of one step becomes part of the input to the next. This pattern is called **prompt chaining**.

```
 ┌──────────────────────────────┐
 │  INPUT VARIABLES (top of file)│   JOB_DESCRIPTION, RESUME, CANDIDATE_ANSWERS
 └──────────────┬───────────────┘
                │
                ▼
 ┌──────────────────────────────┐
 │ STEP 1: Extract skills        │   one Claude call -> numbered skill list
 └──────────────┬───────────────┘
                │  skill list is passed forward
                ▼
 ┌──────────────────────────────┐
 │ STEP 2: Analyse per skill     │   rate / compare / write questions
 └──────────────┬───────────────┘
                │  results are passed forward (where needed)
                ▼
 ┌──────────────────────────────┐
 │ STEP 3 / FINAL: Summarise     │   plan, score, verdict or probing note
 └──────────────┬───────────────┘
                ▼
 ┌──────────────────────────────┐
 │ TOTAL TOKEN USAGE             │   input + output tokens across all calls
 └──────────────────────────────┘
```

**Inside every Claude call (`ask_claude` helper):**

```
instructions ──► system prompt  ─┐
                                  ├──► client.messages.create(model, max_tokens, ...)
message      ──► user message   ─┘                │
                                                  ▼
                         keep only blocks where block.type == "text"
                         add usage to the running token totals
                         flag a refusal or a cut-off answer (stop_reason)
                                                  │
                                                  ▼
                                         plain-text answer
```

### Tech stack
| Part | Choice |
|---|---|
| Language | Python 3 |
| AI library | `anthropic` (official Anthropic Python SDK) |
| Model | `claude-haiku-5-5`, which is fast and low-cost, suited to short structured text tasks |
| Secrets | `python-dotenv` loads `ANTHROPIC_API_KEY` from a `.env` file |
| Interface | Terminal output with clear headers for each step |

---

## Design decisions

| Decision | Why |
|---|---|
| **Data in clearly marked variables at the top of each file** | A recruiter can paste in a new job description or resume without reading any code. |
| **One shared `ask_claude()` helper** | All calls share the same settings, token tracking and error checks, so the step code stays short and readable. |
| **Steps chained, not one giant prompt** | Each step has one job, which makes each output easier to check. Step 1's skill list keeps Step 2 anchored to the real requirements. |
| **System prompt for the rules, user message for the material** | Instructions are kept separate from the pasted text, so the pasted content is treated as data to analyse. |
| **Exact output formats spelled out in the prompt** | Reports look the same on every run, so they're easy to scan and compare. |
| **Strict evidence rules** | Ratings must quote the candidate or resume, and buzzwords without a story don't count. This cuts down on made-up or generous scoring. |
| **Story-based questions, not definitions** | Asking "tell me about a time…" shows real experience. A definition can be memorized. |
| **`max_tokens` on every call, no `temperature`** | `max_tokens` caps how long each answer can be. `temperature` is left out because current Claude models don't accept it. |
| **Only `text` blocks are printed** | Claude may also return internal thinking blocks. The recruiter only sees the final answer. |
| **Refusal and length-limit checks** | If Claude declines or runs out of room, the output says so instead of failing silently. |
| **Total token usage printed at the end** | Makes the cost of each run visible. |
| **API key kept in `.env`** | The secret never appears in the code. |
| **Plain-English comments throughout** | The code works as a learning resource for beginners. |

---

## How to run

1. Install the packages (one time only):
   ```bash
   pip3 install anthropic python-dotenv
   ```
2. Create a file named `.env` in this folder containing:
   ```
   ANTHROPIC_API_KEY=your-key-here
   ```
3. Paste your own data into the variables at the top of the agent you want, or keep the sample data.
4. Run an agent from this folder:
   ```bash
   python3 screening_agent.py
   python3 resume_gap_agent.py
   python3 question_bank_agent.py
   ```

> Keep `.env` private. If this folder goes on GitHub, add `.env` to a `.gitignore` file first.

---

## Skills demonstrated
- Breaking a recruiting workflow into clear, testable AI steps (prompt chaining)
- Writing prompts with roles, strict rules and fixed output formats
- Designing guardrails against hallucination and buzzword inflation
- Using the Anthropic API: models, system prompts, `max_tokens`, content blocks, stop reasons and token usage
- Handling secrets safely with environment variables
- Writing code that non-engineers can read and use
# AI-recruiting-toolkit
