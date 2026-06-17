"""
Analysis Module for Netflix Data

Provides comprehensive analysis functions with proper documentation
and type hints for professional data analysis workflows.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple, Union, Any
from collections import Counter
import re
import logging

logger = logging.getLogger(__name__)


class NetflixAnalyzer:
    """
    Professional analyzer for Netflix dataset.
    
    Provides methods for statistical analysis, trend detection,
    and insight generation from Netflix catalog data.
    
    Example:
        >>> analyzer = NetflixAnalyzer(clean_df)
        >>> insights = analyzer.generate_insights()
        >>> trends = analyzer.analyze_trends()
    """
    
    def __init__(self, df: pd.DataFrame) -> None:
        """
        Initialize analyzer with cleaned dataset.
        
        Args:
            df: Cleaned Netflix DataFrame
        """
        self.df = df.copy()
        self.analysis_results: Dict[str, Any] = {}
        logger.info(f"NetflixAnalyzer initialized with {len(df)} records")
    
    def analyze_content_distribution(self) -> Dict[str, Any]:
        """
        Analyze content type distribution and characteristics.
        
        Returns:
            Dict with distribution analysis
        """
        distribution = {
            'total_records': len(self.df),
            'by_type': self.df['type'].value_counts().to_dict(),
            'by_type_pct': (self.df['type'].value_counts(normalize=True) * 100).round(2).to_dict(),
            'by_rating': self.df['rating'].value_counts().head(10).to_dict(),
            'by_country': self.df['primary_country'].value_counts().head(10).to_dict(),
            'year_range': {
                'min': int(self.df['release_year'].min()),
                'max': int(self.df['release_year'].max()),
                'mean': round(self.df['release_year'].mean(), 1)
            }
        }
        
        self.analysis_results['content_distribution'] = distribution
        logger.info("Content distribution analysis complete")
        return distribution
    
    def analyze_trends(self) -> Dict[str, Any]:
        """
        Analyze trends over time.
        
        Returns:
            Dict with trend analysis
        """
        # Yearly additions
        yearly = self.df.dropna(subset=['year_added']).groupby(['year_added', 'type']).size().unstack(fill_value=0)
        yearly['total'] = yearly.sum(axis=1)
        
        # Decade analysis
        self.df['decade'] = (self.df['release_year'] // 10) * 10
        decade = self.df.groupby(['decade', 'type']).size().unstack(fill_value=0)
        
        trends = {
            'yearly_additions': yearly.to_dict(),
            'peak_year': yearly['total'].idxmax() if not yearly.empty else None,
            'decade_distribution': decade.to_dict(),
            'growth_rate': self._calculate_growth_rate(yearly)
        }
        
        self.analysis_results['trends'] = trends
        logger.info("Trend analysis complete")
        return trends
    
    def _calculate_growth_rate(self, yearly_data: pd.DataFrame) -> Optional[float]:
        """Calculate average yearly growth rate."""
        if len(yearly_data) < 2:
            return None
        
        recent_years = yearly_data[yearly_data.index >= 2015]
        if len(recent_years) < 2:
            return None
        
        total_change = recent_years['total'].iloc[-1] - recent_years['total'].iloc[0]
        years = len(recent_years) - 1
        return round(total_change / years, 1) if years > 0 else None
    
    def analyze_directors(self, top_n: int = 10) -> Dict[str, Any]:
        """
        Analyze director productivity.
        
        Args:
            top_n: Number of top directors to return
            
        Returns:
            Dict with director analysis
        """
        directors_df = self.df[self.df['director'] != 'Not Available']
        
        # Split multiple directors
        all_directors = directors_df['director'].str.split(', ').explode()
        
        director_stats = {
            'top_directors': all_directors.value_counts().head(top_n).to_dict(),
            'total_unique_directors': all_directors.nunique(),
            'directors_with_multiple': (all_directors.value_counts() > 1).sum(),
            'avg_titles_per_director': round(len(directors_df) / all_directors.nunique(), 2)
        }
        
        self.analysis_results['directors'] = director_stats
        return director_stats
    
    def analyze_actors(self, top_n: int = 15) -> Dict[str, Any]:
        """
        Analyze actor frequency and cast characteristics.
        
        Args:
            top_n: Number of top actors to return
            
        Returns:
            Dict with actor analysis
        """
        cast_df = self.df[self.df['cast'] != 'Not Available']
        
        all_actors = cast_df['cast'].str.split(', ').explode()
        
        # Cast size analysis
        cast_df_copy = cast_df.copy()
        cast_df_copy['cast_size'] = cast_df_copy['cast'].str.split(', ').str.len()
        
        actor_stats = {
            'top_actors': all_actors.value_counts().head(top_n).to_dict(),
            'total_unique_actors': all_actors.nunique(),
            'avg_cast_size': round(cast_df_copy['cast_size'].mean(), 1),
            'max_cast_size': int(cast_df_copy['cast_size'].max()),
            'cast_size_distribution': cast_df_copy['cast_size'].value_counts().head(5).to_dict()
        }
        
        self.analysis_results['actors'] = actor_stats
        return actor_stats
    
    def analyze_keywords(self, top_n: int = 20) -> Dict[str, Any]:
        """
        Analyze keywords from descriptions using NLP.
        
        Args:
            top_n: Number of top keywords to return
            
        Returns:
            Dict with keyword analysis
        """
        # Combine all descriptions
        descriptions = ' '.join(self.df['description'].dropna()).lower()
        
        # Stop words
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'be', 'this',
            'that', 'his', 'her', 'he', 'she', 'they', 'when', 'who', 'where',
            'their', 'after', 'into', 'through', 'during', 'before', 'between',
            'once', 'here', 'there', 'all', 'each', 'which', 'will', 'about'
        }
        
        # Extract words
        words = re.findall(r'\b[a-z]+\b', descriptions)
        words = [w for w in words if w not in stop_words and len(w) > 2]
        
        # Count frequencies
        word_freq = Counter(words)
        
        # Theme analysis
        positive_words = ['love', 'family', 'heart', 'dream', 'hope', 'friend', 'happy', 'joy', 'warm']
        negative_words = ['dark', 'death', 'war', 'kill', 'crime', 'danger', 'fear', 'murder', 'violent']
        action_words = ['fight', 'battle', 'adventure', 'quest', 'mission', 'escape', 'rescue', 'chase']
        
        keyword_stats = {
            'top_keywords': dict(word_freq.most_common(top_n)),
            'total_unique_words': len(word_freq),
            'themes': {
                'positive': sum(word_freq[w] for w in positive_words if w in word_freq),
                'negative': sum(word_freq[w] for w in negative_words if w in word_freq),
                'action': sum(word_freq[w] for w in action_words if w in word_freq)
            }
        }
        
        self.analysis_results['keywords'] = keyword_stats
        return keyword_stats
    
    def analyze_seasonality(self) -> Dict[str, Any]:
        """
        Analyze monthly addition patterns.
        
        Returns:
            Dict with seasonality analysis
        """
        monthly = self.df.dropna(subset=['month_added']).groupby('month_added').size()
        
        month_names = {
            1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
            7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
        }
        
        monthly_named = {month_names.get(k, k): v for k, v in monthly.to_dict().items()}
        
        seasonality = {
            'by_month': monthly_named,
            'peak_month': max(monthly_named, key=monthly_named.get),
            'low_month': min(monthly_named, key=monthly_named.get),
            'average': round(monthly.mean(), 1)
        }
        
        self.analysis_results['seasonality'] = seasonality
        return seasonality
    
    def generate_insights(self) -> List[str]:
        """
        Generate key business insights.
        
        Returns:
            List of insight strings
        """
        insights = []
        
        # Content recency
        recent_pct = (self.df['release_year'] >= 2015).sum() / len(self.df) * 100
        insights.append(f"{recent_pct:.1f}% of content was released in 2015 or later")
        
        # TV Show growth
        recent_additions = self.df[self.df['year_added'] >= 2018]
        if len(recent_additions) > 0:
            tv_pct = (recent_additions['type'] == 'TV Show').sum() / len(recent_additions) * 100
            insights.append(f"{tv_pct:.1f}% of recent additions (2018+) are TV Shows")
        
        # US dominance
        us_pct = (self.df['primary_country'] == 'United States').sum() / len(self.df) * 100
        insights.append(f"{us_pct:.1f}% of content is from the United States")
        
        # International content
        intl_pct = (self.df['primary_country'] != 'United States').sum() / len(self.df) * 100
        insights.append(f"{intl_pct:.1f}% is international (non-US) content")
        
        # Rating distribution
        mature = self.df[self.df['rating'].isin(['TV-MA', 'TV-14', 'R'])].shape[0]
        mature_pct = mature / len(self.df) * 100
        insights.append(f"{mature_pct:.1f}% of content is rated TV-MA, TV-14, or R")
        
        # Content freshness
        avg_time_to_netflix = self.df['time_to_netflix'].mean()
        if not pd.isna(avg_time_to_netflix):
            insights.append(f"Average {avg_time_to_netflix:.1f} years between release and Netflix addition")
        
        self.analysis_results['insights'] = insights
        logger.info(f"Generated {len(insights)} insights")
        return insights
    
    def get_all_results(self) -> Dict[str, Any]:
        """
        Get all analysis results.
        
        Returns:
            Dict with all analyses
        """
        return self.analysis_results
    
    def export_results(self, output_path: str = "outputs/analysis_results.json") -> None:
        """
        Export all results to JSON.
        
        Args:
            output_path: Path to save results
        """
        import json
        from pathlib import Path
        
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(self.analysis_results, f, indent=2, default=str)
        
        logger.info(f"Analysis results exported to {output_path}")
