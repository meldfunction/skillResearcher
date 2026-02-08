# skillResearcher

**Glasses to cut through the AI fever distortion.**

AI moves fast. Too fast. Every week brings new models, techniques, and "breakthroughs" that demand your attention. The distortion is real - you can't pay attention to everything unless you've focused on what you *want* to pay attention to.

skillResearcher is your focusing lens: it monitors only what matters to your work, runs quick experiments to test if claims are real, and tells you when something crosses the threshold from noise to signal.

---

## 🎯 Three Questions This Answers

### 1. "Is this new model/feature actually better for MY work?"
Not "is GPT-5 better than GPT-4" but "is GPT-5 better *for the specific task I do every week*?"

**Output:** ADOPT (>20% better) | INVESTIGATE (10-20%) | SKIP (<10%)

### 2. "Would automating this save me enough time to justify building it?"
Framework: Does it save >5hrs/month AND do I use it >2x/week?

**Output:** BUILD | NO-GO with ROI calculation

### 3. "Is this trend relevant to my actual work or just noise?"
Your focus areas vs ignore areas. Signal threshold based on engagement.

**Output:** Only high-signal trends that match your work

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

# 4. Set your focus
cp config/interests.yaml ~/.config/skillResearcher/interests.yaml
nano ~/.config/skillResearcher/interests.yaml

# 5. Run
python3 scripts/researcher.py scan --days 7
```

Check `experiments/queue.yaml` for what to test next.

---

## 💻 Usage

```bash
# Scan for trends in your focus areas
/skillResearcher scan

# Review experiment queue
/skillResearcher review

# Check if you should build something
/skillResearcher should_build [idea]
```

**Example Output:**
```
Found 12 trends, filtered to 3 high-signal
Generated 2 experiments:

ADV-049: Test Kimi 2.5 routing claim (Cost: $0.12, 45min)
  Hypothesis: "23% faster on async code"
  → Run quick test before adopting

GAP-012: Should build cursor_rules skill? (Cost: $0, 3hrs)
  Hypothesis: "Saves 6hrs/month automating rule writing"
  → Time manual workflow vs prototype

Total: $0.12, 4hrs estimated
Approve? (y/n)
```

---

## 🎛️ Configuration

Edit `~/.config/skillResearcher/interests.yaml`:

```yaml
focus_areas:
  - your_work_domain    # e.g., "legal_tech", "data_analysis"  
  - your_tools          # e.g., "claude_code", "cursor"

ignore_areas:
  - crypto              # noise you don't care about
  - gaming

engagement_threshold:
  min_upvotes: 50      # Lower = more trends, higher = only viral
```

**That's 80% of what you need.** Full options in [config/interests.yaml](config/interests.yaml).

---

## 📊 Monthly Workflow

```
Week 1: Scan → Generate queue
Week 2: Review queue → Approve budget
Week 3: Run experiments
Week 4: Review results → Act on recommendations
```

**Monthly Report Example:**
```
skillResearcher - February 2026

ADVANCES TO ADOPT:
✅ Kimi 2.5 routing - 23% faster, same cost → ADOPT

SKILLS TO BUILD:
🟢 cursor_rules automation - saves 6hrs/month → BUILD

TRENDS TO IGNORE:
❌ DeepSeek R1 for legal - 15% worse quality → SKIP

Budget: $31 of $50 used
Next month: 8 experiments queued ($42)
```

---

## 🔭 Future Vision: scoutNewSkills

**Organization & Team Mode** (coming soon)

Imagine this running for your entire team. It learns from:
- How your team actually uses AI (not how you think you use it)
- What skills you've built and what problems they solved  
- What adjacent areas you haven't explored yet

Every month, your scout delivers:
- "Based on how you use Claude for legal docs, explore contract analysis automation"
- "Your team uses Airtable + AI heavily - here's a convergence opportunity"
- "Three teams asked about X this month - worth building shared skill"

**The vision:** A scout watching your org's AI usage patterns, recommending what to explore next - because you don't have time to do the research yourself.

---

## 💡 Philosophy: The 20% Solution

skillResearcher doesn't try to be everything. It focuses on:
1. **Monitor** - Your specific interests only
2. **Test** - Quick experiments on claims  
3. **Decide** - Clear thresholds for action

Skills can orchestrate other skills. This one does filtering and decision-making. Execution is for other tools.

### The Gym Analogy

Traditional research = whole body workout (covers everything)

skillResearcher = targeted training (only your "gym areas")

Assumes you "go to the gym regularly" (actively building), not just browsing fitness content.

---

## 📖 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Get running in 5 minutes
- **[INSTALL.md](INSTALL.md)** - Detailed installation
- **[EXPERIMENTS.md](docs/EXPERIMENTS.md)** - How experiments work (advanced)
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - System design (contributors)

---

## 🤝 Contributing

Want to help?
- Add experiment templates to `experiments/templates/`
- Build integrations (Slack, Discord, etc.)
- Improve visualizations
- Share your config patterns

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📜 License

MIT License - see [LICENSE](LICENSE)

---

## 🙏 Credits

Forked from [last30days-skill](https://github.com/mvanhorn/last30days-skill) by Matt Van Horn

**Key Evolution:**
- From: Passive research aggregation
- To: Active experimentation + threshold-based decisions + focusing lens

---

**Stop monitoring everything. Start focusing on what matters.**

*Built with ❤️ for people drowning in AI fever*
