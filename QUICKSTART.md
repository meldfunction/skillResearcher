# Quick Start Guide

Get skillResearcher running in 5 minutes.

## 🚀 Fast Track Installation

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/skillResearcher.git
cd skillResearcher

# 2. Install dependencies
pip install -r requirements.txt --break-system-packages

# 3. Configure (add your API keys)
mkdir -p ~/.config/skillResearcher
cat > ~/.config/skillResearcher/.env << 'EOF'
OPENAI_API_KEY=sk-your-key-here
XAI_API_KEY=xai-your-key-here  # optional
EOF
chmod 600 ~/.config/skillResearcher/.env

# 4. Copy and customize interests
cp config/interests.yaml ~/.config/skillResearcher/interests.yaml
# Edit this file to add your focus areas!

# 5. Run first scan
python3 scripts/researcher.py scan --days 7
```

## 📋 What You'll See

```
Monitoring trends...
Filtering trends...
Generating experiments...

skillResearcher - Experiment Queue

Generated: 2026-02-08 14:30
Total Experiments: 5
Estimated Cost: $12.50
Estimated Time: 3h 45m

Advances I Should Know About:
  • ADV-001: Kimi 2.5 routing improves speed by 23%
    Cost: $0.12, Time: 45m
  • ADV-002: DeepSeek R1 reasoning quality vs o1
    Cost: $0.20, Time: 60m

Skill Gaps Worth Filling:
  • GAP-001: cursor_rules automation saves time
    Cost: $0.00, Time: 180m
```

## 🎯 First Steps

### 1. Customize Your Interests

Edit `~/.config/skillResearcher/interests.yaml`:

```yaml
focus_areas:
  - your_domain        # e.g., "local_models"
  - your_tools         # e.g., "claude_code"
  - your_interests     # e.g., "automation"

ignore_areas:
  - noise_topics       # e.g., "crypto"
```

### 2. Review Generated Experiments

```bash
cat experiments/queue.yaml
```

You'll see experiments ready to run with cost/time estimates.

### 3. Run Your First Experiment

Edit an experiment in `experiments/queue.yaml` to customize it, then:

```bash
python3 scripts/experimenter.py run ADV-001
```

(Note: experimenter.py is a placeholder - you'll build this based on docs/EXPERIMENTS.md)

## 🎨 Common Use Cases

### "I want to know if new Model X is worth switching to"

1. Wait for scan to detect performance claims
2. Or manually create ADV experiment:
   ```yaml
   experiment_id: ADV-050
   theme: advances_i_should_know_about
   hypothesis: "Model X is faster than my current setup"
   ```
3. Run experiment
4. Get ADOPT/SKIP recommendation

### "Should I build a skill for this repetitive task?"

1. Scan detects repetitive task mentions
2. Or manually create GAP experiment:
   ```yaml
   experiment_id: GAP-020
   theme: skill_gaps_worth_filling
   hypothesis: "Automating X saves >5hrs/month"
   ```
3. Time manual vs automated
4. Get BUILD/SKIP decision

### "Stop showing me crypto stuff"

Edit `~/.config/skillResearcher/interests.yaml`:
```yaml
ignore_areas:
  - crypto
  - web3
  - nft
```

Next scan will filter these out.

### "Track if improvement holds over time"

```bash
python3 scripts/researcher.py track ADV-049 --duration=90 --interval=30
```

Reruns experiment every 30 days for 90 days.

## 📊 Understanding Results

### Experiment Output

After running an experiment, check `experiments/ADV-XXX/`:

```
ADV-049/
├── results.json          # Raw data
├── chart.png             # Bar chart comparison
├── recommendation.md     # Final recommendation
└── analysis.json         # Statistical analysis
```

### Recommendation Format

```markdown
Experiment ADV-049: Kimi 2.5 Routing
Status: COMPLETE

Results:
┌──────────────┬─────────┬────────┐
│ Model        │ Time(s) │ Delta  │
├──────────────┼─────────┼────────┤
│ Kimi 2.0     │ 45.2    │   -    │
│ Kimi 2.5     │ 34.8    │  -23%  │
│ Claude       │ 38.1    │  -16%  │
└──────────────┴─────────┴────────┘

RECOMMENDATION: ADOPT
23% faster, no quality loss, same cost.
```

## 🔧 Troubleshooting

### "No trends found"

- Check `focus_areas` in interests.yaml
- Try broader keywords
- Reduce `engagement_threshold`
- Increase `--days` parameter

### "API errors"

- Verify API keys in `~/.config/skillResearcher/.env`
- Check API quotas/limits
- Try reducing request frequency

### "Experiments not running"

- Check `experiments/queue.yaml` exists
- Verify experiment IDs match
- Check cost doesn't exceed `per_experiment_max`

## 📚 Next Steps

1. **Read the docs:** `docs/EXPERIMENTS.md` for writing experiments
2. **Customize thresholds:** Edit decision criteria in interests.yaml
3. **Set up automation:** Add to cron for monthly scans
4. **Join discussions:** GitHub Discussions for help

## 🎯 Monthly Workflow

```bash
# Week 1: Scan and generate queue
python3 scripts/researcher.py scan

# Week 2: Review and prioritize
python3 scripts/researcher.py review

# Week 3: Run approved experiments
# (manually approve budget first)
python3 scripts/experimenter.py batch experiments/queue.yaml

# Week 4: Review results and decide
python3 scripts/reporter.py monthly
```

## 💡 Pro Tips

1. **Start narrow:** Focus on 2-3 areas first
2. **Run small experiments:** Keep costs <$5 to start
3. **Trust the data:** Let thresholds guide decisions
4. **Track over time:** Use longitudinal tracking for important changes
5. **Share templates:** Contribute successful experiments back

---

**Need help?** See [INSTALL.md](INSTALL.md) for detailed setup or [CONTRIBUTING.md](CONTRIBUTING.md) to get involved.

**Happy experimenting! 🔬**
