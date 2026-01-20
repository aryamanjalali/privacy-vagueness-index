"""
Privacy Vagueness Index Analysis
Analyzes privacy policies for vagueness, readability, and clusters them
"""

import os
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for compatibility
import matplotlib.pyplot as plt
import seaborn as sns
import textstat
import re
from typing import Dict, List, Tuple

class PrivacyVaguenessAnalyzer:
    """Analyzes privacy policies for vagueness and clusters them"""
    
    def __init__(self):
        # Get script directory to ensure paths work from any location
        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.policies_dir = os.path.join(script_dir, "data", "policies")
        self.results_dir = os.path.join(script_dir, "results")
        self.policies = {}
        self.df = None
        
        # Set of hedging words that indicate vagueness in policy language
        self.hedge_words = {
            'may', 'might', 'could', 'would', 'should', 'possibly', 'perhaps',
            'potentially', 'likely', 'unlikely', 'probably', 'sometimes', 'occasionally',
            'often', 'usually', 'generally', 'typically', 'commonly', 'frequently',
            'rarely', 'seldom', 'approximately', 'roughly', 'about', 'around',
            'somewhat', 'rather', 'quite', 'fairly', 'relatively', 'some',
            'certain', 'various', 'several', 'many', 'most', 'few', 'little',
            'appears', 'seems', 'suggests', 'indicates', 'implies', 'assumes',
            'presumably', 'supposedly', 'allegedly', 'reportedly', 'apparently'
        }
        
        # Ensure results directory exists
        os.makedirs(self.results_dir, exist_ok=True)
    
    def load_policies(self) -> Dict[str, str]:
        """Load privacy policy texts from files"""
        policies = {}
        
        if not os.path.exists(self.policies_dir):
            print(f"Error: Directory {self.policies_dir} does not exist")
            return policies
        
        for filename in os.listdir(self.policies_dir):
            if filename.endswith('.txt') and filename != 'metadata.json':
                company = filename.replace('.txt', '').replace('_', ' ').title()
                filepath = os.path.join(self.policies_dir, filename)
                
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        text = f.read()
                    policies[company] = text
                    print(f"Loaded: {company} ({len(text)} characters)")
                except Exception as e:
                    print(f"Error loading {filename}: {str(e)}")
        
        self.policies = policies
        return policies
    
    def calculate_vagueness_score(self, text: str) -> float:
        """
        Calculate vagueness score based on hedge words
        
        Args:
            text: Policy text
            
        Returns:
            Vagueness score (0-1)
        """
        if not text:
            return 0.0
        
        # Tokenize text into words (lowercase for case-insensitive matching)
        words = re.findall(r'\b\w+\b', text.lower())
        total_words = len(words)
        
        if total_words == 0:
            return 0.0
        
        # Count occurrences of hedge words
        hedge_count = sum(1 for word in words if word in self.hedge_words)
        
        # Calculate vagueness as ratio of hedge words to total words
        vagueness = hedge_count / total_words
        
        return vagueness
    
    def calculate_readability_score(self, text: str) -> float:
        """
        Calculate Flesch Reading Ease score
        
        Args:
            text: Policy text
            
        Returns:
            Readability score (0-100, higher = easier to read)
        """
        if not text:
            return 0.0
        
        try:
            score = textstat.flesch_reading_ease(text)
            return score
        except Exception:
            # Return 0 if readability calculation fails
            return 0.0
    
    def extract_features(self) -> pd.DataFrame:
        """Extract features from all policies"""
        if not self.policies:
            self.load_policies()
        
        if not self.policies:
            raise ValueError("No policies loaded. Run scraper.py first or add fallback files.")
        
        data = []
        
        for company, text in self.policies.items():
            # Extract basic text statistics
            word_count = len(re.findall(r'\b\w+\b', text))
            char_count = len(text)
            sentence_count = len(re.findall(r'[.!?]+', text))
            
            # Calculate vagueness and readability scores
            vagueness = self.calculate_vagueness_score(text)
            readability = self.calculate_readability_score(text)
            
            # Count absolute number of hedge words
            words = re.findall(r'\b\w+\b', text.lower())
            hedge_count = sum(1 for word in words if word in self.hedge_words)
            
            data.append({
                'Company': company,
                'Word_Count': word_count,
                'Char_Count': char_count,
                'Sentence_Count': sentence_count,
                'Hedge_Word_Count': hedge_count,
                'Vagueness_Score': vagueness,
                'Readability_Score': readability,
                'Text': text
            })
        
        self.df = pd.DataFrame(data)
        return self.df
    
    def calculate_tfidf_features(self) -> np.ndarray:
        """Calculate TF-IDF features for clustering"""
        if self.df is None:
            self.extract_features()
        
        # Create TF-IDF vectors with parameters optimized for policy documents
        vectorizer = TfidfVectorizer(
            max_features=100,        # Limit to top 100 terms
            stop_words='english',    # Remove common English stop words
            ngram_range=(1, 2),      # Include single words and bigrams
            min_df=2,                # Term must appear in at least 2 documents
            max_df=0.95              # Exclude terms appearing in >95% of documents
        )
        
        tfidf_matrix = vectorizer.fit_transform(self.df['Text'])
        return tfidf_matrix.toarray()
    
    def perform_clustering(self, n_clusters: int = 3) -> Tuple[np.ndarray, KMeans]:
        """
        Perform K-Means clustering on policies
        
        Args:
            n_clusters: Number of clusters
            
        Returns:
            Cluster labels and fitted model
        """
        # Get TF-IDF feature vectors
        tfidf_features = self.calculate_tfidf_features()
        
        # Apply K-Means clustering with fixed random state for reproducibility
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        cluster_labels = kmeans.fit_predict(tfidf_features)
        
        return cluster_labels, kmeans
    
    def visualize_clusters(self, cluster_labels: np.ndarray, output_file: str = "cluster_plot.png"):
        """
        Visualize clusters using PCA
        
        Args:
            cluster_labels: Cluster assignments
            output_file: Output filename
        """
        # Get TF-IDF feature vectors
        tfidf_features = self.calculate_tfidf_features()
        
        # Reduce dimensionality to 2D using PCA for visualization
        pca = PCA(n_components=2, random_state=42)
        features_2d = pca.fit_transform(tfidf_features)
        
        # Create figure for cluster visualization
        plt.figure(figsize=(12, 8))
        
        # Plot points colored by cluster assignment
        scatter = plt.scatter(
            features_2d[:, 0],
            features_2d[:, 1],
            c=cluster_labels,
            cmap='viridis',
            s=100,
            alpha=0.6,
            edgecolors='black',
            linewidths=1.5
        )
        
        # Add company labels
        for i, company in enumerate(self.df['Company']):
            plt.annotate(
                company,
                (features_2d[i, 0], features_2d[i, 1]),
                fontsize=8,
                ha='center',
                va='bottom'
            )
        
        plt.xlabel(f'First Principal Component (Explained Variance: {pca.explained_variance_ratio_[0]:.2%})', fontsize=12)
        plt.ylabel(f'Second Principal Component (Explained Variance: {pca.explained_variance_ratio_[1]:.2%})', fontsize=12)
        plt.title('Privacy Policy Clusters (K-Means with PCA Visualization)', fontsize=14, fontweight='bold')
        plt.colorbar(scatter, label='Cluster')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        output_path = os.path.join(self.results_dir, output_file)
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"Cluster visualization saved to {output_path}")
        plt.close()
    
    def generate_ranking(self) -> pd.DataFrame:
        """Generate vagueness ranking of companies"""
        if self.df is None:
            self.extract_features()
        
        # Sort by vagueness score (descending)
        ranking = self.df.sort_values('Vagueness_Score', ascending=False).copy()
        
        # Add rank
        ranking['Rank'] = range(1, len(ranking) + 1)
        
        # Reorder columns
        columns_order = ['Rank', 'Company', 'Vagueness_Score', 'Readability_Score', 
                        'Word_Count', 'Hedge_Word_Count', 'Char_Count', 'Sentence_Count']
        ranking = ranking[columns_order]
        
        # Round numeric columns
        ranking['Vagueness_Score'] = ranking['Vagueness_Score'].round(6)
        ranking['Readability_Score'] = ranking['Readability_Score'].round(2)
        
        return ranking
    
    def save_results(self):
        """Save all analysis results"""
        if self.df is None:
            self.extract_features()
        
        # Generate ranking
        ranking = self.generate_ranking()
        
        # Save ranking CSV
        ranking_path = os.path.join(self.results_dir, 'vagueness_ranking.csv')
        ranking.to_csv(ranking_path, index=False)
        print(f"\nVagueness ranking saved to {ranking_path}")
        
        # Perform clustering
        cluster_labels, kmeans_model = self.perform_clustering(n_clusters=3)
        self.df['Cluster'] = cluster_labels
        
        # Add cluster information to ranking
        cluster_map = dict(zip(self.df['Company'], self.df['Cluster']))
        ranking['Cluster'] = ranking['Company'].map(cluster_map)
        
        # Save updated ranking
        ranking.to_csv(ranking_path, index=False)
        
        # Visualize clusters
        self.visualize_clusters(cluster_labels)
        
        # Generate summary statistics
        self.generate_summary_statistics(ranking, cluster_labels)
        
        return ranking
    
    def generate_summary_statistics(self, ranking: pd.DataFrame, cluster_labels: np.ndarray):
        """Generate and print summary statistics"""
        print("\n" + "=" * 60)
        print("PRIVACY VAGUENESS INDEX - SUMMARY STATISTICS")
        print("=" * 60)
        
        print(f"\nTotal Companies Analyzed: {len(ranking)}")
        print(f"\nVagueness Score Statistics:")
        print(f"  Mean: {ranking['Vagueness_Score'].mean():.6f}")
        print(f"  Median: {ranking['Vagueness_Score'].median():.6f}")
        print(f"  Std Dev: {ranking['Vagueness_Score'].std():.6f}")
        print(f"  Min: {ranking['Vagueness_Score'].min():.6f}")
        print(f"  Max: {ranking['Vagueness_Score'].max():.6f}")
        
        print(f"\nTop 5 Most Vague Policies:")
        for idx, row in ranking.head(5).iterrows():
            print(f"  {row['Rank']}. {row['Company']}: {row['Vagueness_Score']:.6f}")
        
        print(f"\nTop 5 Least Vague Policies:")
        for idx, row in ranking.tail(5).iterrows():
            print(f"  {row['Rank']}. {row['Company']}: {row['Vagueness_Score']:.6f}")
        
        print(f"\nReadability Statistics:")
        print(f"  Mean: {ranking['Readability_Score'].mean():.2f}")
        print(f"  Median: {ranking['Readability_Score'].median():.2f}")
        print(f"  Most Readable: {ranking.loc[ranking['Readability_Score'].idxmax(), 'Company']} ({ranking['Readability_Score'].max():.2f})")
        print(f"  Least Readable: {ranking.loc[ranking['Readability_Score'].idxmin(), 'Company']} ({ranking['Readability_Score'].min():.2f})")
        
        print(f"\nCluster Distribution:")
        cluster_counts = pd.Series(cluster_labels).value_counts().sort_index()
        for cluster_id, count in cluster_counts.items():
            companies = ranking[ranking['Cluster'] == cluster_id]['Company'].tolist()
            print(f"  Cluster {cluster_id}: {count} companies - {', '.join(companies)}")
        
        print("=" * 60)


if __name__ == "__main__":
    analyzer = PrivacyVaguenessAnalyzer()
    
    print("=" * 60)
    print("Privacy Vagueness Index Analysis")
    print("=" * 60)
    
    # Load policies
    print("\n[Step 1] Loading privacy policies...")
    policies = analyzer.load_policies()
    
    if not policies:
        print("\nERROR: No policies found!")
        print("Please run scraper.py first or add policy text files to data/fallback/")
        exit(1)
    
    # Extract features
    print("\n[Step 2] Extracting features...")
    df = analyzer.extract_features()
    print(f"Analyzed {len(df)} policies")
    
    # Perform analysis
    print("\n[Step 3] Performing clustering analysis...")
    cluster_labels, kmeans = analyzer.perform_clustering(n_clusters=3)
    
    # Save results
    print("\n[Step 4] Saving results...")
    ranking = analyzer.save_results()
    
    print("\n" + "=" * 60)
    print("Analysis Complete!")
    print("=" * 60)
    print(f"\nResults saved to: results/")
    print(f"  - vagueness_ranking.csv")
    print(f"  - cluster_plot.png")

