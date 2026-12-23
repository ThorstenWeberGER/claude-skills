# Finding root causes

Two rounds without a gain mean your idea of the cause is wrong. Stop editing and find out what really happens.

## For each remaining failure

1. **Reproduce it** in the smallest setting that still fails. If it does not come back, build it three more times. A failure that comes and goes needs a different fix from a constant one.
2. **Locate it.** Follow the builder's steps back from the failure and ask where it first went wrong:

| Where | Sign | Typical fix |
|---|---|---|
| The skill says something wrong | Builder followed the advice and it broke | Remove or correct the advice |
| The skill says it, but it was not read | The file was never opened | Move it, or state when to open it |
| It was read and ignored | Builder opened it and did otherwise | Give the reason, remove the conflicting line, or script it |
| The skill is silent | Different runs chose differently | Add the decision and its reason |
| The tool behaves unexpectedly | Same steps by hand also fail | Workaround in a script, documented once |
| The test is wrong | Result is fine when you look yourself | Fix the check, grade all versions again |

3. **Prove it.** Switch the suspected cause on and off and keep all else equal, or compare with a working case that differs in one point. If the failure does not follow the switch, that was not the cause.
4. **Look for the same cause elsewhere.** One cause often explains several failed checks.
5. **Write it down:** failure, cause, proof, fix, checks that should change.

Example: a dashboard went blank after "Clear all". The skill advised a preselected filter value. With the preselection, the page went blank; without it, it did not. The fix was to delete the advice. Adding a warning would have kept the fault.

Show the user the list and get an OK for the next round. If you cannot prove a cause, say so and call the fix an attempt.
