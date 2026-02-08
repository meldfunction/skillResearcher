# skillResearcher

**Glasses to cut through the AI fever distortion.**

AI moves fast. Too fast. Every week brings new models, techniques, and "breakthroughs" that demand your attention. The distortion is real - you can't pay attention to everything unless you've focused on what you *want* to pay attention to.

skillResearcher is your focusing lens: it monitors only what matters to your work, runs quick experiments to test if claims are real, and tells you when something crosses the threshold from noise to signal.

**The core insight:** You can't evaluate every trend manually. But you can automate the filtering, run lightweight tests, and only pay attention when your criteria are met.

---

## 🎯 Core Concept

**Traditional Research Skills:**
```
Monitor trends → Curate summaries → You decide what to test
```

**skillResearcher:**
```
Monitor YOUR interests → Run mini-experiments → Alert when thresholds hit → Recommend action
```

---

## 🔬 What It Does

### 1. Monitors What You Care About
- Tailored to your interest areas (not general AI hype)
- Learns from your past queries and explicit preferences
- Filters out noise using engagement + relevance scoring

### 2. Runs Automated Experiments
- Performance benchmarks (speed, quality, cost)
- Comparative testing (Model A vs Model B on your tasks)
- Longitudinal tracking (retest every 30 days)
- Cost/time estimates before running

### 3. Tells You When to Act
- "This model improved 23% - ADOPT"
- "Build this skill - saves 6hrs/month"
- "Two trends converged - prototype ready"
- "Retest in 30 days - too early to judge"

---

## 🔭 Future Vision

### scoutNewSkills (Coming Soon)

**Organization & Team Mode:** Imagine this running for your entire team. skillResearcher learns from:
- How your team is actually using AI (not how you think you use it)
- What skills you've built and what problems they solved
- What adjacent areas you haven't explored yet (but probably should)

Every month, your research agent team delivers:
- "Based on how you use Claude for legal docs, you should explore contract analysis automation" 
- "Your team uses Airtable + AI heavily - here's a convergence opportunity"
- "Three teams asked about X this month - worth building a shared skill"

**The vision:** A scout that watches your org's AI usage patterns and recommends what to explore next - because you don't have time to do the research yourself.

---

## 📊 Three Core Modes

### 1. Advances I Should Know About
**The Question:** "Is this new model/feature actually better for MY work?"

Not "is GPT-5 better than GPT-4" but "is GPT-5 better *for the specific task I do every week*?"

**Output:** ADOPT (>20% better) | INVESTIGATE (10-20% better) | SKIP (<10% better)

### 2. Should I Build This?
**The Question:** "Would automating this save me enough time to justify building it?"

Framework: Does it save >5hrs/month AND do I use it >2x/week? If yes → build. If no → ignore.

**Output:** BUILD | NO-GO with ROI calculation

### 3. What Should I Pay Attention To?
**The Question:** "Is this trend relevant to my actual work or just noise?"

Your focus areas vs ignore areas. Signal threshold based on engagement. Recency weighting.

**Output:** Only high-signal trends that match your "gym areas"

---

## 💡 20% Solution, 80% of Use Cases

skillResearcher doesn't try to be everything. It focuses on:
1. **Monitor** - Your specific interests only
2. **Test** - Quick experiments on claims
3. **Decide** - Clear thresholds for action

Skills can orchestrate other skills. This one does filtering and decision-making. Execution is for other tools.

---

## 📅 Monthly Experiment Pipeline

```
Week 1: SCAN & FILTER
- Monitor your interest areas
- Flag high-signal trends
- Cost: $2-5 in API calls

Week 2: HYPOTHESIS GENERATION
- Generate experiment specs
- Estimate costs/time
- Present: "12 experiments, $47 total, 8hrs runtime"

Week 3: RUN TOP EXPERIMENTS
- You approve budget
- Automated execution
- Results stored in experiments/

Week 4: REPORT & DECIDE
- Bar charts of findings
- Go/no-go recommendations
- Queue next month's experiments
```

**Example Monthly Report:**
```
ADVANCES I SHOULD KNOW ABOUT:
✅ Model X routing - 23% faster (ADOPT)
✅ Model Y reasoning - 15% worse (SKIP)
⏳ Model Z context - retesting in 30 days

SKILL GAPS WORTH FILLING:
🟢 cursor_rules skill - GO (saves 6hrs/month)
🔴 generic_automation - NO-GO (only saves 1hr/month)

GENE SPLICING:
💡 report_generator - PROTOTYPE (3 trends converged)

BUDGET: Used $31 of $50 allocated
NEXT MONTH: 8 experiments queued, $42 estimated
```

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/YOUR_USERNAME/skillResearcher.git
cd skillResearcher

