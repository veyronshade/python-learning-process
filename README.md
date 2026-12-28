# Python Learning Process

This repository documents my Python learning alongside my cybersecurity roadmap.

Python is not my end goal; I am learning it as a supporting skill for security work and, later, SOC automation. The repository intentionally keeps early exercises alongside cybersecurity-linked mini-projects so the progression is visible rather than rewritten after the fact.

---

## Current Mini-Projects

### IPv4 Octet Validator
A beginner Python program that checks whether four integers can form a syntactically valid IPv4 address by validating each octet against the 0–255 range.

[Open the IPv4 Octet Validator](mini-projects/ipv4_octet_validator/README.md)

**Why it matters:** this was built while reinforcing IPv4 addressing, so it connects Python control-flow practice to the networking concepts I was studying at the same time.

### Router Configuration Parser
A beginner Python script that reads a mock router configuration file and extracts IPv4 addresses.

[Open the Router Configuration Parser](mini-projects/router_config_parser/)

**Why it matters:** connects Python file handling and string manipulation to router configuration information and IPv4 addressing.

### Authentication Log Parser
A beginner Python script that filters failed authentication events for a specified username, extracts associated source IP addresses and counts failed login attempts.

[Open the Authentication Log Parser](mini-projects/auth_log_parser/)

**Why it matters:** connects Python programming to authentication-log processing and basic SOC-related analysis.

---

## Current Repository Structure

- `Day 1-3`, `Day 4`, `Day 5` — chronological Python learning
- `Test-of-Day 1-3` — self-testing / reinforcement
- `mini-projects` — small projects tied to learning concepts
- `rock-paper-scissors` — beginner logic practice
