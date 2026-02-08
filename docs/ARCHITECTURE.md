# skillResearcher Architecture

## System Overview

skillResearcher is a multi-stage pipeline that transforms trend monitoring into actionable experiments:

```
┌─────────────────┐
│ Trend Monitors  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Filter Engine   │ ◄─── interests.yaml
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Hypothesis Gen  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Cost Estimator  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Experiment    │
│    Executor     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Analyzer     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Reporter     │
└─────────────────┘
```

## Core Components

### 1. Trend Monitors

**Purpose:** Scan configured sources for relevant content

**Input:**
- interests.yaml (user preferences)
- Source APIs (Reddit, X, HN, etc.)
- Time window (default: 30 days)

**Output:**
- Raw trend data with engagement metrics
- Source attribution
- Timestamp

**Implementation:**
```python
class TrendMonitor:
    def __init__(self, config: InterestsConfig):
        self.sources = config.monitoring_sources
        self.focus_areas = config.focus_areas
        self.ignore_areas = config.ignore_areas
    
    def scan(self, days: int = 30) -> List[TrendData]:
        """Scan all configured sources"""
        trends = []
        for source in self.sources:
            raw_data = self._fetch_source(source, days)
            filtered = self._apply_filters(raw_data)
            trends.extend(filtered)
        return self._deduplicate(trends)
    
    def _apply_filters(self, data: List[RawTrend]) -> List[TrendData]:
        """Apply focus/ignore filters + engagement threshold"""
        filtered = []
        for item in data:
            if self._is_relevant(item) and self._meets_threshold(item):
                filtered.append(self._enrich(item))
        return filtered
```

### 2. Filter Engine

**Purpose:** Personalize trend data to user's interests

**Filtering Stages:**

1. **Keyword Matching**
   - Check against focus_areas
   - Reject if matches ignore_areas

2. **Engagement Scoring**
   ```python
   engagement_score = (
       upvotes * 1.0 +
       comments * 0.5 +
       shares * 2.0
   ) * recency_multiplier
   ```

3. **Relevance Scoring**
   ```python
   relevance_score = (
       keyword_match_score * 0.4 +
       past_query_similarity * 0.3 +
       source_quality * 0.3
   )
   ```

4. **Combined Filtering**
   ```python
   keep = (
       engagement_score > threshold AND
       relevance_score > 0.6 AND
       age_days < 30
   )
   ```

**Implementation:**
```python
class FilterEngine:
    def __init__(self, interests: InterestsConfig):
        self.focus_keywords = self._extract_keywords(interests.focus_areas)
        self.ignore_keywords = self._extract_keywords(interests.ignore_areas)
        self.past_queries = self._load_query_history()
    
    def filter(self, trends: List[TrendData]) -> List[FilteredTrend]:
        """Apply multi-stage filtering"""
        scored = [self._score(t) for t in trends]
        filtered = [s for s in scored if self._should_keep(s)]
        return sorted(filtered, key=lambda x: x.combined_score, reverse=True)
    
    def _score(self, trend: TrendData) -> ScoredTrend:
        return ScoredTrend(
            trend=trend,
            engagement_score=self._engagement_score(trend),
            relevance_score=self._relevance_score(trend),
            recency_multiplier=self._recency_multiplier(trend)
        )
```

### 3. Hypothesis Generator

**Purpose:** Convert filtered trends into testable hypotheses

**Pattern Matching:**

```python
HYPOTHESIS_TEMPLATES = {
    'performance_claim': {
        'pattern': r'(\w+) is (\d+)% (faster|slower|better)',
        'template': 'ADV-{id}: Test if {model} is {delta}% {metric} on {task}',
        'experiment_type': 'advances_i_should_know_about'
    },
    'new_technique': {
        'pattern': r'new way to (prompt|use|configure) (\w+)',
        'template': 'GAP-{id}: Test if {technique} skill is worth building',
        'experiment_type': 'skill_gaps_worth_filling'
    },
    'convergence': {
        'pattern': r'combining (\w+) with (\w+)',
        'template': 'SPLICE-{id}: Test {tool_a} + {tool_b} combination',
        'experiment_type': 'gene_splicing_opportunities'
    }
}
```

