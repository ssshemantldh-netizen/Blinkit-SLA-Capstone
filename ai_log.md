# AI-Assisted Drafting and Validation Log

## 1. Exact Prompt

**Task:** Draft a decision report for the Blinkit Delivery SLA Diagnostic using only the verified results supplied below. This is a writing task, not a data calculation task.

**Context:** The project analyses simulated delivery data for 5 October–1 November 2026. The KPI is Sub-10-Minute Compliance, defined as delivered orders with delivery time less than or equal to 10 minutes, divided by delivered orders. The target is 80%.

**Verified results:**
- Overall compliance: 79.01%.
- First seven days: 80.97%.
- Final seven days: 76.14%.
- Whitefield–Lunch: 42.63%.
- Andheri–Evening: 48.49%.
- Koramangala–Evening: 59.54%.
- Fruits & Vegetables: 62.40%.
- Dairy & Bread: 84.74%.
- Approximately 200 delivered orders per day.

**Constraints:** Do not recalculate values, invent causes, imply the data represents actual Blinkit operations, or make unsupported claims. Name the benchmark for every comparison. State "cause unknown" wherever the data does not establish a cause. Keep the report within 350 words and include all required assignment sections.

**Format:** Markdown report with headline, audience and timeline, data source and period, decision required, findings, evidence paths, recommendations, next steps with owner roles and due dates, and limitations.

## 2. First-Draft Problems and Prompt Fixes

1. **Problem:** The phrase "severe gaps" was not sufficiently precise and could sound exaggerated.
   **Prompt fix:** Require neutral, evidence-led language and specific percentages instead of promotional or dramatic wording.

2. **Problem:** Recommendations could be interpreted as confirmed solutions even though the dataset does not establish operational causes.
   **Prompt fix:** Require recommendations to be framed as investigation or monitoring actions, tied to specific cells or categories. Explicitly prohibit presenting suspected causes as facts.

## 3. Validation Note

- **Title:** Blinkit Delivery SLA Diagnostic — Decision Report.
- **Sources:** Part B SQL exports, Part C Excel workbook, `docs/dashboard_spec.md`, and `docs/requirements.md`.
- **AI usage:** Used AI to organise verified figures into a concise report and prepare the dashboard story.
- **Manual checks performed:** Confirmed SQL output values and row counts; checked the three Cell Stats results against Part B; verified that all three reconciliation results showed Yes; reviewed the dashboard values against the assignment checkpoints.
- **Changes made:** Replaced imprecise wording, kept recommendations as investigation actions, added comparison benchmarks, and stated the simulated-data and daily-noise limitations.
- **Analysis limits:** The dataset is simulated, covers four weeks, and cannot establish why delivery times vary. Daily results are noisy. No causal relationship has been proven.