# 2. Install
pip install -r requirements.txt --break-system-packages

# 3. Configure
mkdir -p ~/.config/skillResearcher
cat > ~/.config/skillResearcher/.env << 'EOF'
OPENAI_API_KEY=sk-your-key-here
EOF

# 4. Set your focus areas
cp config/interests.yaml ~/.config/skillResearcher/interests.yaml
# Edit to add your interests

# 5. Run
python3 scripts/researcher.py scan --days 7
```

**That's it.** Check `experiments/queue.yaml` for what to test next.

Full installation guide: [INSTALL.md](INSTALL.md)

---

## 💻 Usage

```bash
# Scan for trends
/skillResearcher scan

# Review queue
/skillResearcher review

# Check if you should build something
/skillResearcher should_build [idea]
```

**Example:**
```
> /skillResearcher scan

Found 12 trends, filtered to 3 high-signal
Generated 2 experiments

ADV-049: Test Kimi 2.5 routing (Cost: $0.12, 45min)
GAP-012: Should build cursor_rules skill? (Cost: $0, 3hrs)

Total: $0.12, 4hrs estimated
```

---

## 🎛️ Configuration

Edit `~/.config/skillResearcher/interests.yaml`:

```yaml
focus_areas:
  - your_work_domain    # e.g., "legal_tech", "data_analysis"
  - your_tools          # e.g., "claude_code", "cursor"

ignore_areas:
  - noise               # e.g., "crypto", "gaming"

engagement_threshold:
  min_upvotes: 50      # Lower = more trends, higher = only viral
```

**That's 80% of what you need.** See full config options in [interests.yaml](config/interests.yaml).

---

## 📁 What Gets Created

```
~/.config/skillResearcher/
├── .env              # Your API keys
└── interests.yaml    # What you care about

experiments/
├── queue.yaml        # What to test next
└── results/          # Past experiment results
```

---

## 🔧 How Experiments Work

### Experiment Specification

```yaml
experiment_id: ADV-049
theme: advances_i_should_know_about
trigger: "Kimi 2.5 traffic routing claims on r/LocalLLaMA"

hypothesis: "Kimi 2.5's new routing improves speed on complex tasks"

baseline_reference: baselines/kimi_2.0_baseline.json

test_conditions:
  - name: before_update
    model: kimi_2.5_snapshot_20260201
  - name: after_update
    model: kimi_2.5_snapshot_20260208
  - name: control
    model: claude_sonnet_4.5

test_task:
  description: "Generate 500-line Python async script with error handling"
  iterations: 3
  
metrics:
  - time_to_first_token
  - total_completion_time
  - code_quality_score  # via pylint/mypy

output:
  - bar_chart: experiments/ADV-049/chart.png
  - raw_data: experiments/ADV-049/results.json
  - recommendation: experiments/ADV-049/recommendation.md

retest_schedule: 30_days
cost_estimate: $0.12  # 3 runs × $0.04/run
time_estimate: 45min

decision_thresholds:
  adopt: improvement > 20%
  investigate: improvement > 10%
  skip: improvement < 10%
```

### Automated Execution

The skill runs experiments in isolated environments:
1. Load baseline data
2. Execute test conditions
3. Collect metrics
4. Compare results
5. Generate visualizations
6. Make recommendations
7. Schedule retests

---

## 🎯 Decision Thresholds

### When to ADOPT a new tool/model

```yaml
adoption_criteria:
  performance_improvement: >20%
  cost_reduction: >30%
  quality_improvement: >15%
  AND: no_degradation_other_metrics
```

### When to BUILD a new skill

```yaml
build_criteria:
  hours_saved_monthly: >5
  usage_frequency: ">2x/week"
  manual_iterations: >3
  complexity: needs_specialized_context
  AND: at_least_3_criteria_met
```

### When to INVESTIGATE further

```yaml
investigate_criteria:
  performance_improvement: 10-20%
  OR: conflicting_signals
  OR: high_variance_in_results
  action: schedule_deeper_experiment
```

### When to SKIP

```yaml
skip_criteria:
  improvement: <10%
  OR: cost_increase: >50%
  OR: quality_degradation: >5%
  action: archive_and_ignore
