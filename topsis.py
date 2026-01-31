"""
TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)
Command-line program for multi-criteria decision analysis

Usage: python topsis.py <InputDataFile> <Weights> <Impacts> <OutputResultFileName>
Example: python topsis.py data.xlsx "1,1,1,2" "+,+,-,+" output.xlsx
"""

import sys
import pandas as pd
import numpy as np
import os


def validate_inputs(args):
    """
    Validate command-line arguments and input constraints
    """
    # Check number of arguments
    if len(args) != 5:
        print("❌ Error: Incorrect number of arguments!")
        print("Usage: python topsis.py <InputDataFile> <Weights> <Impacts> <OutputResultFileName>")
        print("Example: python topsis.py data.xlsx \"1,1,1,2\" \"+,+,-,+\" output.xlsx")
        sys.exit(1)
    
    input_file = args[1]
    weights_str = args[2]
    impacts_str = args[3]
    output_file = args[4]
    
    # Check if input file exists
    if not os.path.isfile(input_file):
        print(f"❌ Error: File '{input_file}' not found!")
        sys.exit(1)
    
    # Check if file is Excel
    if not input_file.endswith('.xlsx'):
        print("❌ Error: Input file must be an Excel file (.xlsx)!")
        sys.exit(1)
    
    # Read the Excel file
    try:
        df = pd.read_excel(input_file, engine='openpyxl')
    except Exception as e:
        print(f"❌ Error reading Excel file: {e}")
        sys.exit(1)
    
    # Check minimum columns (at least 3: 1 for alternatives + 2 for criteria)
    if df.shape[1] < 3:
        print(f"❌ Error: Input file must contain at least 3 columns!")
        print(f"   Found: {df.shape[1]} columns")
        sys.exit(1)
    
    # Check if criteria columns (2nd to last) are numeric
    criteria_columns = df.columns[1:]
    for col in criteria_columns:
        if not pd.api.types.is_numeric_dtype(df[col]):
            print(f"❌ Error: Column '{col}' contains non-numeric values!")
            print("   All criteria columns (2nd to last) must be numeric.")
            sys.exit(1)
    
    # Parse weights
    try:
        weights = [float(w.strip()) for w in weights_str.split(',')]
    except ValueError:
        print("❌ Error: Weights must be numeric values separated by commas!")
        print(f"   Example: \"1,1,1,2\" or \"0.5,0.3,0.2\"")
        sys.exit(1)
    
    # Parse impacts
    impacts = [i.strip() for i in impacts_str.split(',')]
    
    # Check if all impacts are + or -
    for impact in impacts:
        if impact not in ['+', '-']:
            print(f"❌ Error: Invalid impact '{impact}'!")
            print("   Impacts must be '+' (benefit) or '-' (cost) only.")
            sys.exit(1)
    
    # Check if number of weights matches number of criteria
    num_criteria = len(criteria_columns)
    if len(weights) != num_criteria:
        print(f"❌ Error: Number of weights ({len(weights)}) does not match number of criteria ({num_criteria})!")
        sys.exit(1)
    
    # Check if number of impacts matches number of criteria
    if len(impacts) != num_criteria:
        print(f"❌ Error: Number of impacts ({len(impacts)}) does not match number of criteria ({num_criteria})!")
        sys.exit(1)
    
    return df, weights, impacts, output_file


def normalize_matrix(df):
    """
    Normalize the decision matrix using vector normalization
    Formula: r_ij = x_ij / sqrt(sum(x_ij^2))
    """
    criteria_data = df.iloc[:, 1:].values
    
    # Calculate the square root of sum of squares for each column
    norms = np.sqrt(np.sum(criteria_data**2, axis=0))
    
    # Normalize
    normalized = criteria_data / norms
    
    return normalized


def apply_weights(normalized_matrix, weights):
    """
    Apply weights to the normalized matrix
    Formula: v_ij = w_j * r_ij
    """
    return normalized_matrix * weights


