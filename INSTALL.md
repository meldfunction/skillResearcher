# Installation Guide

## Prerequisites

- **Python 3.9+** - Check with `python3 --version`
- **pip** - Python package manager
- **Git** - For cloning the repository

### API Keys Required

At least one of the following:
- **OpenAI API key** - For Reddit research (uses web search)
- **xAI API key** - For X/Twitter research (optional but recommended)
- **Anthropic API key** - For Claude models in experiments (optional)

Get API keys:
- OpenAI: https://platform.openai.com/api-keys
- xAI: https://console.x.ai/
- Anthropic: https://console.anthropic.com/

---

## Installation Steps

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/skillResearcher.git
cd skillResearcher
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt --break-system-packages
```

Or if you prefer virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure API Keys

Create config directory:
```bash
mkdir -p ~/.config/skillResearcher
```

Add your API keys:
```bash
cat > ~/.config/skillResearcher/.env << 'EOF'
# Required for Reddit research
OPENAI_API_KEY=sk-...

# Optional for X/Twitter research
XAI_API_KEY=xai-...

# Optional for Claude model experiments
ANTHROPIC_API_KEY=sk-ant-...
EOF
```

Set permissions:
```bash
chmod 600 ~/.config/skillResearcher/.env
```

### 4. Configure Your Interests

Copy the template and customize:
```bash
cp config/interests.yaml ~/.config/skillResearcher/interests.yaml
```

Edit `~/.config/skillResearcher/interests.yaml`:
```yaml
focus_areas:
  - reasoning_models     # What you care about
  - automation_tools
  - your_specific_domain

ignore_areas:
  - crypto              # What to filter out
  - gaming
  - noise_topics
```

### 5. (Optional) Copy Experiment Templates

```bash
cp config/experiments.yaml ~/.config/skillResearcher/experiments.yaml
```

### 6. Test Installation

Run a quick scan:
```bash
python3 scripts/researcher.py scan --days 7
```

You should see:
```
Monitoring trends...
Filtering trends...
Generating experiments...

skillResearcher - Experiment Queue
...
```

---

## For Claude Code Users

### Install as Claude Code Skill

```bash
# Clone directly to skills directory
git clone https://github.com/YOUR_USERNAME/skillResearcher.git ~/.claude/skills/skillResearcher

# Install dependencies
cd ~/.claude/skills/skillResearcher
pip install -r requirements.txt --break-system-packages

# Configure
mkdir -p ~/.config/skillResearcher
# ... follow steps 3-4 above
```

### Usage in Claude Code

```
/skillResearcher scan
/skillResearcher review
/skillResearcher experiment ADV-049
```

---

## Directory Structure After Installation

```
~/.config/skillResearcher/
├── .env                    # Your API keys
├── interests.yaml          # Your interest configuration
└── experiments.yaml        # Experiment templates (optional)

~/.claude/skills/skillResearcher/  # or wherever you cloned
├── SKILL.md               # Claude Code skill definition
├── README.md              # Documentation
├── requirements.txt       # Python dependencies
├── scripts/
│   └── researcher.py      # Main script
├── config/
│   ├── interests.yaml     # Template
│   └── experiments.yaml   # Template
├── docs/
│   ├── ARCHITECTURE.md
│   └── EXPERIMENTS.md
└── experiments/           # Created on first run
    └── queue.yaml         # Generated experiment queue
```

---

## Verification

### Check API Keys

```bash
python3 -c "
import os
from dotenv import load_dotenv
load_dotenv('~/.config/skillResearcher/.env')
print('OpenAI:', 'sk-...' if os.getenv('OPENAI_API_KEY') else 'NOT SET')
print('xAI:', 'xai-...' if os.getenv('XAI_API_KEY') else 'NOT SET')
print('Anthropic:', 'sk-ant-...' if os.getenv('ANTHROPIC_API_KEY') else 'NOT SET')
"
```

### Run Test Scan

```bash
python3 scripts/researcher.py scan --days 7
```

Should output experiment queue without errors.

---

## Troubleshooting

### "ModuleNotFoundError"

**Problem:** Python can't find installed packages

**Solution:**
```bash
# Make sure you're using the right Python
which python3

# Reinstall dependencies
pip install -r requirements.txt --break-system-packages --force-reinstall
```

### "API key not found"

**Problem:** .env file not being read

**Solution:**
```bash
# Check file exists
ls -la ~/.config/skillResearcher/.env

# Check permissions
chmod 600 ~/.config/skillResearcher/.env

# Verify contents (don't share output!)
cat ~/.config/skillResearcher/.env
```

### "Permission denied"

**Problem:** Can't write to experiments directory

**Solution:**
```bash
# Create directory with correct permissions
mkdir -p experiments
chmod 755 experiments
```

### Rate Limiting

**Problem:** Getting rate limit errors from APIs

**Solution:**
- Add delays between requests
- Reduce `--days` parameter
- Check API usage quotas
- Consider caching results

---

## Updating

### Pull Latest Changes

```bash
cd ~/.claude/skills/skillResearcher  # or wherever you cloned
git pull origin main
```

### Update Dependencies

```bash
pip install -r requirements.txt --upgrade --break-system-packages
```

### Preserve Your Config

Your config in `~/.config/skillResearcher/` is separate and won't be overwritten.

---

## Uninstallation

### Remove Files

```bash
# Remove skill
rm -rf ~/.claude/skills/skillResearcher

# Remove config (WARNING: deletes your API keys and preferences)
rm -rf ~/.config/skillResearcher

# Remove experiment data
rm -rf experiments/
```

### Uninstall Python Packages

If you used a virtual environment:
```bash
deactivate
rm -rf venv/
```

If you installed globally:
```bash
pip uninstall -r requirements.txt -y
```

---

## Next Steps

1. **Customize interests.yaml** - Focus on your specific domains
2. **Run first scan** - `python3 scripts/researcher.py scan`
3. **Review queue** - Check `experiments/queue.yaml`
4. **Run an experiment** - See docs/EXPERIMENTS.md
5. **Set up monthly automation** - Add to cron/scheduled tasks

---

## Getting Help

- **Documentation:** See `docs/` directory
- **Issues:** https://github.com/YOUR_USERNAME/skillResearcher/issues
- **Discussions:** https://github.com/YOUR_USERNAME/skillResearcher/discussions