```

---

## 🏗️ Building Custom Experiments

Create your own experiment template:

```yaml
# experiments/templates/custom_benchmark.yaml

experiment_id: CUSTOM-001
theme: advances_i_should_know_about

hypothesis: "{{ YOUR_HYPOTHESIS }}"

test_conditions:
  - name: baseline
    model: {{ CURRENT_MODEL }}
  - name: new_version
    model: {{ NEW_MODEL }}

test_task:
  description: "{{ YOUR_TASK }}"
  iterations: 3

metrics:
  - {{ METRIC_1 }}
  - {{ METRIC_2 }}

decision_thresholds:
  adopt: {{ YOUR_CRITERIA }}
```

Then run:
```bash
/skillResearcher experiment CUSTOM-001 --model_a=claude-opus-4.5 --model_b=gpt-4
```

---

## 📈 Example Experiments

### Performance Benchmark
```yaml
experiment_id: ADV-049
Test: Kimi 2.5 routing vs Claude Sonnet
Result: 23% faster → ADOPT
Cost: $0.12
```

### Skill Viability Test
```yaml
experiment_id: GAP-012
Test: Manual cursor rules (3 sessions) vs auto-generated
Result: Saves 6hrs/month → BUILD SKILL
Cost: $0 (time tracking only)
```

### Gene Splice Validation
```yaml
experiment_id: SPLICE-007
Test: Combine astrology + Claude Code + PDF
Result: 3 trends converged, ROI 10hrs/month → PROTOTYPE
Cost: $15 to validate
```

---

## 🛠️ Advanced Features

### Longitudinal Tracking
```bash
/skillResearcher track ADV-049 --duration=90_days --interval=30_days
```
Automatically reruns experiment every 30 days for 90 days to track improvement stability.

### Batch Experiments
```bash
/skillResearcher batch experiments/queue.yaml
```
Run multiple experiments in sequence with consolidated reporting.

### Custom Metrics
```python
# scripts/custom_metrics.py
def code_quality_score(code: str) -> float:
    """Your custom quality metric"""
    pylint_score = run_pylint(code)
    mypy_score = run_mypy(code)
    test_coverage = run_tests(code)
    return (pylint_score + mypy_score + test_coverage) / 3
```

Register in `config/experiments.yaml`:
```yaml
custom_metrics:
  - name: code_quality_score
    module: scripts.custom_metrics
    function: code_quality_score
```

---

## 🤝 Contributing

We welcome contributions! Areas we'd love help with:

- **New experiment templates** (submit to `experiments/templates/`)
- **Custom metrics** (submit to `scripts/metrics/`)
- **Integration with monitoring tools** (Prometheus, Grafana, etc.)
- **Visualization improvements** (better charts, dashboards)

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📖 Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [Writing Experiments](docs/EXPERIMENTS.md)
- [Threshold Configuration](docs/THRESHOLDS.md)
- [API Reference](docs/API.md)

---

## 🎓 Philosophy

### The Gym Analogy

Traditional research skills are like "whole body workouts" - they cover everything whether you need it or not.

skillResearcher is like **targeted training** - you know where you want to improve, so you focus there. This assumes you go to the gym regularly (you're actively building things), not just browsing fitness content.

### When to Stop

> "Man AI is creating a distortion, like so many ideas to try and not knowing when to stop"

skillResearcher helps you stop by:
1. **Filtering** - Only monitor what overlaps with your interests
2. **Testing** - Run experiments, not opinions
3. **Thresholds** - Clear criteria for when to act
4. **Budgets** - Cost/time limits prevent rabbit holes

---

## 📜 License

MIT License - see [LICENSE](LICENSE) for details

---

## 🙏 Credits

Forked from [last30days-skill](https://github.com/mvanhorn/last30days-skill) by Matt Van Horn

**Key Evolution:**
- **From:** Passive research aggregation
- **To:** Active experimentation + threshold-based decisions

---

## 🔗 Links

- [GitHub](https://github.com/YOUR_USERNAME/skillResearcher)
- [Documentation](https://YOUR_USERNAME.github.io/skillResearcher)
- [Issues](https://github.com/YOUR_USERNAME/skillResearcher/issues)
- [Discussions](https://github.com/YOUR_USERNAME/skillResearcher/discussions)

---

**Stop monitoring. Start experimenting.**

*Focus on what matters. Ignore the rest. Know when to act.*