def calculate_ideal_solutions(weighted_matrix, impacts):
    """
    Calculate ideal best (V+) and ideal worst (V-) solutions
    For '+' (benefit): V+ = max, V- = min
    For '-' (cost): V+ = min, V- = max
    """
    ideal_best = []
    ideal_worst = []
    
    for i, impact in enumerate(impacts):
        if impact == '+':
            ideal_best.append(np.max(weighted_matrix[:, i]))
            ideal_worst.append(np.min(weighted_matrix[:, i]))
        else:  # impact == '-'
            ideal_best.append(np.min(weighted_matrix[:, i]))
            ideal_worst.append(np.max(weighted_matrix[:, i]))
    
    return np.array(ideal_best), np.array(ideal_worst)


def calculate_distances(weighted_matrix, ideal_best, ideal_worst):
    """
    Calculate Euclidean distance from ideal best (S+) and ideal worst (S-)
    S+ = sqrt(sum((v_ij - v_j+)^2))
    S- = sqrt(sum((v_ij - v_j-)^2))
    """
    distance_to_best = np.sqrt(np.sum((weighted_matrix - ideal_best)**2, axis=1))
    distance_to_worst = np.sqrt(np.sum((weighted_matrix - ideal_worst)**2, axis=1))
    
    return distance_to_best, distance_to_worst


def calculate_topsis_score(distance_to_best, distance_to_worst):
    """
    Calculate TOPSIS performance score
    Formula: P_i = S- / (S+ + S-)
    Score ranges from 0 to 1 (higher is better)
    """
    scores = distance_to_worst / (distance_to_best + distance_to_worst)
    return scores


def calculate_rank(scores):
    """
    Calculate ranks (1 = best, higher number = worse)
    """
    # argsort returns indices that would sort the array
    # We want descending order, so we negate or use [::-1]
    temp = scores.argsort()
    ranks = np.empty_like(temp)
    ranks[temp] = np.arange(len(scores), 0, -1)
    
    return ranks


def topsis(input_file, weights, impacts, output_file):
    """
    Main TOPSIS algorithm implementation
    """
    # Step 1: Normalize the decision matrix
    normalized = normalize_matrix(input_file)
    
    # Step 2: Apply weights
    weighted = apply_weights(normalized, weights)
    
    # Step 3: Calculate ideal best and ideal worst
    ideal_best, ideal_worst = calculate_ideal_solutions(weighted, impacts)
    
    # Step 4: Calculate distances
    dist_to_best, dist_to_worst = calculate_distances(weighted, ideal_best, ideal_worst)
    
    # Step 5: Calculate TOPSIS scores
    scores = calculate_topsis_score(dist_to_best, dist_to_worst)
    
    # Step 6: Calculate ranks
    ranks = calculate_rank(scores)
    
    return scores, ranks


def main():
    """
    Main function to execute TOPSIS from command line
    """
    print("=" * 60)
    print("TOPSIS - Multi-Criteria Decision Analysis")
    print("=" * 60)
    
    # Validate inputs
    df, weights, impacts, output_file = validate_inputs(sys.argv)
    
    print(f"✓ Input file: {sys.argv[1]}")
    print(f"✓ Alternatives: {df.shape[0]}")
    print(f"✓ Criteria: {df.shape[1] - 1}")
    print(f"✓ Weights: {weights}")
    print(f"✓ Impacts: {impacts}")
    print()
    
    # Run TOPSIS algorithm
    print("Running TOPSIS algorithm...")
    scores, ranks = topsis(df, weights, impacts, output_file)
    
    # Add results to dataframe
    df['Topsis Score'] = scores
    df['Rank'] = ranks.astype(int)
    
    # Save to output file
    df.to_excel(output_file, index=False, engine='openpyxl')
    
    print(f"✓ Results saved to: {output_file}")
    print()
    print("=" * 60)
    print("Top 3 Alternatives:")
    print("=" * 60)
    
    # Display top 3 results
    top_3 = df.nsmallest(3, 'Rank')
    for idx, row in top_3.iterrows():
        print(f"Rank {int(row['Rank'])}: {row.iloc[0]} (Score: {row['Topsis Score']:.4f})")
    
    print("=" * 60)
    print("✓ TOPSIS analysis completed successfully!")


if __name__ == "__main__":
    main()