**Implementation:**
```python
class HypothesisGenerator:
    def generate(self, trends: List[FilteredTrend]) -> List[ExperimentSpec]:
        """Generate experiment specifications from trends"""
        experiments = []
        
        for trend in trends:
            # Match against templates
            for template_name, template in HYPOTHESIS_TEMPLATES.items():
                if match := re.search(template.pattern, trend.content):
                    spec = self._create_spec(trend, template, match)
                    experiments.append(spec)
        
        # Detect gene splicing opportunities
        experiments.extend(self._detect_splices(trends))
        
        return self._prioritize(experiments)
    
    def _create_spec(self, trend, template, match) -> ExperimentSpec:
        """Create experiment specification"""
        return ExperimentSpec(
            experiment_id=self._generate_id(template.experiment_type),
            theme=template.experiment_type,
            hypothesis=template.template.format(**match.groupdict()),
            source_trend=trend,
            test_conditions=self._design_conditions(trend, match),
            metrics=self._select_metrics(template.experiment_type),
            baselines=self._select_baselines(trend)
        )
```

### 4. Cost Estimator

**Purpose:** Calculate experiment costs before execution

**Cost Components:**

1. **API Costs**
   ```python
   def estimate_api_cost(spec: ExperimentSpec) -> float:
       cost = 0
       for condition in spec.test_conditions:
           tokens = estimate_tokens(spec.test_task)
           cost += (
               tokens.input * MODEL_PRICES[condition.model].input +
               tokens.output * MODEL_PRICES[condition.model].output
           ) * spec.iterations
       return cost
   ```

2. **Time Estimates**
   ```python
   def estimate_time(spec: ExperimentSpec) -> int:
       """Returns minutes"""
       base_time = {
           'code_generation': 5,
           'reasoning_task': 10,
           'long_context': 30
       }[spec.task_type]
       
       return (
           base_time * 
           len(spec.test_conditions) * 
           spec.iterations
       )
   ```

3. **Resource Requirements**
   ```python
   def estimate_resources(spec: ExperimentSpec) -> Resources:
       return Resources(
           api_cost=estimate_api_cost(spec),
           time_minutes=estimate_time(spec),
           storage_mb=estimate_storage(spec),
           compute=spec.requires_gpu
       )
   ```

**Implementation:**
```python
class CostEstimator:
    def __init__(self, pricing: PricingConfig):
        self.model_prices = pricing.model_prices
        self.compute_prices = pricing.compute_prices
    
    def estimate(self, specs: List[ExperimentSpec]) -> List[EstimatedExperiment]:
        """Estimate costs for all experiments"""
        estimated = []
        for spec in specs:
            cost = self._calculate_cost(spec)
            time = self._calculate_time(spec)
            estimated.append(EstimatedExperiment(
                spec=spec,
                cost_usd=cost,
                time_minutes=time,
                priority=self._calculate_priority(spec, cost, time)
            ))
        return sorted(estimated, key=lambda x: x.priority, reverse=True)
    
    def _calculate_priority(self, spec, cost, time) -> float:
        """Priority = impact / (cost + time_cost)"""
        impact = self._estimate_impact(spec)
        time_cost = time / 60 * 20  # $20/hr equivalent
        return impact / (cost + time_cost)
```

### 5. Experiment Executor

**Purpose:** Run experiments in isolated environments

**Execution Flow:**

