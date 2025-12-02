from pathlib import Path
from crew_setup import data_science_crew

def main() -> None:
    # Example: Business context and CSV path
    business_context = ( 
    "We need to analyze the physicochemical properties of red and white wine variants "
    "to predict their quality ratings given by sensory experts (on a scale of 0 to 10). "
    "The goal is to understand which chemical factors (e.g., alcohol content, "
    "volatile acidity, sulphates) are the most significant predictors of high quality, "
    "which can help winemakers optimize production processes and meet consumer preferences."
    )
    csv_path = "data/WineQT.csv" # Replace with actual CSV path (e.g., winequality-red.csv or winequality-white.csv)

    
    print("=" * 70)
    print("MULTI-AGENT DATA SCIENCE ANALYSIS")
    print("=" * 70)
    print(f"Business Context: {business_context[:100]}...")
    print(f"CSV Path: {csv_path}")
    print("=" * 70)
    print()
    
    # Run the crew with the provided inputs
    result = data_science_crew.kickoff(
        inputs={
            "business_context": business_context,
            "csv_path": csv_path,
        }
    )
    
    # Save report to markdown file
    output_path = Path("report_final.md")
    output_path.write_text(str(result), encoding="utf-8")
    print("\n" + "=" * 70)
    print(f"✓ Report saved to {output_path.name}")
    print("=" * 70)

if __name__ == "__main__":
    main()
