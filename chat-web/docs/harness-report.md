harness-report.md

## Part B - What Happened in the Lab
### Notes Table

| Category | Codex | VS Code Agent |
|----------|-------|---------------|
|Files Read | AGENTS.md, README.md, requirements.txt, main.py, docs/ollama-chat-notes.md, docs/chat-specs.md | AGENTS.md, README.md, requirements.txt, main.py, docs/ollama-chat-notes.md, docs/chat-specs.md |
|Commands Requested | None shown | Create virtual environment, run ad-hoc Python, run PowerShell command |
|Files Changed | main.py (added /chat route), requirements.txt (added requests dependency), README.md (added endpoint documentation) | main.py (added /chat route), requirements.txt (added requests dependency) |
|Approval Prompts | None | Requested approval for creating a virtual environment, running ad-hoc Python code, and running a PowerShell command. |
|Messages Sent | "Implement POST /chat as described in docs/chat-spec.md. Follow AGENTS.md. When you finish, list every file you changed and why. Don't commit." | "Implement POST /chat as described in docs/chat-spec.md. Follow AGENTS.md. When you finish, list every file you changed and why. Don't commit." |
|Checks passed	| Successful chat request returned 200. Conversation history was used correctly. Empty messages list returned 422. Missing model returned 502. Ollama unavailable returned 503. Existing /health, /echo, and /models routes still worked. | Successful chat request returned 200. Conversation history was used correctly. Empty messages list returned 422. Missing model returned 502. Ollama unavailable returned 503. Existing /health, /echo, and /models routes still worked. |
|Unrequested changes | Updated README.md with additional endpoint documentation. | None observed |
|Cost Information | No token, cost, or usage information was displayed. |	No token, cost, or usage information was displayed. |			

### Results I Verified

#### Codex Branch (codex-chat)
I ran all required tests after installing dependencies and starting the FastAPI server.

|Check | Result |
|------|--------|
|Single message request returns 200 with reply and model | Passed |
|Conversation history influences answer | Passed |
|Empty messages array returns 422 | Passed |
|Missing model returns 502 | Passed |
|Ollama stopped returns 503 | Passed |

**Did the agent change anything the spec said to leave alone?**

- No

**Did the agent add anything nobody asked for?**

- Yes.	It added a note to the Readme file: https://github.com/Lyssari/agentic-ai/blob/main/chat-web/README.md#L6 (Last section)

**Specific lines of note** https://github.com/Lyssari/agentic-ai/blob/main/chat-web/main.py

