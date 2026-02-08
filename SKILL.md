# skillResearcher - Automated Experiment-Driven Trend Analysis

## Purpose
Transform AI trend monitoring into actionable intelligence through automated mini-experiments. Instead of summarizing what's trending, test whether trends matter for the user's workflow and alert when decision thresholds are reached.

## When to Use This Skill
Use skillResearcher when the user wants to:
- Monitor specific AI/tech trends relevant to their work
- Test if a new model/tool actually improves their workflow
- Decide whether to build a new skill based on data
- Filter signal from noise in the AI landscape
- Track performance changes over time
- Discover when multiple trends converge into opportunities

## Core Capabilities

### 1. Personalized Trend Monitoring
- Monitors user-specified interest areas (not general hype)
- Learns from past query patterns
- Filters sources based on engagement + relevance
- Focuses on "areas you're training" (gym analogy)

### 2. Automated Experimentation
- Runs performance benchmarks (speed, quality, cost)
- Comparative testing (Model A vs Model B)
- Longitudinal tracking (retest every N days)
- Provides cost/time estimates before execution

### 3. Threshold-Based Decisions
- Clear criteria for ADOPT/SKIP/INVESTIGATE
- Data-driven recommendations
- Budget-aware experiment queuing
- Monthly reporting with actionable insights

### 4. Four Research Themes

#### Theme 1: Advances I Should Know About
Tests if new capabilities actually improve workflow.

**Example:**
```
User: "Test if Kimi 2.5 routing is actually faster"
Skill: Creates experiment ADV-049
- Baseline: Current Kimi setup
- Test: Before/after routing update + Claude control
- Metrics: Time to first token, completion time, quality
- Output: "23% faster → ADOPT" with bar chart
```

#### Theme 2: Skill Gaps Worth Filling
Determines when to build a new skill vs ignore noise.

**Decision Criteria:**
- Frequency: >15 mentions/week
- User usage: Overlaps with past queries
- Cost/benefit: >5hrs/month saved
- Complexity: Needs specialized context
- Threshold: Manual effort >3 iterations

**Example:**
```
User: "Should I build a cursor_rules automation skill?"
Skill: Runs GAP-012 experiment
- Manual baseline: Time 3 rule-writing sessions
- Prototype test: Auto-generated rules
- Quality check: Does AI follow rules?
- Output: "GO - saves 6hrs/month, $0 cost to build"
```

#### Theme 3: Wheat vs Chaff Filtering
Personalizes signal detection based on user interests.

**Example:**
```
User: "Monitor LocalLLaMA but filter out crypto stuff"
Skill: Configures filters
- Focus: [reasoning, local_models, automation]
- Ignore: [crypto, gaming, general_hype]
- Signal threshold: upvotes>50 AND recency<7d
- Output: Only relevant high-signal posts
```

#### Theme 4: Gene Splicing Opportunities
Detects when multiple trends converge into novel opportunities.

**Example:**
```
Trend A: User uses astrology chart generation
Trend B: Claude Code automation trending
Trend C: PDF report generation viral on r/ClaudeCode

Skill: Flags SPLICE-007
- Synthesis: Automated astrology reports
- Viability: 3/3 criteria met
- ROI: 10hrs/month saved
- Output: "PROTOTYPE - trends converged"
```

## How It Works

### Monthly Experiment Pipeline

**Week 1: Scan & Filter**
- Monitor configured interest areas
- Apply personalization filters
- Flag high-signal trends
- Estimated cost: $2-5 in API calls

**Week 2: Hypothesis Generation**
- Generate experiment specifications
- Calculate cost/time estimates
- Present to user: "12 experiments, $47 total, 8hrs runtime"

**Week 3: Run Approved Experiments**
- User approves budget
- Automated execution in isolated environments
- Store results in experiments/ directory

**Week 4: Report & Decide**
- Generate visualizations (bar charts, trends)
- Provide go/no-go recommendations
- Queue next month's experiments

### Experiment Structure

Each experiment has:
```yaml
experiment_id: ADV-049
theme: advances_i_should_know_about
hypothesis: "Kimi 2.5 routing improves speed on complex tasks"
baseline: baselines/kimi_2.0_baseline.json
test_conditions:
  - before_update
  - after_update
  - control (Claude Sonnet)
test_task: "Generate 500-line async Python script"
metrics: [time_to_first_token, completion_time, quality_score]
output: [bar_chart, json_results, recommendation]
retest_schedule: 30_days
cost_estimate: $0.12
time_estimate: 45min
decision_thresholds:
  adopt: improvement > 20%
  investigate: improvement > 10%
  skip: improvement < 10%
```

## Decision Thresholds

### ADOPT Criteria
- Performance improvement: >20%
- Cost reduction: >30%
- Quality improvement: >15%
- No degradation in other metrics

### BUILD SKILL Criteria
- Hours saved monthly: >5
- Usage frequency: >2x/week
- Manual iterations: >3
- Complexity requires specialized context
- At least 3/4 criteria met

### INVESTIGATE Criteria
- Performance improvement: 10-20%
- Conflicting signals detected
- High variance in results
- Action: Schedule deeper experiment

### SKIP Criteria
- Improvement: <10%
- Cost increase: >50%
- Quality degradation: >5%
- Action: Archive and ignore

## Configuration

### interests.yaml
```yaml
focus_areas:
  - reasoning_models
  - automation_tools
  - productivity_workflows

ignore_areas:
  - crypto
  - gaming
  - generic_startup_advice

monitoring_sources:
  reddit: [r/LocalLLaMA, r/ClaudeCode]
  twitter: [@anthropicai, @OpenAI]

engagement_threshold:
  min_upvotes: 50
  min_likes: 100
  recency_weight: 7_days

custom_thresholds:
  skill_build_threshold:
    min_hours_saved_monthly: 5
    min_usage_frequency: "2x/week"
    min_roi: 10
```

