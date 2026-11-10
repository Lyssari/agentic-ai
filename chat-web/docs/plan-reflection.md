## Notes Table

|One-Shot Planned | One Big Prompt | Small Steps |
|-----------------|----------------|-------------|
|Chats Used | Codex, single prompt | Codex, 12 Chats |
|Files Changed | main.py, static/index.html, static/style.css, static/app.js, docs/log.md | main.py, static/index.html, static/style.css, static/app.js, docs/log.md, docs/page-plan.md |
|Page Checks PasSed (of 8) | 8/8 | 8/8 |
|Problems Found | Agent changed log.md which was an extra file changed that wasn't required | Extra files changed: page-plan.md and log.md. Step 1 check could not be fully completed until step 2 created the page. Couldn't test <i>hi</i> until reply was created in step 6. |
|Rough Time Spent | 20 minutes | 107 minutes |

### What Planning Did For Me (Bought & Cost)

Planning cost more in chats and time in exchange for better organization, testable steps and clarity in the program.  My plan broke the project into small steps with testable measures so that I could do verification at each step instead of all at the end.  I was able to edit the plan for clarity and verification steps which helped to ensure the code did exactly what I wanted to do to meet the goal and constraints defined.  The planned version required 12 chats while the one-shot version used a single prompt.  Both programs achieved the same result with all 8 checks passing and the reequired routes remaining as specified.  The one shot plan was much quicker in being able to complete the program in roughly 20 minutes while the planned one took much longer at over 100 minutes.  It would cost more initially for the Small Steps version in the cost of promps and time that it took.  However, if the one-shot plan missed anything, it would cost more in time and prompts to start over from the beginning to specify more clarifying points or to go back after the fact and apply edits to fix something.  A good time to skip the plan and just prompt would be when on a limited budget with a time restraint and for more simple coding that wouldn't need testing done throughout the process.  Planning would be beneficial for larger or more complex projects where missing a step could require significant rework as added checkpoints and verification steps help catch problems earlier on.