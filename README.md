# Arduino Code Reviewer

## Problem
Beginners struggle to find and fix errors in Arduino code.

## Workflow
Paste a sketch into an AI chat with a review prompt, then check
the answer against the known error.

## Prompts
V1: Check this Arduino code and tell me the errors:

V2: You are an Arduino code reviewer for beginners.
Review the code below. For each real error, give:
line, problem, why it matters, corrected line.
Do not report style preferences or optional tips.
If the code is correct, reply only "No errors found".

## Results
V1: 10/10
V2: __/10 (testing in progress)

## Failures
Test 03 (V2): found the pinMode error, but falsely reported
a missing closing brace.

## Risks and checks
AI can invent errors. I checked each answer against the known
error. Passwords and Wi-Fi keys should not be pasted into AI.

## Sample input and output
(add the test02 code and the AI's answer)