### experiments.yaml
```yaml
defaults:
  retest_interval: 30_days
  baseline_retention: 90_days
  auto_run_threshold: cost < $10

baselines:
  code_generation:
    model: claude-sonnet-4.5
    task: "Generate 500-line Python script"
    metrics: [time, quality_score, cost]
  
  reasoning:
    model: claude-opus-4.5
    task: "Solve complex logic puzzle"
    metrics: [accuracy, reasoning_steps, time]
```

## Usage Examples

### Basic Research
```
/skillResearcher cursor_rules_optimization
```
Monitors trend, filters by user interests, flags if threshold met.

### Run Experiment
```
/skillResearcher experiment ADV-049
```
Executes Kimi 2.5 routing speed test, outputs chart + recommendation.

### Check Skill Viability
```
/skillResearcher should_build astrology_report_generator
```
Analyzes frequency, usage, cost/benefit → GO/NO-GO decision.

### Find Gene Splicing
```
/skillResearcher splice_detection
```
Scans user interests × trending tools × pain points → novel combinations.

### Monthly Review
```
/skillResearcher review
```
Shows completed experiments, budget usage, queued experiments.

### Longitudinal Tracking
```
/skillResearcher track ADV-049 --duration=90_days --interval=30_days
```
Reruns experiment every 30 days to track stability.

## Output Examples

### Monthly Report
```
skillResearcher Monthly Report - Feb 2026

ADVANCES I SHOULD KNOW ABOUT:
✅ ADV-049: Kimi 2.5 routing - 23% faster (ADOPT)
✅ ADV-050: DeepSeek R1 legal - 15% worse (SKIP)
⏳ ADV-051: Gemini 2.0 context - retesting in 30 days

SKILL GAPS WORTH FILLING:
🟢 GAP-012: cursor_rules skill - GO (saves 6hrs/month)
🔴 GAP-013: generic_automation - NO-GO (saves 1hr/month)

GENE SPLICING:
💡 SPLICE-007: astro_report_skill - PROTOTYPE (3 trends converged)

BUDGET: Used $31 of $50 allocated
NEXT MONTH: 8 experiments queued, $42 estimated
```

### Experiment Result
```
Experiment ADV-049: Kimi 2.5 Routing Performance
Hypothesis: New routing improves speed on complex tasks
Status: COMPLETE

Results:
┌─────────────────┬──────────┬───────┐
│ Model           │ Time (s) │ Delta │
├─────────────────┼──────────┼───────┤
│ Kimi 2.0        │ 45.2     │   -   │
│ Kimi 2.5 (new)  │ 34.8     │ -23%  │
│ Claude Sonnet   │ 38.1     │ -16%  │
└─────────────────┴──────────┴───────┘

Quality Score: 8.9/10 (no degradation)
Cost: $0.04/run (unchanged)

RECOMMENDATION: ADOPT
Kimi 2.5 routing shows consistent 23% speed improvement
with no quality degradation. Cost remains stable.

Retest scheduled: March 8, 2026
```

## File Structure

```
experiments/
├── ADV-049/
│   ├── results.json          # Raw experiment data
│   ├── chart.png             # Visualization
│   ├── recommendation.md     # Decision report
│   └── metadata.yaml         # Experiment spec
├── baselines/
│   ├── kimi_2.0_baseline.json
│   └── claude_sonnet_4.5_baseline.json
└── queue.yaml                # Pending experiments
```

## Integration Points

### With last30days-skill
Can leverage last30days for initial trend detection:
```
/last30days kimi routing improvements
→ Feed results to /skillResearcher for experiment generation
```

### With Existing Skills
- docx skill: Generate experiment reports
- xlsx skill: Track results over time
- pptx skill: Create monthly review presentations

### Custom Metrics
Users can define custom quality metrics:
```python
# scripts/custom_metrics.py
def code_quality_score(code: str) -> float:
    pylint_score = run_pylint(code)
    test_coverage = run_tests(code)
    return (pylint_score + test_coverage) / 2
```

## Advanced Features

### Batch Experiments
```
/skillResearcher batch experiments/queue.yaml
```
Run multiple experiments with consolidated reporting.

### Custom Thresholds
Override default thresholds per experiment:
```yaml
experiment_id: CUSTOM-001
decision_thresholds:
  adopt: improvement > 30%  # Higher bar for this test
```

### Cost Controls
```yaml
budget:
  monthly_max: $50
  per_experiment_max: $10
  auto_run_threshold: $5
```

## Philosophy

### The Gym Analogy
Traditional research = whole body workout (covers everything)
skillResearcher = targeted training (focus where you're improving)

Assumes you "go to the gym regularly" (actively building), not just browsing fitness content.

### When to Stop
Helps users know when to stop by:
1. Filtering - Only monitor relevant interests
2. Testing - Run experiments, not opinions
3. Thresholds - Clear criteria for action
4. Budgets - Prevent rabbit holes

## Dependencies

- Python 3.9+
- OpenAI API (for Reddit research)
- xAI API (optional, for X research)
- Anthropic API (for Claude models in experiments)

## Installation

See README.md for full installation instructions.

## Notes for Claude

- Always estimate cost/time before running experiments
- Store baselines for longitudinal comparisons
- Generate visualizations (bar charts preferred)
- Provide clear ADOPT/SKIP/INVESTIGATE recommendations
- Track budget usage and warn if approaching limits
- Suggest next experiments based on results
- Learn from user's past queries to improve filtering