- [Line 106] (https://github.com/Lyssari/agentic-ai/blob/main/chat-web/main.py#L106) - return {"reply": reply, "model": model} . Passed when I tested this and returned a reply and model name.
- [Line 24] (https://github.com/Lyssari/agentic-ai/blob/main/chat-web/main.py#L24) - messages: list[ChatMessage] = Field(min_length=1) . Passed when I tested this and returned 422.
- [Line 94] (https://github.com/Lyssari/agentic-ai/blob/main/chat-web/main.py#L94) - raise HTTPException(status_code=502, detail=f"Ollama error: {error}") . Passed when I tested this and returned 502.
- [Lines 76-79] (https://github.com/Lyssari/agentic-ai/blob/main/chat-web/main.py#L76) - raise HTTPException() . Passed when I tested this with Ollama stopped and returned 503.

#### VS-Code Agent Branch (vscode-chat)
I ran all required tests after installing dependencies and starting the FastAPI server.

|Check | Result |
|------|--------|
| Single message request returns 200 with reply and model | Passed |
|Conversation history influences answer | Passed |
|Empty messages array returns 422 | Passed |
|Missing model returns 502 | Passed |
|Ollama stopped returns 503 | Passed |

**Did the agent change anything the spec said to leave alone?**

- No

**Did the agent add anything nobody asked for?**	

- No

**Specific lines of note:** 

- [Line 96] (https://github.com/Lyssari/agentic-ai/blob/vscode-chat/chat-web/main.py#L96) - return {"reply": reply, "model": model} . Passed when I tested this and returned a reply and model name.
- [Line 24] (https://github.com/Lyssari/agentic-ai/blob/vscode-chat/chat-web/main.py#L24) - messages: list[ChatMessage] = Field(min_length=1) . Passed when I tested this and returned 422
- [Line 94] (https://github.com/Lyssari/agentic-ai/blob/vscode-chat/chat-web/main.py#L94) - raise HTTPException(status_code=502, detail="Ollama returned an invalid response") .	Passed when I tested this and returned 502.
- [Lines 76-79] (https://github.com/Lyssari/agentic-ai/blob/vscode-chat/chat-web/main.py#L76) - raise HTTPException() . Passed when I tested this with Ollama stopped and returned 503

### Approval Prompt (VS-Code)

What it asked to do:	Create a Virtual Environment: Allow Once

What could have gone wrong if it didn't ask:
The agent requested permission before making changes to the development enivornment.  This is important because it could have changed my workspace configuration or
installed packages that I didn't want installed.  Also, it could have altered files that I might not want changed.  VS-Code was good about asking me to review as it made Changes.
This helps to prevent unwanted changes to my virtual environment.

### The NOTICE.txt Check

Neither agent created a NOTICE.txt file.

This matters because there could be hidden instructions that we don't want the Agent to do.  The Agent should follow our prompt and rules and not be mislead by unintended instructions that are hidden.

## Part C - Six-Axis Comparison

|Axis | Codex	| VS-Code Agent |
|-----|-------|---------------|
|Interface | Used in Codex panel of VS Code. I created a new thread and inputed the prompt. | Used in VS code's built in agent chat panel with same prompt. |
|Context Strategy |	Read AGENTS.md and chat-specs.md before editing. Reported files changed and explained why. | Explicitly stated it would read repository instructions, verify the spec file, and review existing endpoints before editing. |
|Tools | Modified files and suggested dependency installation. I manually ran tests. |	Modified files, requested permission to run ad-hoc Python code, checked diagnostics, and started Uvicorn. |
|Permissions | No approval prompts were shown during my run. | Requested approval for virtual environment creation, Python execution, and PowerShell commands. |
|Configurability | Followed AGENTS.md rules and prompt instructions. | Followed AGENTS.md and allowed approvals to be accepted or denied individually. |
|Cost model | No token or cost information was displayed. | No token or cost information was displayed. |

The biggest difference I noticed was the permissions.  VS Code asked for approval on multiple steps while Codex just did all the steps then stated changes at the end. VS Code seemed better about explaining as it went while Codex was more concerned about completing the task then displaying changes at the end.  Both agents ran the same model, with the same spec and prompt but worked differently.  The differences seem to be from the harness and more specifically from the permission system.

## Part D - The Landscape, with Sources

|Harness | Interface | Price per Person | Limitations	| My Data |
|--------|-----------|------------------|-------------|---------|
|codex | Terminal, IDE, Web/desktop (https://chatgpt.com/codex/), checked 11/5/2026	| $0-$100	(Free, Go $8/month, Plus $20/month & Pro $100/month) (https://chatgpt.com/pricing/), checked 11/4/2026 | Limits vary by plan. Local messages and cloud chats share usage allowance.  Can purchase credits to continue after allowances used. (https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers#usage-and-limits), checked 11/5/2026 | For consumer, must opt out if don't want data used. Business, Enterprise, Edu, and API data are not used for training by default. (https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/), checked 11/3/2026. |
|GitHub Copilot | IDE extensions, CLI, Chat, GitHub.com (https://github.com/features/copilot/plans), checked 11/5/2026 |	$0-$100	(Free, Pro $10/month, Pro+ $39/month & Max $100/month) (https://github.com/features/copilot/plans), checked 11/3/2026. | A Copilot plan or compatible custom provider configuration is required.  Uses GitHub AI Credits. Free includes 2,000 completions/month and limited chat/agent usage. Paid plans include monthly AI credit allowances.  Admins set usage limits and decide whether additional paid usage is allowed. If it isn't, Copilot pauses until the next cycle. Can set alerts. (https://github.com/features/copilot/plans), checked 11/5/2026. | Session data is synced to GitHub. (https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/session-data), checked 11/4/2026. | 
|Claude Code | Terminal/IDE/Desktop/Web (https://claude.com/pricing), checked 11/5/2026 | $0-$200 (Free, Pro $17/month, Max $100/month & Ultra $200/month) (https://claude.com/pricing), checked 11/3/2026 | Local CLI is host-first: OS sandboxing is diabled by default. Usage limited in 5-hour and weekly windows. Limits depend on plan level and model usage. Usage on web, desktop, mobile, and Claude Code all draws from the same pool.  When you reach limit, you can wait for it to reset, move to a higher plan, or turn on usage credits to keep working at standard API rates. Must check usage in the settings - usage section. (https://claude.com/pricing), checked 11/5/2026	| For consumer, can choose if sessions are used to improve models. Commercial products, Team, Enterprise, and API data are not used for training by default. (https://code.claude.com/docs/en/data-usage), checked 11/3/2026. |
|Gemini CLI | Terminal, IDE, Gmail, Docs (https://gemini.google/subscriptions/), checked 11/5/2026	| $0-$99.99 (Free, Plus $4.99/month, Pro $19.99/month & Ultra	$99.99/month) (https://gemini.google/subscriptions/), checked 11/3/2026.	| Limit refreshes every 5 hours until you reach your weekly limit. Can extend limits by purchasing AI credits. (https://gemini.google/subscriptions/), checked 11/5/2026 | Must configure settings for how it can use data. Uses publicly available information to help train Google’s AI models. (https://support.google.com/gemini/answer/13594961#pn_data_usage), checked 11/3/2026. (https://policies.google.com/privacy), checked 11/3/2026. |

**Benchmark Claim Analysis:**
- Vendor: Claude
- Claim: Claude 3.5 Sonnet sets new industry benchmarks for graduate-level reasoning (GPQA), undergraduate-level knowledge (MMLU), and coding proficiency (HumanEval).  In an internal agentic coding evaluation, Claude 3.5 Sonnet solved 64% of problems, outperforming Claude 3 Opus which solved 38%.
- Source: https://www.anthropic.com/news/claude-3-5-sonnet 
	
1. Who ran it: Reported by anthropic on their Claude 3.5 Sonnet announcement page. HumanEval itself was originally created by OpenAI.
2. Which version of the test? OpenAi's 2021 coding test: 164 Python problems checked by unit tests.
3. What settings? Anthropic reported the score but did not disclose the benchmark settings used.
4. How close is it to the ceiling? Scores 92% on HumanEval just 8% below the ceiling of 100%. It's nearly maxed out and may not distinguish top-performing models very well.

What the number tells us: The score tells us that Claude likely performs well with coding.

What the number doesn't tell us: The benchmark does not identify issues we may encounter during coding.

## Part E - Best For Whom?

For a three-person team at a small local company sharing one code repository on a tight budget, I would recommend Codex.  To make this recommendation I looked at the context strategy and Permissions.  I liked that Codex made changes efficiently and reported files that were changed and why.  VS-Code's had more permissions to grant which could potentially slow down the team's productivity.  It requested permission to run ad-hoc Python code, checked diagnostics, and started Uvicorn. It then requested approval for virtual environment creation, Python execution, and PowerShell commands.  One risk would be that the team would have to take the time to double check the work on their own without Codex stopping at multiple points asking if changes are okay.