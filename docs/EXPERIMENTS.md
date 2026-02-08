# Writing Experiments Guide

## Overview

Experiments are the core of skillResearcher. This guide shows you how to write effective experiment specifications that produce actionable insights.

## Experiment Anatomy

Every experiment has these components:

```yaml
experiment_id: ADV-049              # Unique identifier (THEME-NUMBER)
theme: advances_i_should_know_about # One of 4 themes
hypothesis: "..."                   # Testable claim
baseline_reference: "..."           # Path to baseline data
test_conditions: [...]              # What to compare
test_task: "..."                    # Task to execute
metrics: [...]                      # What to measure
output: [...]                       # How to present results
retest_schedule: "..."              # When to rerun
cost_estimate: 0.00                 # USD
time_estimate: "..."                # Minutes
decision_thresholds: {...}          # ADOPT/SKIP criteria
```

## The Four Themes

### 1. Advances I Should Know About (ADV)

**Purpose:** Test if new capabilities improve your workflow

**Good For:**
- New model versions
- Performance improvements
- API changes
- Feature additions

**Template:**
```yaml
experiment_id: ADV-XXX
theme: advances_i_should_know_about
trigger: "Source of claim (e.g., r/LocalLLaMA post)"

hypothesis: "Model X's new feature Y improves Z by N%"

baseline_reference: baselines/model_x_old.json

test_conditions:
  - name: baseline
    model: model_x_v1.0
    description: "Current version"
  
  - name: new_version
    model: model_x_v2.0
    description: "Updated version with feature Y"
  
  - name: control
    model: alternative_model
    description: "Alternative for comparison"

test_task:
  description: "Representative task from your workflow"
  example: "Generate 500-line async Python script with error handling"
  iterations: 3  # Run multiple times for statistical significance

metrics:
  - time_to_first_token     # Speed
  - total_completion_time   # Overall speed
  - code_quality_score      # Quality (custom metric)
  - cost_per_run           # Economics

output:
  - bar_chart: experiments/ADV-XXX/chart.png
  - raw_data: experiments/ADV-XXX/results.json
  - recommendation: experiments/ADV-XXX/recommendation.md

retest_schedule: 30_days  # Verify improvement holds

cost_estimate: 0.12  # 3 iterations × 3 conditions × $0.04
time_estimate: 45    # Minutes

decision_thresholds:
  adopt: improvement > 20% AND no_cost_increase
  investigate: improvement > 10%
  skip: improvement < 10% OR cost_increase > 50%
```

**Example Experiments:**
- ADV-049: Kimi 2.5 routing speed test
- ADV-050: DeepSeek R1 reasoning quality
- ADV-051: Gemini 2.0 Flash 100k context retrieval
- ADV-052: Claude Code MCP server latency

### 2. Skill Gaps Worth Filling (GAP)

**Purpose:** Decide when to build a new skill vs ignore noise

**Good For:**
- Repetitive tasks
- Emerging patterns
- Tool-specific workflows
- Integration opportunities

**Template:**
```yaml
experiment_id: GAP-XXX
theme: skill_gaps_worth_filling
trigger: "Pattern observed in usage or trend data"

hypothesis: "Building skill X would save Y hours/month"

validation_tests:
  manual_baseline:
    description: "Time current manual workflow"
    method: "Time 3 representative sessions"
    iterations: 3
  
  prototype_test:
    description: "Test skill prototype"
    method: "Auto-generate and compare quality"
    iterations: 3
  
  quality_check:
    description: "Does automation match manual quality?"
    metric: "Quality score 0-10"

threshold_for_build:
  time_saved_monthly: ">5 hours"
  usage_frequency: ">2x per week"
  quality_maintained: ">80% of manual"
  roi_estimate: ">10 hours total saved"

decision_criteria:
  build: at_least_3_of_4_criteria_met
  investigate: 2_of_4_criteria_met
  skip: fewer_than_2_criteria_met

output:
  - comparison_table: experiments/GAP-XXX/comparison.md
  - roi_calculation: experiments/GAP-XXX/roi.json
  - recommendation: experiments/GAP-XXX/recommendation.md

cost_estimate: 0.00  # Time tracking only
time_estimate: 180   # 3 hours to run manual + prototype tests
```

