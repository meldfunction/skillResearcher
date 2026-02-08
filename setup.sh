#!/bin/bash
# skillResearcher Setup Script
# Automates installation and configuration

set -e  # Exit on error

SKILL_DIR="$HOME/.claude/skills/skillResearcher"
CONFIG_DIR="$HOME/.config/skillResearcher"

echo "🔬 skillResearcher Setup"
echo "======================="
echo ""

# Check Python version
echo "Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}' | cut -d. -f1,2)
REQUIRED_VERSION="3.9"

if ! python3 -c "import sys; exit(0 if sys.version_info >= (3, 9) else 1)"; then
    echo "❌ Error: Python 3.9+ required (found $PYTHON_VERSION)"
    echo "Please install Python 3.9 or higher"
    exit 1
fi
echo "✅ Python version OK ($PYTHON_VERSION)"

# Check if already installed
if [ -d "$SKILL_DIR" ]; then
    echo ""
    echo "⚠️  skillResearcher already installed at $SKILL_DIR"
    read -p "Reinstall? This will backup existing config. (y/N): " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Installation cancelled."
        exit 0
    fi
    
    # Backup existing config
    if [ -d "$CONFIG_DIR" ]; then
        BACKUP_DIR="$CONFIG_DIR.backup.$(date +%Y%m%d_%H%M%S)"
        echo "Backing up config to $BACKUP_DIR"
        cp -r "$CONFIG_DIR" "$BACKUP_DIR"
    fi
fi

# Install to skills directory
echo ""
echo "Installing skillResearcher..."
mkdir -p "$(dirname "$SKILL_DIR")"

if [ -d "$(dirname "$0")" ]; then
    # Running from repo
    cp -r "$(dirname "$0")" "$SKILL_DIR"
    echo "✅ Copied to $SKILL_DIR"
else
    # Clone from GitHub
    echo "Cloning from GitHub..."
    git clone https://github.com/YOUR_USERNAME/skillResearcher.git "$SKILL_DIR"
    echo "✅ Cloned to $SKILL_DIR"
fi

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
cd "$SKILL_DIR"

if command -v pip3 &> /dev/null; then
    pip3 install -r requirements.txt --break-system-packages --quiet
    echo "✅ Dependencies installed"
else
    echo "❌ Error: pip3 not found"
    echo "Please install pip3 and run: pip3 install -r requirements.txt --break-system-packages"
    exit 1
fi

# Setup config directory
echo ""
echo "Setting up configuration..."
mkdir -p "$CONFIG_DIR"

# Create .env file if it doesn't exist
if [ ! -f "$CONFIG_DIR/.env" ]; then
    echo ""
    echo "🔑 API Key Configuration"
    echo "Enter your API keys (press Enter to skip optional ones):"
    echo ""
    
    read -p "OpenAI API key (required): " OPENAI_KEY
    while [ -z "$OPENAI_KEY" ]; do
        echo "OpenAI API key is required for Reddit research"
        read -p "OpenAI API key: " OPENAI_KEY
    done
    
    read -p "xAI API key (optional, for X/Twitter): " XAI_KEY
    read -p "Anthropic API key (optional, for Claude experiments): " ANTHROPIC_KEY
    
    # Create .env file
    cat > "$CONFIG_DIR/.env" << EOF
# skillResearcher API Configuration
# Generated: $(date)

# Required for Reddit research
OPENAI_API_KEY=$OPENAI_KEY

# Optional for X/Twitter research
XAI_API_KEY=${XAI_KEY:-}

# Optional for Claude model experiments
ANTHROPIC_API_KEY=${ANTHROPIC_KEY:-}
EOF
    
    chmod 600 "$CONFIG_DIR/.env"
    echo "✅ API keys configured"
else
    echo "ℹ️  Using existing .env file"
fi

# Copy interests.yaml template
if [ ! -f "$CONFIG_DIR/interests.yaml" ]; then
    cp "$SKILL_DIR/config/interests.yaml" "$CONFIG_DIR/interests.yaml"
    echo "✅ Interests template copied"
    echo ""
    echo "⚙️  Please edit $CONFIG_DIR/interests.yaml to customize:"
    echo "   - focus_areas: What you care about"
    echo "   - ignore_areas: What to filter out"
    echo "   - monitoring_sources: Where to look"
else
    echo "ℹ️  Using existing interests.yaml"
fi

# Copy experiments.yaml template
if [ ! -f "$CONFIG_DIR/experiments.yaml" ]; then
    if [ -f "$SKILL_DIR/config/experiments.yaml" ]; then
        cp "$SKILL_DIR/config/experiments.yaml" "$CONFIG_DIR/experiments.yaml"
        echo "✅ Experiments template copied"
    fi
fi

# Create experiments directory
mkdir -p "$SKILL_DIR/experiments"
echo "✅ Experiments directory created"

# Test installation
echo ""
echo "Testing installation..."
if python3 "$SKILL_DIR/scripts/researcher.py" --help &> /dev/null; then
    echo "✅ Installation successful!"
else
    echo "⚠️  Installation completed but test failed"
    echo "You may need to install additional dependencies"
fi

# Print next steps
echo ""
echo "🎉 Setup Complete!"
echo "=================="
echo ""
echo "Next steps:"
echo ""
echo "1. Customize your interests:"
echo "   nano $CONFIG_DIR/interests.yaml"
echo ""
echo "2. Run your first scan:"
echo "   cd $SKILL_DIR"
echo "   python3 scripts/researcher.py scan --days 7"
echo ""
echo "3. Review the queue:"
echo "   cat experiments/queue.yaml"
echo ""
echo "4. Read the docs:"
echo "   cat QUICKSTART.md"
echo ""
echo "For help: https://github.com/YOUR_USERNAME/skillResearcher"
echo ""
