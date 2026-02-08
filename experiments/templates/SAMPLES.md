# Sample Experiment Templates

## ADV-001: Model Performance Benchmark Template

```yaml
experiment_id: ADV-001
theme: advances_i_should_know_about
trigger: "Performance claim from monitoring"

hypothesis: "Model X shows Y% improvement in Z metric"

baseline_reference: baselines/current_model_baseline.json

test_conditions:
  - name: baseline
    model: current_model
    description: "Your current setup"
  
  - name: new_version
    model: new_model
    description: "New model to test"
  
  - name: control
    model: claude-sonnet-4.5
    description: "Independent control"

test_task:
  description: "Representative task from your workflow"
  example: "Generate 500-line Python script with async patterns"
  iterations: 3

metrics:
  - time_to_first_token
  - total_completion_time
  - quality_score
  - cost_per_run

output:
  - bar_chart: experiments/ADV-001/chart.png
  - raw_data: experiments/ADV-001/results.json
  - recommendation: experiments/ADV-001/recommendation.md

retest_schedule: 30_days
longitudinal_tracking: true

cost_estimate: 0.12
time_estimate: 45

decision_thresholds:
  adopt:
    - improvement > 20%
    - AND: no_cost_increase
    - AND: no_quality_degradation
  investigate:
    - improvement: 10-20%
  skip:
    - improvement < 10%
    - OR: cost_increase > 50%
```

## GAP-001: Skill Build Decision Template

```yaml
experiment_id: GAP-001
theme: skill_gaps_worth_filling
trigger: "Repetitive pattern observed"

hypothesis: "Building X skill would save Y hours/month"

validation_tests:
  manual_baseline:
    description: "Time current manual workflow"
    method: "Record 3 representative sessions"
    iterations: 3
  
  prototype_test:
    description: "Test automated version"
    method: "Create simple prototype and test"
    iterations: 3
  
  quality_check:
    description: "Compare quality of outputs"
    metric: "0-10 scale quality score"

threshold_for_build:
  time_saved_monthly: ">5 hours"
  usage_frequency: ">2x per week"
  quality_maintained: ">80%"
  roi_estimate: ">10 hours total"

decision_criteria:
  build: at_least_3_of_4_criteria_met
  investigate: 2_of_4_criteria_met
  skip: fewer_than_2_criteria_met

output:
  - comparison_table: experiments/GAP-001/comparison.md
  - roi_calculation: experiments/GAP-001/roi.json
  - recommendation: experiments/GAP-001/recommendation.md

cost_estimate: 0.00
time_estimate: 180
```

## WTC-001: Filtering Accuracy Template

```yaml
experiment_id: WTC-001
theme: wheat_vs_chaff_filtering
trigger: "New trend detected"

hypothesis: "This trend is relevant to user interests"

test: "Classify trend relevance"

data_inputs:
  trend_data:
    source: "reddit | twitter | hackernews"
    content: "Trend content"
    engagement: {upvotes: X, comments: Y}
  
  user_profile:
    past_queries: queries_last_90_days.json
    focus_areas: [area1, area2]
    ignore_areas: [noise1, noise2]

filters_applied:
  keyword_match:
    focus_overlap: ">0.6"
    ignore_overlap: "<0.2"
  
  usage_history:
    similarity: ">0.5"
  
  engagement:
    min_upvotes: 50
    recency_days: "<7"

output:
  classification: relevant | irrelevant
  confidence_score: 0.0-1.0
  reasoning: "Why classified this way"

auto_discard_threshold: confidence < 0.4

cost_estimate: 0.00
time_estimate: 5
```

## SPLICE-001: Gene Splicing Template

```yaml
experiment_id: SPLICE-001
theme: gene_splicing_opportunities
trigger: "Multiple related trends detected"

hypothesis: "Combining A + B + C = viable new capability"

synthesis_test:
  trend_a:
    name: "Tool you use"
    source: "Your workflow"
    frequency: "Weekly"
  
  trend_b:
    name: "Trending technique"
    source: "r/Subreddit"
    validation: "50+ upvotes, <7 days"
  
  trend_c:
    name: "Your pain point"
    source: "Manual work"
    cost: ">2hrs/month"

splice_output:
  proposed_skill: "Combined skill name"
  description: "What it does"
  workflow: "How you'd use it"

viability_checks:
  technical_feasibility:
    test: "Can these integrate?"
    method: "Quick prototype"
  
  market_validation:
    test: "Do others want this?"
    method: "Search similar requests"
  
  personal_relevance:
    test: "Do I need this often?"
    method: "Check frequency"
  
  roi_estimate:
    test: ">10hrs/month saved?"
    method: "Calculate based on usage"

threshold_for_prototype:
  all_trends_present: true
  personal_relevance: ">0.7"
  estimated_roi: ">10hrs/month"
  technical_feasibility: confirmed

output:
  - prototype_spec: experiments/SPLICE-001/spec.yaml
  - viability_report: experiments/SPLICE-001/viability.md
  - cost_to_build: experiments/SPLICE-001/estimate.json

cost_estimate: 15.00
time_estimate: 240
```