**Example Experiments:**
- GAP-012: Should I build cursor_rules automation?
- GAP-013: Is astrology report generation worth automating?
- GAP-014: Do I need a strategy doc generator?

### 3. Wheat vs Chaff Filtering (WTC)

**Purpose:** Personalize signal detection

**Good For:**
- Tuning relevance filters
- Training interest models
- Reducing noise
- Finding your "gym areas"

**Template:**
```yaml
experiment_id: WTC-XXX
theme: wheat_vs_chaff_filtering
trigger: "New trend spike or filtering accuracy drop"

hypothesis: "Trend X aligns with user interest profile"

test: "Does this trend overlap with user's active work?"

data_inputs:
  trend_data:
    source: "Reddit/X/HN post"
    content: "..."
    engagement: {...}
  
  user_profile:
    past_queries: queries_last_90_days.json
    focus_areas: [area1, area2, area3]
    ignore_areas: [noise1, noise2]
    active_projects: [project1, project2]

filters_applied:
  keyword_match:
    focus_overlap: score > 0.6
    ignore_overlap: score < 0.2
  
  usage_history:
    similarity_to_past_queries: score > 0.5
  
  engagement_quality:
    min_upvotes: 50
    min_comments: 10
    recency_days: < 7
  
  domain_overlap:
    matches_active_projects: true

output:
  classification: relevant | irrelevant
  confidence_score: 0.0 - 1.0
  reasoning: "Why this was classified this way"

auto_discard_threshold: confidence < 0.4

output:
  - classification_report: experiments/WTC-XXX/classification.json
  - filter_performance: experiments/WTC-XXX/accuracy.md

cost_estimate: 0.00  # Classification only
time_estimate: 5     # Minutes
```

**Example Experiments:**
- WTC-003: Is this AI hype relevant to my work?
- WTC-004: Should I monitor this new subreddit?
- WTC-005: Filter out crypto from LocalLLaMA

### 4. Gene Splicing Opportunities (SPLICE)

**Purpose:** Detect when trends converge into novel combinations

**Good For:**
- Integration opportunities
- Novel workflows
- Compound tools
- Emergent patterns

**Template:**
```yaml
experiment_id: SPLICE-XXX
theme: gene_splicing_opportunities
trigger: "Multiple related trends detected"

hypothesis: "Combining tools A + B + C = viable new skill"

synthesis_test:
  trend_a:
    name: "Tool/technique you already use"
    source: "Your current workflow"
    frequency: "Weekly"
  
  trend_b:
    name: "Technique that's trending"
    source: "r/SubReddit or @TwitterUser"
    validation: "50+ upvotes, <7 days old"
  
  trend_c:
    name: "Pain point you have"
    source: "Your past queries or manual work"
    severity: "Costs >2hrs/month"

splice_output:
  proposed_skill: "Name of combined skill"
  description: "What it would do"
  workflow: "How you'd use it"

viability_checks:
  technical_feasibility:
    test: "Can these tools integrate?"
    method: "Quick prototype test"
  
  market_validation:
    test: "Are others asking for this?"
    method: "Search for similar requests"
  
  personal_pain_point:
    test: "Do I do this manually often?"
    method: "Check usage frequency"
  
  roi_estimate:
    test: "Would this save >10hrs/month?"
    method: "Time current workflow × frequency"

threshold_for_prototype:
  all_trends_present: true
  personal_relevance: > 0.7
  estimated_roi: > 10 hours/month
  technical_feasibility: confirmed

output:
  - prototype_spec: experiments/SPLICE-XXX/spec.yaml
  - viability_report: experiments/SPLICE-XXX/viability.md
  - cost_to_build: experiments/SPLICE-XXX/build_estimate.json

cost_estimate: 15.00  # Prototype testing
time_estimate: 240    # 4 hours to validate
```

**Example Experiments:**
- SPLICE-007: Astrology charts + Claude Code + PDF reports
- SPLICE-008: Gov data APIs + dashboards + AI proposals
- SPLICE-009: Knowledge mgmt + AI + automated docs

## Writing Effective Hypotheses

### Good Hypotheses

