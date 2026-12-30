# Okta (2026): plain rules for new places, networks and devices

**Full reference:** Okta (2026) *About behavior types*, *About Behavior Detection* and *About Okta ThreatInsight*, Okta documentation (Classic Engine). Available at:
1. https://help.okta.com/en-us/content/topics/security/behavior-detection/type-behavior-detection.htm
2. https://help.okta.com/en-us/content/topics/security/behavior-detection/about-behavior-detection.htm
3. https://help.okta.com/en-us/content/topics/security/threat-insight/about-threatinsight.htm

**Opened:** 30 December 2026, the web pages
**Read:** all three pages completely
**Used by card:** R2, R3, R5

## In short
Okta runs the login page of many companies. Its behaviour checks are simple yes-or-no rules: is this country, network or device new, compared with the user's last logins? A "yes" may lead to a second proof, never straight to a block. A separate service watches for bad addresses and can block them before the password is checked. No test results are given.

## What they did
- **Data:** the user's own last successful logins. The address service looks at login requests to all Okta customers (page 3).
- **Thefts:** not said in the source.
- **Method:** rules with a look-back number that the customer can change. The address service "analyzes data"; how is not explained.
- **Test:** none shown.

## What the source says
The page number means the link above.

| Finding | Number | Page |
|---|---|---|
| New **country** | not in the last 10 successful logins | 1 |
| New state / city / place outside 20 km | last 15 / 20 / 20 | 1 |
| New device | last 20 | 1 |
| New address, new **network** (ASN) | last 50 each | 1 |
| Too fast between two logins | faster than 805 km/h (500 mph) | 1 |
| An example: ask for a second proof if the country changes, but not if only the city changes | not a number | 1 |
| You cannot refuse a login because of these rules. "This limitation helps to prevent legitimate users from being locked out" | not a number | 2 |
| Map data of addresses is refreshed weekly by another company | weekly | 2 |
| Address service: a potentially bad address can be refused **before** the login; Okta calls the effect on users "Low" | no measurement | 3 |
| It "can't guarantee 100%" detection; own address ranges can be left out | not a number | 3 |

## How far can we trust it?
- **Limits the authors name:** no complete protection (page 3).
- **Limits we see:** a company describes its own product. No reasons for 10, 15, 20 or 50, no catch rate and no false alarms. Not said on these pages: what happens for a user with fewer logins than the look-back number.

## What we learn for version 3
- **Use:** plain rules are used in a real, large product. That makes a rule a fair competitor, not a straw man.
- **Use:** answer an alarm with a second proof, not with a block. An honest traveller then loses a little time, not the account.
- **Avoid:** rules on addresses and cities alone; they change often.
- **Against our plan:** these rules ask "new for **this person**", while our specialist 1 asks "rare for **everybody**". No page shows that ours is better.
- **Still open:** how long a bad address stays on Okta's list.

This part is our own thinking, not the source's.

## Added for card R5 (new people)
Read on 30 December 2026: the start of the same page for Okta's newer product (Identity Engine), https://help.okta.com/oie/en-us/content/topics/security/behavior-detection/about-behavior-detection.htm

- "New country" there means: not the source of an earlier successful login, checked against the last 10. Read literally, everything is new at a first login. See the next points for what Okta does then.
- Okta's page *Risk scoring* (https://help.okta.com/oie/en-us/content/topics/security/security_risk_scoring.htm, read by the reviewer): the risk engine "automatically identifies all new user sign-on attempts as "high" risk events". Each later successful login adds to the user's baseline. The customer decides what "high" leads to, for example a second proof.
- Okta's support article *How to Configure Behavior Detection* (updated 5 March 2026, https://support.okta.com/help/s/article/How-to-configure-Behavior-Detection?language=en_US): a behaviour "is considered new until a successful login is performed".
- You cannot refuse access because of these checks; only a failed second proof does that.
- **Use:** if a first login must be treated as unusual, the cost should be a code, not a locked door.
