# RotationIQ

AI-powered Rocket League replay analysis tool focused on high-impact rotational decisions.

RotationIQ detects key decision moments in a match, represents them as structured game-state vectors, and retrieves similar situations from higher-ranked players to provide practical, interpretable coaching insights.

---

##  Overview

Most players struggle not with mechanics — but with positioning and decision-making.

RotationIQ helps players improve by:

1. Parsing replay files
2. Detecting high-leverage rotation scenarios
3. Converting those moments into structured state vectors
4. Retrieving similar situations from stronger players
5. Providing side-by-side comparison and coaching feedback

Rather than predicting “perfect play,” RotationIQ focuses on contextual decision analysis.

---

##  Problem

Players often:

- Overcommit as last man
- Misplay defensive corner situations
- Rotate inefficiently during counterattacks
- Fail to defend the backboard properly

Replay review is manual, unstructured, and difficult to learn from.

---

##  Solution

RotationIQ identifies specific game states and compares them to better-ranked examples.

Instead of generic advice, users see:

- Their positioning
- The alternative positioning from higher-ranked players
- The resulting outcomes
- Structured coaching explanations

---

##  MVP Scenarios (2v2 Focus)

Phase 1:

- Last man while teammate challenges
- Defensive corner decisions

Planned expansions:

- Backboard defense
- Counterattack transitions
- 1v1 dribble decisions

---

##  Architecture

Frontend:
- Next.js
- 2D top-down replay visualization

Backend:
- FastAPI (Python)
- Replay parsing & feature extraction
- State-vector generation
- Similarity search (pgvector / FAISS)

Data Strategy:
- User-uploaded replays
- Curated replay dataset
- Local caching to avoid API dependency

---

##  Core Concept: State-Based Retrieval

Each detected moment is encoded as a structured vector including:

- Ball position & velocity
- Player position & boost level
- Teammate spacing
- Opponent proximity
- Distance to goal
- Possession context

Similarity search is used to retrieve comparable moments from stronger players.

This enables explainable coaching rather than opaque ML scoring.

---

##  Success Metrics

- Replay analysis completion rate
- Insight helpfulness rating
- Repeat usage
- Reduction in repeated rotation mistakes

---

##  Known Limitations

- MVP limited to 2v2 mode
- Rule-based scenario detection
- Limited expert replay dataset
- No full ML ranking model (future iteration)

---

##  Roadmap

Phase 1:
- Last-man detection
- Defensive corner detection
- Basic similarity search

Phase 2:
- Expanded scenarios
- Improved vector weighting
- Outcome-based ranking

Phase 3:
- ML-based decision scoring
- Personalized rotation trend tracking
- Coaching dashboard

---

##  Purpose

RotationIQ is both a technical exploration and a product case study focused on:

- Decision modeling
- Feature engineering
- Retrieval-based AI systems
- Practical coaching tools
- Product-first system design