```python
class ExperimentExecutor:
    def execute(self, spec: ExperimentSpec) -> ExperimentResult:
        """Execute experiment with error handling and retries"""
        
        # Load baseline
        baseline = self._load_baseline(spec.baseline_reference)
        
        # Run test conditions
        results = []
        for condition in spec.test_conditions:
            try:
                result = self._run_condition(condition, spec.test_task, spec.iterations)
                results.append(result)
            except Exception as e:
                self._log_error(spec.experiment_id, condition, e)
                results.append(ConditionResult(
                    condition=condition,
                    status='failed',
                    error=str(e)
                ))
        
        # Compare to baseline
        comparison = self._compare_to_baseline(baseline, results)
        
        # Generate outputs
        self._save_results(spec.experiment_id, results, comparison)
        self._generate_visualization(spec.experiment_id, results)
        
        # Make recommendation
        recommendation = self._make_recommendation(comparison, spec.decision_thresholds)
        
        return ExperimentResult(
            experiment_id=spec.experiment_id,
            status='complete',
            results=results,
            comparison=comparison,
            recommendation=recommendation
        )
    
    def _run_condition(self, condition, task, iterations) -> ConditionResult:
        """Run a single test condition with multiple iterations"""
        runs = []
        for i in range(iterations):
            start = time.time()
            output = self._call_model(condition.model, task)
            duration = time.time() - start
            
            runs.append(Run(
                iteration=i,
                duration=duration,
                output=output,
                metrics=self._calculate_metrics(output)
            ))
        
        return ConditionResult(
            condition=condition,
            runs=runs,
            avg_duration=mean([r.duration for r in runs]),
            avg_metrics=self._average_metrics(runs)
        )
```

### 6. Analyzer

**Purpose:** Compare results and generate insights

**Analysis Pipeline:**

```python
class Analyzer:
    def analyze(self, result: ExperimentResult) -> Analysis:
        """Analyze experiment results"""
        
        # Statistical comparison
        stats = self._statistical_comparison(result.results)
        
        # Threshold checks
        threshold_checks = self._check_thresholds(
            result.comparison,
            result.spec.decision_thresholds
        )
        
        # Trend detection (for longitudinal experiments)
        if trend_data := self._load_trend_data(result.experiment_id):
            trend_analysis = self._analyze_trend(trend_data + [result])
        else:
            trend_analysis = None
        
        # Generate insights
        insights = self._generate_insights(stats, threshold_checks, trend_analysis)
        
        return Analysis(
            statistical_significance=stats,
            threshold_checks=threshold_checks,
            trend_analysis=trend_analysis,
            insights=insights
        )
    
    def _statistical_comparison(self, results) -> StatisticalComparison:
        """Run statistical tests"""
        baseline = results[0]  # Assumes first condition is baseline
        comparisons = []
        
        for result in results[1:]:
            t_stat, p_value = ttest_ind(
                baseline.metric_values,
                result.metric_values
            )
            
            comparisons.append({
                'condition': result.condition.name,
                'mean_diff': result.mean - baseline.mean,
                'percent_diff': (result.mean - baseline.mean) / baseline.mean * 100,
                't_statistic': t_stat,
                'p_value': p_value,
                'significant': p_value < 0.05
            })
        
        return StatisticalComparison(
            baseline=baseline.condition.name,
            comparisons=comparisons
        )
```

### 7. Reporter

**Purpose:** Generate human-readable reports and visualizations

**Report Types:**

1. **Experiment Report**
   ```python
   def generate_experiment_report(result: ExperimentResult, analysis: Analysis) -> str:
       return f"""
       Experiment {result.experiment_id}: {result.spec.hypothesis}
       Status: {result.status}
       
       Results:
       {self._format_results_table(result.results)}
       
       Statistical Analysis:
       {self._format_stats(analysis.statistical_significance)}
       
       RECOMMENDATION: {result.recommendation.action}
       {result.recommendation.reasoning}
       
       Next Steps:
       {self._format_next_steps(result.recommendation)}
       """
   ```

