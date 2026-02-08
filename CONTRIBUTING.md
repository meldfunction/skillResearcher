# Contributing to skillResearcher

Thank you for your interest in contributing! This project welcomes contributions from everyone.

## How to Contribute

### Areas We Need Help With

1. **New Experiment Templates** 
   - Add templates to `experiments/templates/`
   - Document in `docs/EXPERIMENTS.md`

2. **Custom Metrics**
   - Add metrics to `scripts/metrics/`
   - Update metric registry

3. **Integrations**
   - Monitoring tool integration (Prometheus, Grafana)
   - Additional data sources (GitLab, Discord, etc.)
   - Notification systems (Slack, Discord, email)

4. **Visualization**
   - Better charts and graphs
   - Interactive dashboards
   - Trend visualizations

5. **Documentation**
   - Improve existing docs
   - Add tutorials and examples
   - Fix typos and clarity issues

### Getting Started

1. **Fork the repository**
   ```bash
   # Click "Fork" on GitHub
   git clone https://github.com/YOUR_USERNAME/skillResearcher.git
   cd skillResearcher
   ```

2. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow existing code style
   - Add tests if applicable
   - Update documentation

4. **Test your changes**
   ```bash
   python3 scripts/researcher.py scan --days 7
   ```

5. **Commit and push**
   ```bash
   git add .
   git commit -m "Add: your feature description"
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request**
   - Go to GitHub
   - Click "New Pull Request"
   - Describe your changes

## Code Style

### Python

- Follow PEP 8
- Use type hints where applicable
- Add docstrings to functions
- Keep functions focused and small

**Example:**
```python
def calculate_score(trend: TrendData, weights: Dict[str, float]) -> float:
    """
    Calculate weighted relevance score for a trend.
    
    Args:
        trend: The trend data to score
        weights: Dictionary of metric weights
    
    Returns:
        Float score between 0.0 and 1.0
    """
    # Implementation
    pass
```

### YAML

- Use 2 spaces for indentation
- Keep keys sorted alphabetically where logical
- Add comments for non-obvious values

**Example:**
```yaml
experiment_id: ADV-049
theme: advances_i_should_know_about

# Clear hypothesis statement
hypothesis: "Model X improves speed by 20%"

# Test conditions in order: baseline, new, control
test_conditions:
  - name: baseline
    model: current_model
```

### Markdown

- Use proper headings hierarchy (h1 → h2 → h3)
- Add code blocks with language tags
- Keep lines under 100 characters where reasonable

## Adding Experiment Templates

### Structure

```yaml
# experiments/templates/your_template.yaml

experiment_id: THEME-XXX
theme: one_of_four_themes
hypothesis: "Clear, testable claim"

# ... rest of template
```

### Documentation

Add to `docs/EXPERIMENTS.md`:

```markdown
### Your Template Name

**Purpose:** What this template tests

**Good For:**
- Use case 1
- Use case 2

**Example:**
[yaml code block]
```

### Test It

```bash
# Create an experiment using your template
python3 scripts/researcher.py experiment YOUR-TEMPLATE-001
```

## Adding Custom Metrics

### 1. Create Metric Function

```python
# scripts/metrics/your_metric.py

def your_metric_name(input_data: Any) -> float:
    """
    Calculate your custom metric.
    
    Args:
        input_data: Input to measure
    
    Returns:
        Metric value (higher is better, or document direction)
    """
    # Your calculation
    return score
```

### 2. Register Metric

```python
# scripts/metrics/__init__.py

from .your_metric import your_metric_name

REGISTERED_METRICS = {
    'your_metric': your_metric_name,
    # ... existing metrics
}
```

### 3. Document It

Add to `docs/EXPERIMENTS.md` under "Selecting Metrics":

```markdown
**your_metric_name:**
- Description: What it measures
- Range: Min-Max values
- Direction: higher_is_better | lower_is_better
- Use for: Types of experiments
```

## Pull Request Guidelines

### Before Submitting

- [ ] Code follows style guide
- [ ] Tests pass (if applicable)
- [ ] Documentation updated
- [ ] No merge conflicts
- [ ] Commit messages are clear

### PR Description Template

```markdown
## Summary
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Other (describe)

## Changes Made
- Change 1
- Change 2
- Change 3

## Testing
How you tested this:
- [ ] Manual testing
- [ ] Added tests
- [ ] Existing tests pass

## Screenshots (if applicable)
[Add screenshots for UI changes]

## Related Issues
Fixes #123
Related to #456
```

## Reporting Issues

### Bug Reports

Include:
- **Description:** What went wrong
- **Steps to reproduce:** How to trigger the bug
- **Expected behavior:** What should happen
- **Actual behavior:** What actually happens
- **Environment:** OS, Python version, etc.
- **Logs:** Relevant error messages

**Template:**
```markdown
## Bug Description
Clear description of the bug

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- OS: Ubuntu 22.04
- Python: 3.11.2
- skillResearcher: v1.0.0

## Logs
```
error messages here
```
```

### Feature Requests

Include:
- **Problem:** What problem does this solve
- **Proposed Solution:** Your idea
- **Alternatives:** Other approaches you considered
- **Use Case:** How you'd use this

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive experience for everyone.

### Expected Behavior

- Be respectful and constructive
- Accept feedback gracefully
- Focus on what's best for the project
- Show empathy toward others

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or insulting comments
- Personal or political attacks
- Publishing others' private information

### Enforcement

Violations may result in:
1. Warning
2. Temporary ban
3. Permanent ban

Report issues to: [maintainer email]

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

- **Discussions:** https://github.com/YOUR_USERNAME/skillResearcher/discussions
- **Issues:** https://github.com/YOUR_USERNAME/skillResearcher/issues
- **Email:** [maintainer email]

Thank you for contributing! 🎉
