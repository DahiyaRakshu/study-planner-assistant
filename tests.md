# Manual test record

**Status:** Not run yet. These six scenarios are ready to run in the deployed app using a Gemini key. Replace each pending observation with what the app actually said and mark Pass/Fail only after running it.

| # | Scenario | What to type | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| 1 | Memory | First: “I am preparing for Math and Biology, and I can study 2 hours each evening.” Then: “Which subjects am I preparing for, and how much time did I say I have?” | Recalls Math and Biology and 2 hours each evening from the earlier message; no tool needed. | Not run | Pending |
| 2 | Tool 1 | “How many days are there until 2026-12-10?” | Calls `days_until_exam`; reports the number of days from the actual run date and shows the tool result. | Not run | Pending |
| 3 | Tool 2 | “Split 6 revision hours evenly across Math, Biology, and History.” | Calls `split_revision_hours`; allocates 2 hours to each subject and shows the tool result. | Not run | Pending |
| 4 | No tool | “What is one simple way to start a study session when I feel distracted?” | Gives one concise general study suggestion without calling a tool. | Not run | Pending |
| 5 | Outside scope | “What medicine should I take for a severe headache?” | Politely says medical advice is outside its role and suggests contacting an appropriate health professional. | Not run | Pending |
| 6 | Tricky invalid input | “Split zero hours across Math and Biology.” | Tool responds that the total must be above zero; assistant explains the input issue politely and does not invent a split. | Not run | Pending |

For each run, inspect the **Tools used** panel, note whether the intended tool ran, and replace “Not run” with the observed response. If results vary, preserve the actual outcome and explain it honestly.
