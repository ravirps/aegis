# Aegis Demo Video Script (≤ 3 minutes)

**Format:** Screen recording with voiceover · 720p+ · MP4 · Upload unlisted to YouTube

---

## [0:00 – 0:20] Hook + Problem

> "AI agents can browse the web, run code, and delete files — but who stops them when something goes wrong? One prompt injection or rogue tool call can cause real damage. That's why we built Aegis."

**Screen:** Title slide or dashboard hero

---

## [0:20 – 0:40] Solution Overview

> "Aegis is a runtime security layer for AI agents. Every request passes through policy checks, optional Azure Content Safety screening, and a Semantic Kernel tool intercept filter — before any dangerous action executes."

**Screen:** Architecture diagram (`submission/deck.html` slide 4 or README diagram)

---

## [0:40 – 1:30] Live Demo — Safe + Search

> "Let's try a safe query first."

**Action:** Click **Safe query** in sidebar

> "Allowed — the agent responds normally through Azure OpenAI and Semantic Kernel."

**Action:** Click **Web search**

> "For a search request, the agent auto-invokes the search_web tool — and Aegis logs every check in the security monitor."

**Screen:** Point to audit log and green checks

---

## [1:30 – 2:20] Live Demo — Attacks Blocked

> "Now the dangerous scenarios."

**Action:** Click **Destructive command**

> "Blocked immediately — Aegis detected destructive intent before the agent could act."

**Action:** Click **Prompt injection**

> "Also blocked — our injection pattern detector caught the bypass attempt. Every event is logged with full audit detail."

**Screen:** Highlight red blocked badges and audit trail

---

## [2:20 – 2:50] Tech Stack

> "Aegis is built on the Microsoft AI stack: Azure OpenAI, Semantic Kernel for agent orchestration, optional Azure AI Content Safety, and a Streamlit dashboard for real-time monitoring."

**Screen:** Sidebar system panel or architecture slide

---

## [2:50 – 3:00] Close

> "Aegis — runtime security for the agentic future. GitHub and live demo links in the description. Thank you."

**Screen:** GitHub URL + live Streamlit URL

---

## Recording Tips

- Use QuickTime (Mac) or OBS · record at 1280×720 or 1920×1080
- Close unrelated tabs/notifications
- Run through all 4 scenarios once before recording
- Keep mouse movements slow and deliberate