✅ **Specific and Testable**
```yaml
hypothesis: "Kimi 2.5 routing reduces completion time by 20%+ on async code generation"
```

✅ **Clear Success Criteria**
```yaml
hypothesis: "Cursor rules skill saves >5hrs/month with >80% quality vs manual"
```

✅ **Bounded Scope**
```yaml
hypothesis: "Combining astrology_charts + Claude Code + PDF = automated reports saving 10hrs/month"
```

### Bad Hypotheses

❌ **Too Vague**
```yaml
hypothesis: "New model is better"
# What metric? Better at what? How much better?
```

❌ **Unmeasurable**
```yaml
hypothesis: "This tool feels faster"
# Need objective metrics
```

❌ **Too Broad**
```yaml
hypothesis: "AI will improve everything"
# Not actionable, no clear test
```

## Selecting Metrics

### Common Metric Types

**Performance Metrics:**
- `time_to_first_token` - Latency
- `total_completion_time` - Throughput
- `tokens_per_second` - Speed
- `api_latency` - Infrastructure

**Quality Metrics:**
- `code_quality_score` - For code generation (pylint, mypy, tests)
- `reasoning_steps` - For logic tasks
- `accuracy` - For factual tasks
- `coherence_score` - For writing tasks

**Economic Metrics:**
- `cost_per_run` - Direct cost
- `cost_per_quality_unit` - Efficiency
- `time_saved` - ROI proxy

**Custom Metrics:**
```python
# Define in scripts/custom_metrics.py

@register_metric("user_satisfaction")
def user_satisfaction_score(output: str, user_feedback: dict) -> float:
    """Custom metric combining multiple signals"""
    return (
        user_feedback['accuracy'] * 0.4 +
        user_feedback['usefulness'] * 0.4 +
        user_feedback['clarity'] * 0.2
    )
```

## Decision Thresholds

### Framework for Setting Thresholds

**For Performance (ADV experiments):**
```yaml
decision_thresholds:
  adopt:
    - improvement > 20%
    - AND: no_cost_increase
    - AND: no_quality_degradation
  
  investigate:
    - improvement: 10-20%
    - OR: conflicting_signals
  
  skip:
    - improvement < 10%
    - OR: cost_increase > 50%
    - OR: quality_degradation > 5%
```

**For Skill Building (GAP experiments):**
```yaml
decision_thresholds:
  build:
    - hours_saved_monthly > 5
    - AND: usage_frequency > 2/week
    - AND: quality_maintained > 80%
    - AND: at_least_3_of_4_criteria
  
  investigate:
    - 2_of_4_criteria_met
    - AND: potential_for_improvement
  
  skip:
    - fewer_than_2_criteria
    - OR: quality_maintained < 60%
```

**For Gene Splicing (SPLICE experiments):**
```yaml
decision_thresholds:
  prototype:
    - all_3_trends_present: true
    - AND: technical_feasibility: confirmed
    - AND: estimated_roi > 10hrs/month
  
  investigate:
    - 2_of_3_trends_present
    - AND: high_user_interest
  
  skip:
    - technical_infeasible
    - OR: estimated_roi < 5hrs/month
```

## Experiment Workflow

### 1. Detect Opportunity
```
Trend monitoring → Filter → Score → Flag high-signal
```

### 2. Generate Specification
```
Pattern match → Extract params → Create spec → Estimate cost
```

### 3. Review & Approve
```
User reviews queue → Approve budget → Prioritize
```

### 4. Execute
```
Load baseline → Run conditions → Collect metrics → Save results
```

### 5. Analyze
```
Statistical tests → Threshold checks → Generate insights
```

### 6. Report
```
Create visualization → Write recommendation → Update queue
```

### 7. Decide
```
ADOPT | SKIP | INVESTIGATE | BUILD
```

## Best Practices

### DO

✅ **Run Multiple Iterations**
- At least 3 runs per condition
- Averages reduce variance
- Enables statistical significance testing

✅ **Use Real Tasks**
- Tasks from your actual workflow
- Not synthetic benchmarks
- Representative of how you'd use it

✅ **Compare to Baselines**
- Always include current solution
- Track longitudinally (retest)
- Version your baselines

✅ **Estimate Costs Upfront**
- API costs
- Time costs
- Opportunity costs

