---
title: Alignment, Bias and Fairness
direct: true
sessions:
- date: '2027-01-11'
  start: 09:00
  end: '10:00'
  topic: Alignment
  description: How do we get a model to follow human intentions? Compare the literal wording of a request with what the person
    making it actually needs.
- date: '2027-01-11'
  start: '10:00'
  end: '11:00'
  topic: Bias / Fairness
  description: Consider two people using the same AI tool. Where could differences in language, background, or representation
    in training data lead to unequal results?
---

Choose one decision your project helps someone make. If your prototype is still on paper, use the [practice catalog](catalog.html) and the decision to show or hide a listing.

## 1. What is the tool trying to achieve? · 60 min

Imagine a university system that flags students who might struggle in a course. In one version a flag offers optional tutoring. In another it blocks enrollment.

1. **10 min.** Who is harmed by a mistaken flag in each version? What about a missed flag?
2. **20 min.** Map one partner task from request to outcome. Mark which steps a tool can perform, which need help from a person and which a person should decide.
3. **20 min.** Try a request that could succeed literally while disappointing the person who asked. For example, “show more matches” could return items already collected. Write down the expected and actual outcomes.
4. **10 min.** Rewrite the requirement so someone else can test it. Include how a person could correct a mistake.

## 2. Who gets a different result? · 60 min

Make two examples that should have the same outcome. Change one relevant detail, such as the language of a search. For the catalog, try “folding chair” and “折叠椅” against the same available item.

1. **10 min.** Predict the results and explain why you expect them to match.
2. **20 min.** Run the cases. Repeat with a second example. Exchange cases with another team and record disagreements.
3. **20 min.** Compare the cost of hiding a useful result with the cost of showing a wrong one. Who bears each cost? What would your test miss?
4. **10 min.** Recommend one change to the partner and describe the tradeoff. Two matching results alone cannot establish fairness.

## What to bring back

Show your matched inputs, observed results and revised requirement. Name the person who can reverse a bad decision.
