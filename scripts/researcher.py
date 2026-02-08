#!/usr/bin/env python3
"""
skillResearcher - Main Research Engine

Monitors trends, generates experiments, and provides actionable recommendations.
"""

import os
import sys
import json
import yaml
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class TrendData:
    """Represents a single trend from monitoring"""
    source: str
    title: str
    content: str
    url: str
    engagement_score: float
    timestamp: datetime
    metadata: Dict[str, Any]


@dataclass
class FilteredTrend:
    """Trend after filtering and scoring"""
    trend: TrendData
    relevance_score: float
    engagement_score: float
    combined_score: float
    match_reasons: List[str]


@dataclass
class ExperimentSpec:
    """Specification for an experiment"""
    experiment_id: str
    theme: str
    hypothesis: str
    trigger: str
    test_conditions: List[Dict[str, Any]]
    test_task: Dict[str, Any]
    metrics: List[str]
    decision_thresholds: Dict[str, Any]
    cost_estimate: float
    time_estimate: int
    priority: str


class SkillResearcher:
    """Main research engine"""
    
    def __init__(self, config_dir: Path):
        self.config_dir = config_dir
        self.interests = self._load_interests()
        self.experiments = self._load_experiments_config()
        self.experiment_counter = self._get_next_experiment_id()
        
    def _load_interests(self) -> Dict[str, Any]:
        """Load user interest configuration"""
        config_path = self.config_dir / "interests.yaml"
        if not config_path.exists():
            logger.warning(f"No interests.yaml found at {config_path}, using defaults")
            return self._default_interests()
        
        with open(config_path) as f:
            return yaml.safe_load(f)
    
    def _load_experiments_config(self) -> Dict[str, Any]:
        """Load experiment templates and configuration"""
        config_path = self.config_dir / "experiments.yaml"
        if not config_path.exists():
            return self._default_experiments()
        
        with open(config_path) as f:
            return yaml.safe_load(f)
    
    def _default_interests(self) -> Dict[str, Any]:
        """Default interest configuration"""
        return {
            'focus_areas': ['reasoning_models', 'automation_tools'],
            'ignore_areas': ['crypto', 'gaming'],
            'engagement_threshold': {
                'min_upvotes': 50,
                'min_likes': 100,
                'recency_weight': 7
            }
        }
    
    def _default_experiments(self) -> Dict[str, Any]:
        """Default experiment configuration"""
        return {
            'defaults': {
                'retest_interval': 30,
                'baseline_retention': 90,
                'auto_run_threshold': 10
            }
        }
    
    def _get_next_experiment_id(self) -> int:
        """Get next available experiment ID"""
        # Check existing experiments directory
        exp_dir = Path("experiments")
        if not exp_dir.exists():
            return 1
        
        existing = [
            int(d.name.split('-')[1]) 
            for d in exp_dir.iterdir() 
            if d.is_dir() and '-' in d.name
        ]
        return max(existing, default=0) + 1
    
    def monitor_trends(self, days: int = 30) -> List[TrendData]:
        """
        Monitor configured sources for trends
        
        This would integrate with:
        - Reddit API (via OpenAI web search)
        - X API (via xAI)
        - Hacker News API
        """
        logger.info(f"Monitoring trends from last {days} days")
        
        trends = []
        
        # Reddit monitoring (placeholder)
        trends.extend(self._monitor_reddit(days))
        
        # X monitoring (placeholder)
        trends.extend(self._monitor_x(days))
        
        # Hacker News monitoring (placeholder)
        trends.extend(self._monitor_hackernews(days))
        
        logger.info(f"Found {len(trends)} raw trends")
        return trends
    
    def _monitor_reddit(self, days: int) -> List[TrendData]:
        """Monitor Reddit sources"""
        # Placeholder - would use OpenAI web search
        # Example: Search for "site:reddit.com/r/LocalLLaMA {keyword}"
        return []
    
    def _monitor_x(self, days: int) -> List[TrendData]:
        """Monitor X/Twitter sources"""
        # Placeholder - would use xAI API with live search
        return []
    
    def _monitor_hackernews(self, days: int) -> List[TrendData]:
        """Monitor Hacker News"""
        # Placeholder - would use HN API
        return []
    
    def filter_trends(self, trends: List[TrendData]) -> List[FilteredTrend]:
        """
        Filter and score trends based on user interests
        
        Filtering stages:
        1. Keyword matching (focus/ignore)
        2. Engagement scoring
        3. Relevance scoring (vs past queries)
        4. Combined scoring and ranking
        """
        logger.info(f"Filtering {len(trends)} trends")
        
        filtered = []
        for trend in trends:
            # Apply filters
            if not self._passes_keyword_filter(trend):
                continue
            
            if not self._meets_engagement_threshold(trend):
                continue
            
            # Calculate scores
            relevance = self._calculate_relevance(trend)
            engagement = self._calculate_engagement(trend)
            combined = (relevance * 0.6) + (engagement * 0.4)
            
            # Get match reasons
            reasons = self._get_match_reasons(trend)
            
            filtered.append(FilteredTrend(
                trend=trend,
                relevance_score=relevance,
                engagement_score=engagement,
                combined_score=combined,
                match_reasons=reasons
            ))
        
        # Sort by combined score
        filtered.sort(key=lambda x: x.combined_score, reverse=True)
        
        logger.info(f"Filtered to {len(filtered)} high-signal trends")
        return filtered
    
    def _passes_keyword_filter(self, trend: TrendData) -> bool:
        """Check if trend matches focus areas and doesn't match ignore areas"""
        content = (trend.title + " " + trend.content).lower()
        
        # Check ignore areas first
        ignore_areas = self.interests.get('ignore_areas', [])
        for ignore in ignore_areas:
            if ignore.lower() in content:
                return False
        
        # Check focus areas
        focus_areas = self.interests.get('focus_areas', [])
        for focus in focus_areas:
            if focus.lower().replace('_', ' ') in content:
                return True
        
        return False
    
    def _meets_engagement_threshold(self, trend: TrendData) -> bool:
        """Check if trend meets engagement thresholds"""
        threshold = self.interests.get('engagement_threshold', {})
        
        if trend.source == 'reddit':
            min_upvotes = threshold.get('min_upvotes', 50)
            return trend.engagement_score >= min_upvotes
        
        elif trend.source == 'twitter':
            min_likes = threshold.get('min_likes', 100)
            return trend.engagement_score >= min_likes
        
        return True
    
    def _calculate_relevance(self, trend: TrendData) -> float:
        """Calculate relevance score (0-1) based on content similarity"""
        # Placeholder - would use embeddings or keyword matching
        # against past query history
        return 0.7
    
    def _calculate_engagement(self, trend: TrendData) -> float:
        """Calculate normalized engagement score (0-1)"""
        # Apply recency weighting
        recency_weight = self.interests.get('engagement_threshold', {}).get('recency_weight', 7)
        age_days = (datetime.now() - trend.timestamp).days
        
        recency_multiplier = max(0, 1 - (age_days / recency_weight))
        
        # Normalize engagement score (would need platform-specific normalization)
        normalized = min(1.0, trend.engagement_score / 500)
        
        return normalized * (1 + recency_multiplier)
    
    def _get_match_reasons(self, trend: TrendData) -> List[str]:
        """Get human-readable reasons for why trend matched"""
        reasons = []
        
        content = (trend.title + " " + trend.content).lower()
        focus_areas = self.interests.get('focus_areas', [])
        
        for focus in focus_areas:
            if focus.lower().replace('_', ' ') in content:
                reasons.append(f"Matches focus area: {focus}")
        
        return reasons
    
    def generate_experiments(self, filtered_trends: List[FilteredTrend]) -> List[ExperimentSpec]:
        """
        Generate experiment specifications from filtered trends
        
        Pattern matching against experiment templates:
        - Performance claims → ADV experiments
        - Repetitive tasks → GAP experiments
        - Multiple trends on same topic → SPLICE experiments
        """
        logger.info(f"Generating experiments from {len(filtered_trends)} trends")
        
        experiments = []
        
        for trend in filtered_trends:
            # Try to match against experiment patterns
            if spec := self._match_adv_pattern(trend):
                experiments.append(spec)
            
            elif spec := self._match_gap_pattern(trend):
                experiments.append(spec)
        
        # Look for gene splicing opportunities across multiple trends
        if splice_specs := self._detect_splices(filtered_trends):
            experiments.extend(splice_specs)
        
        # Estimate costs and prioritize
        experiments = self._estimate_costs(experiments)
        experiments = self._prioritize(experiments)
        
        logger.info(f"Generated {len(experiments)} experiment specifications")
        return experiments
    
    def _match_adv_pattern(self, trend: FilteredTrend) -> Optional[ExperimentSpec]:
        """Match against 'Advances I Should Know About' pattern"""
        # Look for performance claims
        import re
        
        content = trend.trend.title + " " + trend.trend.content
        
        # Pattern: "X is Y% faster/better/cheaper"
        pattern = r'(\w+(?:\s+\w+)?)\s+is\s+(\d+)%?\s+(faster|slower|better|worse|cheaper)'
        
        if match := re.search(pattern, content, re.IGNORECASE):
            model_name = match.group(1)
            improvement = match.group(2)
            metric = match.group(3)
            
            exp_id = f"ADV-{self.experiment_counter:03d}"
            self.experiment_counter += 1
            
            return ExperimentSpec(
                experiment_id=exp_id,
                theme="advances_i_should_know_about",
                hypothesis=f"{model_name} shows {improvement}% improvement in {metric}",
                trigger=f"{trend.trend.source}: {trend.trend.url}",
                test_conditions=[
                    {"name": "baseline", "model": "current_model"},
                    {"name": "new_version", "model": model_name.lower()},
                    {"name": "control", "model": "claude-sonnet-4.5"}
                ],
                test_task={
                    "description": "Representative task from workflow",
                    "iterations": 3
                },
                metrics=["time_to_first_token", "total_completion_time", "quality_score"],
                decision_thresholds={
                    "adopt": "improvement > 20%",
                    "investigate": "improvement > 10%",
                    "skip": "improvement < 10%"
                },
                cost_estimate=0.0,  # Will be calculated
                time_estimate=0,    # Will be calculated
                priority="high"
            )
        
        return None
    
    def _match_gap_pattern(self, trend: FilteredTrend) -> Optional[ExperimentSpec]:
        """Match against 'Skill Gaps Worth Filling' pattern"""
        # Look for phrases like "automate", "script for", "workflow for"
        import re
        
        content = (trend.trend.title + " " + trend.trend.content).lower()
        
        patterns = [
            r'automate\s+(\w+(?:\s+\w+)?)',
            r'script\s+for\s+(\w+(?:\s+\w+)?)',
            r'skill\s+for\s+(\w+(?:\s+\w+)?)'
        ]
        
        for pattern in patterns:
            if match := re.search(pattern, content):
                task_name = match.group(1)
                
                exp_id = f"GAP-{self.experiment_counter:03d}"
                self.experiment_counter += 1
                
                return ExperimentSpec(
                    experiment_id=exp_id,
                    theme="skill_gaps_worth_filling",
                    hypothesis=f"Building {task_name} skill would save time",
                    trigger=f"{trend.trend.source}: {trend.trend.url}",
                    test_conditions=[
                        {"name": "manual", "method": "time_manual_workflow"},
                        {"name": "automated", "method": "prototype_skill"}
                    ],
                    test_task={
                        "description": f"Compare manual vs automated {task_name}",
                        "iterations": 3
                    },
                    metrics=["time_saved", "quality_maintained", "frequency"],
                    decision_thresholds={
                        "build": "time_saved > 5hrs/month AND frequency > 2/week",
                        "investigate": "time_saved > 2hrs/month",
                        "skip": "time_saved < 2hrs/month"
                    },
                    cost_estimate=0.0,
                    time_estimate=0,
                    priority="medium"
                )
        
        return None
    
    def _detect_splices(self, trends: List[FilteredTrend]) -> List[ExperimentSpec]:
        """Detect gene splicing opportunities across multiple trends"""
        # Placeholder - would analyze trend clusters
        return []
    
    def _estimate_costs(self, experiments: List[ExperimentSpec]) -> List[ExperimentSpec]:
        """Estimate costs for each experiment"""
        for exp in experiments:
            # Rough estimation based on experiment type
            if exp.theme == "advances_i_should_know_about":
                # 3 conditions × 3 iterations × $0.04/run
                exp.cost_estimate = len(exp.test_conditions) * 3 * 0.04
                exp.time_estimate = 45  # minutes
            
            elif exp.theme == "skill_gaps_worth_filling":
                # Mostly time tracking
                exp.cost_estimate = 0.0
                exp.time_estimate = 180  # 3 hours
            
            else:
                exp.cost_estimate = 5.0
                exp.time_estimate = 60
        
        return experiments
    
    def _prioritize(self, experiments: List[ExperimentSpec]) -> List[ExperimentSpec]:
        """Prioritize experiments by impact/cost ratio"""
        # Sort by priority (high, medium, low) then by cost
        priority_order = {"high": 3, "medium": 2, "low": 1}
        
        experiments.sort(
            key=lambda x: (
                priority_order.get(x.priority, 0),
                -x.cost_estimate  # Lower cost = higher priority
            ),
            reverse=True
        )
        
        return experiments
    
    def save_queue(self, experiments: List[ExperimentSpec], output_path: Path):
        """Save experiment queue to file"""
        queue_data = {
            'generated_at': datetime.now().isoformat(),
            'total_experiments': len(experiments),
            'total_cost_estimate': sum(e.cost_estimate for e in experiments),
            'total_time_estimate': sum(e.time_estimate for e in experiments),
            'experiments': [asdict(e) for e in experiments]
        }
        
        with open(output_path, 'w') as f:
            yaml.dump(queue_data, f, default_flow_style=False, sort_keys=False)
        
        logger.info(f"Saved {len(experiments)} experiments to {output_path}")
    
    def generate_summary(self, experiments: List[ExperimentSpec]) -> str:
        """Generate human-readable summary of experiment queue"""
        total_cost = sum(e.cost_estimate for e in experiments)
        total_time = sum(e.time_estimate for e in experiments)
        
        by_theme = {}
        for exp in experiments:
            theme = exp.theme
            if theme not in by_theme:
                by_theme[theme] = []
            by_theme[theme].append(exp)
        
        summary = f"""
skillResearcher - Experiment Queue

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
Total Experiments: {len(experiments)}
Estimated Cost: ${total_cost:.2f}
Estimated Time: {total_time // 60}h {total_time % 60}m

"""
        
        for theme, exps in by_theme.items():
            theme_name = theme.replace('_', ' ').title()
            summary += f"\n{theme_name}:\n"
            for exp in exps:
                summary += f"  • {exp.experiment_id}: {exp.hypothesis}\n"
                summary += f"    Cost: ${exp.cost_estimate:.2f}, Time: {exp.time_estimate}m\n"
        
        return summary


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='skillResearcher - Trend Monitoring & Experimentation')
    parser.add_argument('command', choices=['scan', 'review', 'queue'], help='Command to run')
    parser.add_argument('--days', type=int, default=30, help='Days to look back (default: 30)')
    parser.add_argument('--config', type=Path, default=Path.home() / '.config/skillResearcher', help='Config directory')
    parser.add_argument('--output', type=Path, default=Path('experiments/queue.yaml'), help='Output file')
    
    args = parser.parse_args()
    
    # Initialize researcher
    researcher = SkillResearcher(config_dir=args.config)
    
    if args.command == 'scan':
        # Full pipeline
        print("Monitoring trends...")
        trends = researcher.monitor_trends(days=args.days)
        
        print("Filtering trends...")
        filtered = researcher.filter_trends(trends)
        
        print("Generating experiments...")
        experiments = researcher.generate_experiments(filtered)
        
        print("\n" + researcher.generate_summary(experiments))
        
        researcher.save_queue(experiments, args.output)
        print(f"\nQueue saved to: {args.output}")
    
    elif args.command == 'review':
        # Show current queue
        if args.output.exists():
            with open(args.output) as f:
                queue = yaml.safe_load(f)
            
            print(f"\nCurrent Queue: {queue['total_experiments']} experiments")
            print(f"Total Cost: ${queue['total_cost_estimate']:.2f}")
            print(f"Total Time: {queue['total_time_estimate'] // 60}h {queue['total_time_estimate'] % 60}m")
        else:
            print("No queue found. Run 'scan' first.")
    
    elif args.command == 'queue':
        # Show queue status
        researcher.save_queue([], args.output)


if __name__ == '__main__':
    main()
