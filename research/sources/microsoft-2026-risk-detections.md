# Microsoft (2026): how its login protection treats far-away logins and bad addresses

**Full reference:** Microsoft (2026) *What are risk detections?*, *Simulate risk detections* and *Provide risk feedback*, Microsoft Entra ID Protection documentation, and *Anomaly detection policies*, Microsoft Defender for Cloud Apps documentation. Available at:
1. https://learn.microsoft.com/en-us/entra/id-protection/concept-identity-protection-risks (last updated 18 December 2026)
2. https://learn.microsoft.com/en-us/entra/id-protection/howto-identity-protection-simulate-risk (28 May 2026)
3. https://learn.microsoft.com/en-us/entra/id-protection/howto-identity-protection-risk-feedback (7 August 2025)
4. https://learn.microsoft.com/en-us/defender-cloud-apps/anomaly-detection-policy (22 December 2026)

**Opened:** 30 December 2026, the web pages
**Read:** pages 1, 2 and 3 completely. Of page 4 only the parts on learning time, impossible travel, infrequent country, addresses, sensitivity and scope
**Used by card:** R2, R3, R5

## In short
Microsoft checks logins at companies all over the world. It has separate checks for "far away and too fast", "new country for this user", "unfamiliar details" and "bad address". Each has ways to keep honest travellers and VPN users out, such as places other colleagues use. The pages explain the ideas, but give no test results.

## What they did
- **Data:** not said in the source, beyond "past activity" of users and organisations.
- **Thefts:** not said in the source.
- **Method:** a mixture of rules, learning and lists of bad addresses. The formulas are not given.
- **Test:** none shown. This is product text, not a study.

## What the source says
The page number means the link above.

| Finding | Number | Page |
|---|---|---|
| **Atypical travel:** two logins far apart, where at least one place may also be unusual for the user, compared with the travel time | no number | 1 |
| It uses machine learning to remove false alarms: familiar devices, and VPNs "used by other users in the directory" | no number | 2 |
| It waits for some history first | 14 days or 10 logins | 2 |
| **Unfamiliar sign-in properties:** looks at address, network, place, device and browser. It is switched **off** for new users while it learns | at least five days; longer if needed; can start again after a long pause | 1 |
| A VPN alone is not enough to set off this check | not a number | 2 |
| **Impossible travel:** ignores VPNs and places that other people in the organisation use often | learns 7 days | 4 |
| Places are compared by country. No alarm for two logins in the same **or a bordering** country | not a number | 4 |
| **Infrequent country:** a place the user did not visit recently or ever; a person who travels a lot can be left out by hand | not a number | 4 |
| **Malicious IP address:** based on many failed logins with wrong passwords, or on other lists; sometimes on "previous malicious activity" | no limit and no fading time given | 1 |
| For the check on suspicious addresses: learning is used to reduce false alarms from "mis-tagged IP addresses that are widely used by users in the organization" | not a number | 4 |
| Some checks run at once, others later: impossible travel, new country and malicious address are "offline" | an atypical travel test shows up in the report after 2 to 4 hours | 1, 2 |
| People can confirm "compromised" or "safe". "Safe" should make similar logins not risky in the future | not a number | 3 |

## How far can we trust it?
- **Limits the authors name:** the machine learning is complex, so a test may not set off the alarm (page 2). With old login methods there is little data to reduce false alarms (page 1).
- **Limits we see:** a company describes its own product. No catch rate, no false-alarm rate, no reason for the 10 logins or 14 days. Companies have colleagues in one directory; our website has strangers. Pages can change.

## What we learn for version 3
- **Use:** "rare for everybody" does the same job as Microsoft's "places other users use": a holiday country or VPN that many honest people use becomes normal by itself.
- **Use:** treat the country, not the city. City and region in our file are not real anyway.
- **Use (specialist 2):** a clue for bad networks should be weaker where many honest people log in. That is what a share does and a plain count does not.
- **Avoid:** travel speed. In our file countries were assigned at random, so distances mean nothing.
- **Against our plan:** Microsoft uses no single far-away rule: it adds the person's own history, and it waits for history. We must score people without any.
- **Still open:** how many honest travellers are stopped, and how long an address stays bad.

This part is our own thinking, not the source's.

## Added for card R5 (new people)
Read again on 30 December 2026: on page 1 the parts on atypical travel and unfamiliar sign-in properties; on page 2 the paragraph on atypical travel.

- Newly created users are in a "learning mode". During that time the check for unfamiliar details is **turned off**, at least five days, longer if needed (page 1).
- A person who was away for long can go back into learning mode (page 1).
- Atypical travel waits for 14 days or 10 logins (page 2).
- **Use:** not enough history means: do not judge by habits. Other checks (bad address) stay on; they need no habits. The last half sentence is our reading: only this one check is described as turned off.
- **Against our plan:** in our data a pause for new people would switch off the habits check for most victims: 29 of 34 had fewer than 10 earlier logins. A pause is simple and kind to honest people, but it opens a door.
- **Still open:** how many thefts happen in learning mode. Not said in the source.
