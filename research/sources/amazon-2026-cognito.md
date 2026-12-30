# Amazon (2026): Cognito watches two weeks before it acts

**Full reference:** Amazon Web Services (2026) *Working with adaptive authentication* and *Advanced security with threat protection*, Amazon Cognito Developer Guide. Available at:
1. https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html
2. https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html

The pages show no date of their own; 2026 is the year we opened them.
**Opened:** 30 December 2026, the web pages
**Read:** page 1 completely. Of page 2 only the paragraphs about learning time, audit mode and logs
**Used by card:** R5

## In short
Cognito is a login service for apps. It gives every login a risk level and the app owner chooses what happens at each level. Amazon advises to only watch for two weeks before acting, so that the service can learn. What it does at the first login of one person is not said.

## What they did
- **Data:** not said in the source.
- **Thefts:** not said in the source.
- **Method:** a risk score from address, browser and device, and distance from other logins (page 1). The formula is not given.
- **Test:** none shown.

## What the source says
The page number means the link above.

| Finding | Number | Page |
|---|---|---|
| Watch first, act later: "audit mode" | "two weeks" before enabling actions | 2 |
| Why: the service can "learn the usage patterns of your app users", and the owner can correct it | | 2 |
| Four levels: high, medium, low, no risk | | 1 |
| Four answers for each level: let in, ask for a second proof if there is one, always ask, block | | 1 |
| Marking a login as "valid" or "invalid" changes the risk of later similar logins | not a number | 1 |

## How far can we trust it?
**The authors say:** nothing about limits on these parts of the pages.

**We see:** a company describes its own product. No catch rate, no false alarms, no reason for two weeks. The two weeks are for the *whole app*, not for each new user.

## What we learn for version 3
- **Use:** keep "how risky" and "what happens then" apart. A new person's unusual login can lead to a code instead of a block.
- **Avoid:** saying "Amazon waits two weeks for each new user". The page does not say so.
- **Against our plan:** none found.
- **Still open:** what Cognito does at a first login.