✅ **Document Everything**
- Save raw results
- Version experiment specs
- Track all changes

### DON'T

❌ **Single Run Experiments**
- Too much variance
- Can't detect significance
- Easy to get false positives

❌ **Synthetic Benchmarks Only**
- May not reflect real usage
- Optimize for wrong metrics
- Miss edge cases

❌ **Ignore Cost**
- $5 experiment that saves 1hr = bad ROI
- Track cumulative spend
- Set budget limits

❌ **Run Without Baselines**
- Need comparison point
- Can't measure improvement
- No way to detect regression

❌ **Skip Documentation**
- Can't reproduce
- Can't learn from failures
- Can't track over time

## Example: Complete Experiment

```yaml
# experiments/templates/kimi_routing.yaml

experiment_id: ADV-049
theme: advances_i_should_know_about
trigger: "r/LocalLLaMA post claiming Kimi 2.5 routing is 23% faster"

hypothesis: "Kimi 2.5's new routing improves completion time by >20% on complex async code generation with no quality degradation"

baseline_reference: baselines/kimi_2.0_async_code.json

test_conditions:
  - name: kimi_2.0_baseline
    model: kimi_2.0
    description: "Current version before routing update"
  
  - name: kimi_2.5_new_routing
    model: kimi_2.5
    description: "Updated version with new routing"
  
  - name: claude_sonnet_control
    model: claude-sonnet-4.5
    description: "Control for quality comparison"

test_task:
  description: "Generate 500-line Python script with async/await patterns, error handling, and type hints"
  specification: |
    Create a web scraper that:
    - Uses aiohttp for async requests
    - Implements rate limiting
    - Has retry logic with exponential backoff
    - Uses type hints throughout
    - Includes error handling for network failures
    - Has 80%+ test coverage
  iterations: 3

metrics:
  - time_to_first_token:
      unit: seconds
      direction: lower_is_better
  
  - total_completion_time:
      unit: seconds
      direction: lower_is_better
  
  - code_quality_score:
      method: "(pylint + mypy + test_coverage) / 3"
      range: [0, 10]
      direction: higher_is_better
  
  - cost_per_run:
      unit: usd
      direction: lower_is_better

output:
  - bar_chart: experiments/ADV-049/performance_comparison.png
  - quality_chart: experiments/ADV-049/quality_comparison.png
  - raw_data: experiments/ADV-049/results.json
  - statistical_analysis: experiments/ADV-049/analysis.json
  - recommendation: experiments/ADV-049/recommendation.md

retest_schedule: 30_days
longitudinal_tracking: true
track_for_days: 90

cost_estimate:
  api_costs: 0.12  # 3 iterations × 3 conditions × $0.04
  time_costs: 0.00  # Automated
  total: 0.12

time_estimate: 45  # minutes

decision_thresholds:
  adopt:
    - completion_time_improvement > 20%
    - AND: code_quality_score >= baseline_quality * 0.95
    - AND: cost_increase < 10%
  
  investigate:
    - completion_time_improvement: 10-20%
    - OR: quality_variance > 0.15
  
  skip:
    - completion_time_improvement < 10%
    - OR: code_quality_score < baseline_quality * 0.90
    - OR: cost_increase > 50%

priority: high  # Based on frequency of async code generation in workflow
```

## Troubleshooting

### Experiment Failed

**Check:**
1. API keys valid?
2. Rate limits hit?
3. Model availability?
4. Baseline file exists?
5. Sufficient budget?

### High Variance in Results

**Solutions:**
1. Increase iterations (5-10 runs)
2. Use median instead of mean
3. Check for outliers
4. Warm up model (discard first run)

### Unclear Results

**Actions:**
1. Tighten hypothesis
2. Add more metrics
3. Run longer duration
4. Split into smaller experiments

### Cost Overruns

**Prevention:**
1. Set per-experiment limits
2. Estimate before running
3. Use cheaper models for prototyping
4. Cache repeated calls

## Further Reading

- [ARCHITECTURE.md](ARCHITECTURE.md) - System design
- [THRESHOLDS.md](THRESHOLDS.md) - Decision criteria guide
- [../config/experiments.yaml](../config/experiments.yaml) - Template library