2. **Monthly Summary**
   ```python
   def generate_monthly_summary(experiments: List[ExperimentResult]) -> str:
       """Generate monthly report across all themes"""
       by_theme = self._group_by_theme(experiments)
       
       sections = []
       for theme, exps in by_theme.items():
           sections.append(f"""
           {theme.upper()}:
           {self._summarize_theme(exps)}
           """)
       
       return f"""
       skillResearcher Monthly Report - {current_month()}
       
       {chr(10).join(sections)}
       
       BUDGET: Used ${self._total_cost(experiments)} of ${budget_limit}
       NEXT MONTH: {len(queued_experiments)} experiments queued
       """
   ```

3. **Visualizations**
   ```python
   def generate_visualization(result: ExperimentResult) -> Path:
       """Generate bar chart comparing conditions"""
       fig, ax = plt.subplots()
       
       conditions = [r.condition.name for r in result.results]
       values = [r.avg_metrics['primary'] for r in result.results]
       
       bars = ax.bar(conditions, values)
       
       # Color code based on threshold
       baseline = values[0]
       for i, bar in enumerate(bars[1:], 1):
           pct_diff = (values[i] - baseline) / baseline * 100
           if pct_diff > 20:
               bar.set_color('green')
           elif pct_diff > 10:
               bar.set_color('yellow')
           else:
               bar.set_color('red')
       
       ax.set_ylabel(result.spec.metrics[0])
       ax.set_title(f"Experiment {result.experiment_id}")
       
       path = f"experiments/{result.experiment_id}/chart.png"
       plt.savefig(path)
       return Path(path)
   ```

## Data Flow

### Experiment Lifecycle

```
1. Trend Detection
   ├─ Monitor sources
   ├─ Apply filters
   └─ Score relevance
        ↓
2. Hypothesis Generation
   ├─ Pattern matching
   ├─ Create spec
   └─ Estimate cost/time
        ↓
3. User Approval
   ├─ Review queue
   ├─ Approve budget
   └─ Prioritize
        ↓
4. Execution
   ├─ Load baseline
   ├─ Run conditions
   └─ Collect metrics
        ↓
5. Analysis
   ├─ Statistical tests
   ├─ Threshold checks
   └─ Generate insights
        ↓
6. Reporting
   ├─ Create visualization
   ├─ Write recommendation
   └─ Update queue
        ↓
7. Decision
   └─ ADOPT / SKIP / INVESTIGATE / BUILD
```

### Data Storage

```
experiments/
├── {experiment_id}/
│   ├── spec.yaml              # Original specification
│   ├── results.json           # Raw results data
│   ├── analysis.json          # Statistical analysis
│   ├── chart.png              # Visualization
│   └── recommendation.md      # Final report
├── baselines/
│   ├── {model}_{task}.json   # Baseline measurements
│   └── metadata.yaml          # Baseline metadata
├── queue.yaml                 # Pending experiments
└── history.json               # All completed experiments
```

## Configuration System

### interests.yaml
User preferences and filtering rules

### experiments.yaml
Experiment templates and defaults

### pricing.yaml
API pricing and cost calculations

### thresholds.yaml
Decision criteria for each theme

## Extension Points

### Custom Metrics
```python
# Register custom metric
@register_metric("code_quality")
def code_quality_score(code: str) -> float:
    return (run_pylint(code) + run_mypy(code)) / 2
```

### Custom Themes
```python
# Add new research theme
@register_theme("security_advances")
class SecurityAdvancesTheme(ExperimentTheme):
    def generate_hypotheses(self, trends):
        # Custom logic
        pass
```

### Custom Visualizations
```python
# Add new chart type
@register_visualization("heatmap")
def generate_heatmap(results: ExperimentResult):
    # Custom visualization
    pass
```

## Performance Considerations

- **Caching:** Cache trend data for 1 hour to reduce API calls
- **Batching:** Batch experiments to reduce overhead
- **Async Execution:** Run independent conditions in parallel
- **Rate Limiting:** Respect API rate limits with exponential backoff

## Security Considerations

- **API Keys:** Store in encrypted config files
- **Sandboxing:** Execute experiments in isolated containers
- **Cost Limits:** Enforce per-experiment and monthly budgets
- **Data Privacy:** Never log sensitive user data
