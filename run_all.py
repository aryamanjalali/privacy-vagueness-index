"""
Main script to run the complete Privacy Vagueness Index pipeline
"""

import os
import sys

def main():
    """Run the complete analysis pipeline"""
    print("=" * 70)
    print("Privacy Vagueness Index - Complete Analysis Pipeline")
    print("=" * 70)
    
    # Step 1: Scraping
    print("\n[STEP 1] Scraping Privacy Policies...")
    print("-" * 70)
    try:
        from scraper import PrivacyPolicyScraper
        scraper = PrivacyPolicyScraper()
        results = scraper.scrape_all(use_fallback=True)
        scraper.save_metadata(results)
        
        if not results:
            print("\nWARNING: No policies were scraped!")
            print("Please check:")
            print("  1. Internet connection")
            print("  2. URLs are accessible")
            print("  3. Fallback files exist in data/fallback/")
            print("\nAttempting to continue with existing files if available...")
    except ImportError as e:
        print(f"Error importing scraper module: {str(e)}")
        print("Make sure scraper.py exists in the current directory")
        sys.exit(1)
    except Exception as e:
        print(f"Error during scraping: {str(e)}")
        print("Continuing with existing files if available...")
    
    # Step 2: Analysis
    print("\n[STEP 2] Running Analysis...")
    print("-" * 70)
    try:
        from analysis import PrivacyVaguenessAnalyzer
        analyzer = PrivacyVaguenessAnalyzer()
        
        # Load policies from files
        policies = analyzer.load_policies()
        if not policies:
            print("\nERROR: No policies found!")
            print("Please ensure policy files exist in data/policies/ or data/fallback/")
            print("Run scraper.py first or add manual policy files.")
            sys.exit(1)
    except ImportError as e:
        print(f"Error importing analysis module: {str(e)}")
        print("Make sure analysis.py exists in the current directory")
        sys.exit(1)
        
        # Extract features
        df = analyzer.extract_features()
        print(f"Analyzed {len(df)} policies")
        
        # Perform clustering
        cluster_labels, kmeans = analyzer.perform_clustering(n_clusters=3)
        
        # Save results
        ranking = analyzer.save_results()
        
        print("\n" + "=" * 70)
        print("ANALYSIS COMPLETE!")
        print("=" * 70)
        print(f"\nResults saved to: results/")
        print(f"  - vagueness_ranking.csv")
        print(f"  - cluster_plot.png")
        print("\nCheck project_report.md for detailed documentation.")
        
    except Exception as e:
        print(f"\nERROR during analysis: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

