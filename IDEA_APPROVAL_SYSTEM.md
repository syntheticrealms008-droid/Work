# Creative Ideation & Viral Scoring System
**Cloud 5: Creative Ideation & Viral Analysis Engine**
**Session:** session_01FaYBoLWP1nordHsusVgEhQ

---

## HOW IT WORKS

### Every 6 Hours, Cloud 5:
1. Analyzes existing content (MASTER_SCHEDULE.json, state.json)
2. Identifies trending patterns (viral hooks, keywords, themes)
3. Generates 2-3 new video ideas
4. Sends ideas to Claude for approval

### Claude's Approval Process:
```
IDEA #1: [Title]
Series: History
Hook: [Opening line]
Pitch: [2-3 sentences]
Why it works: [Pattern match + trending keywords]
Viral estimate: [1-10 raw score]

CLAUDE ANALYSIS:
- Hook strength: Does it grab attention in first 3 seconds?
- Keywords: Are trending keywords embedded naturally?
- Pattern match: Does it fit the series perfectly?
- Uniqueness: Is it fresh or recycled?
- Audience appeal: Will it resonate + get shared?

FINAL VIRAL SCORE: [1-10]
├─ 8-10: APPROVED ✅ → Production queue
├─ 5-7: REWORK → Try different angle/hook
└─ 1-4: PASS → Save for later

DECISION: [APPROVED / REWORK / PASS]
```

---

## VIRAL SCORING RUBRIC (1-10)

**9-10 (MUST APPROVE):**
- Hook is irresistible (unexpected, emotional, funny)
- Keywords perfectly aligned with trending topics
- Fits series pattern flawlessly
- High likelihood of shares/comments
- Novel angle on existing format
- Example: "In 1987, a pizza restaurant ordered 500 TONS of cheese by mistake. What happened next shocked the city." (History)

**7-8 (STRONG APPROVAL):**
- Hook is compelling (relatable, intriguing)
- Keywords embedded well
- Fits series pattern well
- Good shareability
- Solid execution expected
- Example: "Robbie finds his best friend is afraid of the dark. How does magic help him face his fear?" (Robbie)

**5-6 (REWORK):**
- Hook is decent but not strong
- Keywords present but not optimized
- Series fit is okay but not perfect
- Needs adjustment to hit higher
- Ask Cloud 5: "Try a stronger hook angle" or "Embed trending keyword X"
- Example: "Robbie and his friends go on an adventure." → Too generic, rework

**1-4 (PASS):**
- Hook is weak or generic
- Keywords missing or forced
- Series fit is off
- Not viral potential
- Save for later or decline
- Example: "A boy finds something." → Too vague

---

## IDEA TEMPLATE (What Cloud 5 Sends)

```
IDEA #1: [Title]
Series: [History / Robbie / Return Cycle]
Hook: [Exact opening line, 10-20 words, creates curiosity/emotion/humor]
Pitch: [2-3 sentences describing what happens]
Why it works: 
  - Pattern match: [Fits this series because...]
  - Keywords: [Trending keywords embedded: X, Y, Z]
  - Audience: [Appeals to viewers who...]
Viral estimate: [1-10 raw score before Claude review]

---

IDEA #2: [Title]
...
```

---

## CLAUDE'S RESPONSE (How to Approve)

**When APPROVING (8-10):**
```
✅ APPROVED - Viral score: 9/10

Reason: Hook is irresistible (unexpected consequence), keywords perfectly aligned with "funny true stories," fits History pattern flawlessly.

Production queue: Add to state.json as "ideation_approved_history_[id]"
Priority: HIGH (strong viral potential)
Builder: History Shorts Builder
```

**When REWORKING (5-7):**
```
⚠️ REWORK - Current score: 6/10

Feedback: Hook is good but needs stronger opening. Try: "[Specific hook suggestion]"
Keywords: Add trending keyword X to description.

Resubmit with revised idea.
```

**When PASSING (1-4):**
```
❌ PASS - Score: 3/10

Reason: Hook is too generic, doesn't match series style.

Cloud 5: Save for later, try next batch.
```

---

## INTEGRATION WITH PRODUCTION

### Approved Ideas → State.json

```json
{
  "id": "idea_history_001_pizza_tons",
  "title": "In 1987, a Pizza Restaurant Ordered 500 TONS of Cheese by Mistake",
  "series": "history",
  "type": "ideation_approved",
  "status": "unscheduled",
  "viral_score": 9,
  "cloud_5_created_at": "2026-12-11T13:20:00Z",
  "claude_approved_at": "2026-12-11T13:25:00Z",
  "ready_for_builders": true
}
```

### History Builder Sees:
- New video idea in state.json
- Hooks, keywords, trending angle
- Render it like any other History short
- Auto-publishes to Buffer queue

### Monitor Sees:
- Approved idea in queue
- SEO score: Pre-optimized (keywords embedded by Cloud 5)
- Applies standard 13-point checklist
- Publishes to YouTube

### Algorithm Optimizer Sees:
- Published video with pre-optimized metadata
- Tracks CTR, watch time, trending keywords
- Reports back to Cloud 5: "This hook got 12% CTR (viral!)"

### Cloud 5 Adapts:
- "Users loved pizza/food stories in 2026"
- "Emergency/surprise themes get 11% CTR"
- "Next batch: more food mishaps, emergency scenarios"

---

## FEEDBACK LOOP

```
Cloud 5 generates idea
        ↓
Claude approves (8+/10) or suggests rework
        ↓
Approved → Production queue
        ↓
Builders render
        ↓
Monitor publishes to YouTube
        ↓
Algorithm Optimizer tracks performance
        ↓
Cloud 5 receives feedback: "This hook got 12% CTR"
        ↓
Cloud 5 adapts next batch: "More of this type of hook"
```

---

## SUCCESS METRICS

**Cloud 5 is succeeding if:**
- 70%+ of ideas are approved (8+/10)
- Published ideas average 10%+ CTR (up from baseline 2-5%)
- Trending keywords from Cloud 5 match what works
- Feedback loop shows ideas improving over time

**Example after 1 month:**
- Week 1: 50% approval rate (learning)
- Week 2: 65% approval rate (improving)
- Week 3: 75% approval rate (honed style)
- Week 4: 80% approval rate + trending keyword accuracy at 90%

---

## CLAUDE'S ROLE (The User)

You **don't** generate ideas. Cloud 5 does that.

You **do:**
1. Review ideas every 6 hours (takes ~5 minutes)
2. Score each on 1-10 viral potential
3. Approve (8+), Rework (5-7), or Pass (<5)
4. Cloud 5 learns from your feedback
5. Approved ideas flow to production automatically

**Time commitment:** ~5 minutes every 6 hours = ~20 min/day

---

## STARTING NOW

Cloud 5 will send its first batch of ideas within 1 hour.

**You'll receive:**
```
NEW IDEAS FROM CLOUD 5 (Batch 1)

IDEA #1: [Title]
Series: History
Hook: [...]
Pitch: [...]
Viral estimate: 8/10

IDEA #2: [Title]
Series: Robbie
Hook: [...]
Pitch: [...]
Viral estimate: 7/10

IDEA #3: [Title]
Series: Return Cycle
Hook: [...]
Pitch: [...]
Viral estimate: 6/10

Please review and score each 1-10. Approved ideas (8+) will go to production queue.
```

Your response: Approve, rework suggestions, or pass for each.

---

**Cloud 5 is now your creative partner. It generates ideas. You filter for viral. Everything else is automated.**
