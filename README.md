# 🎯 TOPSIS Assignment - Complete Implementation

## 📚 Assignment Overview

This project implements TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) - a multi-criteria decision analysis method - in three parts:

1. **Part I**: Command-Line Program
2. **Part II**: Python Package & PyPI Upload
3. **Part III**: Web Service with Email Functionality

---

## 🧮 TOPSIS Methodology Explained

### What is TOPSIS?

TOPSIS ranks alternatives based on their geometric distance from the ideal solution. The best alternative is closest to the ideal best and farthest from the ideal worst.

### Mathematical Steps:

1. **Normalization**: Convert decision matrix to comparable scale
   $$r_{ij} = \frac{x_{ij}}{\sqrt{\sum_{i=1}^{m} x_{ij}^2}}$$

2. **Weighted Normalized Matrix**: Apply weights
   $$v_{ij} = w_j \times r_{ij}$$

3. **Ideal Solutions**:
   - **Ideal Best (V+)**: Best value for each criterion
   - **Ideal Worst (V-)**: Worst value for each criterion

4. **Distance Calculation**:
   - Distance from ideal best: $S_i^+ = \sqrt{\sum_{j=1}^{n} (v_{ij} - v_j^+)^2}$
   - Distance from ideal worst: $S_i^- = \sqrt{\sum_{j=1}^{n} (v_{ij} - v_j^-)^2}$

5. **TOPSIS Score**:
   $$P_i = \frac{S_i^-}{S_i^+ + S_i^-}$$

6. **Ranking**: Higher score = Better alternative (Rank 1 is best)

---

## 📁 Project Structure

```
Topsis/
├── topsis.py                        # Part I: CLI Program
├── data.xlsx                        # Sample input file
├── requirements.txt                 # Dependencies
│
├── Topsis-YourName-RollNumber/      # Part II: Python Package
│   ├── __init__.py
│   ├── __main__.py
│   ├── topsis.py
│   ├── setup.py
│   ├── README.md
│   ├── LICENSE
│   ├── MANIFEST.in
│   └── .gitignore
│
└── WebApp/                          # Part III: Web Service
    ├── app.py
    ├── requirements.txt
    ├── templates/
    │   └── index.html
    ├── uploads/                     # Uploaded files
    └── results/                     # Generated results
```

---

## 🚀 PART I: Command-Line Program

### Installation

```bash
pip install pandas numpy openpyxl
```

### Usage

```bash
python topsis.py <InputFile.xlsx> <Weights> <Impacts> <OutputFile.xlsx>
```

### Example

```bash
python topsis.py data.xlsx "1,1,1,2,1" "+,+,-,+,+" output.xlsx
```

### Input File Format (data.xlsx)

| Fund Name | P1   | P2   | P3  | P4   | P5    |
|-----------|------|------|-----|------|-------|
| M1        | 0.84 | 0.71 | 6.7 | 42.1 | 12.59 |
| M2        | 0.91 | 0.83 | 7.0 | 31.7 | 10.11 |
| ...       | ...  | ...  | ... | ...  | ...   |

**Requirements**:
- First column: Alternative names (non-numeric)
- Remaining columns: Numeric criteria values
- Minimum 3 columns required

### Parameters

- **Weights**: Comma-separated numbers (e.g., `"1,1,1,2,1"`)
- **Impacts**: `+` (benefit/higher is better) or `-` (cost/lower is better)
  - Example: `"+,+,-,+,+"` for 5 criteria

### Output Format

Same as input with two additional columns:
- **Topsis Score**: Performance score (0-1, higher is better)
- **Rank**: Ranking (1 = best alternative)

### Error Handling

The program validates:
- ✅ Correct number of arguments (4 required)
- ✅ File existence
- ✅ Excel format (.xlsx)
- ✅ Minimum 3 columns
- ✅ Numeric values in criteria columns
- ✅ Matching counts: weights = impacts = criteria
- ✅ Valid impacts (+ or - only)
- ✅ Comma separation in weights and impacts

---

## 📦 PART II: Python Package & PyPI

### Package Structure

**Before uploading to PyPI, customize these files:**

1. **Rename folder**: `Topsis-YourName-RollNumber` → `Topsis-Shyam-10155792`
2. **Update setup.py**: Change name, author, email, URLs
3. **Update __init__.py**: Change author info
4. **Update README.md**: Add your details

### Building the Package

```bash
cd Topsis-YourName-RollNumber

# Install build tools
pip install setuptools wheel twine

# Build the package
python setup.py sdist bdist_wheel
```

This creates:
- `dist/Topsis-YourName-RollNumber-1.0.0.tar.gz`
- `dist/Topsis_YourName_RollNumber-1.0.0-py3-none-any.whl`

### Uploading to PyPI

#### 1. Create PyPI Account
- Go to [pypi.org](https://pypi.org/)
- Register for an account
- Verify your email

#### 2. Create API Token
- Go to Account Settings → API Tokens
- Click "Add API token"
- Set scope to "Entire account"
- Copy the token (starts with `pypi-`)

#### 3. Upload Package

```bash
# Upload to PyPI
twine upload dist/*

# When prompted:
# Username: __token__
# Password: <paste your API token>
```

#### 4. Install and Test

```bash
# Install your package
pip install Topsis-YourName-RollNumber

# Test it
python -m Topsis-YourName-RollNumber data.xlsx "1,1,1,2" "+,+,-,+" output.xlsx
```

### Using as Python Module

```python
from Topsis_YourName_RollNumber import topsis_analysis

result_df = topsis_analysis(
    input_file='data.xlsx',
    weights='1,1,1,2,1',
    impacts='+,+,-,+,+',
    output_file='output.xlsx'
)

print(result_df)
```

---

## 🌐 PART III: Web Service

### Setup

```bash
cd WebApp
pip install -r requirements.txt
```

### Configuration

**⚠️ IMPORTANT**: Configure email settings in `app.py`

For Gmail:
1. Enable 2-Factor Authentication
2. Generate "App Password":
   - Google Account → Security → 2-Step Verification → App Passwords
   - Select "Mail" and "Windows Computer"
   - Copy the 16-character password

3. Update in `app.py` (around line 118):
```python
from_email = "your-email@gmail.com"      # Your Gmail
password = "your-16-char-app-password"   # App password (not regular password)
```

### Running the Server

```bash
python app.py
```

Access at: `http://127.0.0.1:5000`

### Features

1. **File Upload**: Upload Excel file (.xlsx)
2. **Input Validation**:
   - Weights must equal impacts count
   - Impacts must be + or -
   - Email format validation
   - File structure validation

3. **Analysis**: Performs TOPSIS calculation
4. **Email**: Sends results to provided email
5. **Download**: Direct download of results

### Web Interface

The web service provides:
- Beautiful, modern UI
- Real-time validation
- Loading indicators
- Top 3 results display
- Download button for full results
- Error messages

---

## 🧪 Testing the Complete Solution

### Test Case 1: Valid Input

```bash
# CLI
python topsis.py data.xlsx "1,1,1,2,1" "+,+,-,+,+" output.xlsx

# Package (after installation)
python -m Topsis-YourName-RollNumber data.xlsx "1,1,1,2,1" "+,+,-,+,+" result.xlsx

# Web Service
# Use the web interface at http://127.0.0.1:5000
```

### Test Case 2: Error Cases

```bash
# Wrong number of arguments
python topsis.py data.xlsx "1,1,1" "+,+,-,+,+"

# File not found
python topsis.py missing.xlsx "1,1,1,2,1" "+,+,-,+,+" output.xlsx

# Mismatched weights/impacts
python topsis.py data.xlsx "1,1,1" "+,+,-,+,+" output.xlsx

# Invalid impacts
python topsis.py data.xlsx "1,1,1,2,1" "+,+,*,+,+" output.xlsx
```

---

## 📊 Sample Data

The provided `data.xlsx` contains mutual fund data with 5 criteria:
- **P1, P2**: Performance metrics (+ impact - higher is better)
- **P3**: Risk metric (- impact - lower is better)
- **P4, P5**: Return metrics (+ impact - higher is better)

---

## 🔧 Dependencies

### Core Requirements
- Python >= 3.7
- pandas >= 1.0.0
- numpy >= 1.18.0
- openpyxl >= 3.0.0 (for Excel support)

### Web Service Additional
- Flask >= 2.0.0

### Development Tools
- setuptools
- wheel
- twine

---

## 🎓 Assumptions

1. **Input File**:
   - First column contains alternative names
   - All other columns are numeric criteria
   - No missing values

2. **Weights**:
   - All positive numbers
   - Can be integers or decimals

3. **Impacts**:
   - Only '+' or '-' characters
   - Must match number of criteria

4. **Email** (Web Service):
   - Valid email format
   - Gmail SMTP used (can be changed to other providers)

5. **File Formats**:
   - Input: Excel (.xlsx)
   - Output: Excel (.xlsx)

---

## 📝 Academic Submission Checklist

### Part I - CLI Program ✅
- [x] topsis.py implementation
- [x] All validations included
- [x] Error handling for all cases
- [x] Sample data.xlsx provided
- [x] Clear error messages

### Part II - Python Package ✅
- [x] Proper package structure
- [x] setup.py configured
- [x] README.md with instructions
- [x] LICENSE file
- [x] __init__.py and __main__.py
- [x] Installation guide
- [x] PyPI upload instructions

### Part III - Web Service ✅
- [x] Flask application
- [x] HTML interface
- [x] File upload functionality
- [x] Input validation
- [x] Email functionality
- [x] Download results
- [x] Error handling

---

## 🐛 Troubleshooting

### Common Issues

1. **"ModuleNotFoundError: No module named 'openpyxl'"**
   ```bash
   pip install openpyxl
   ```

2. **Email not sending**
   - Check Gmail App Password is correct
   - Enable less secure apps (not recommended) OR use App Password
   - Check internet connection

3. **"UnicodeEncodeError" in terminal**
   - This is a Windows console encoding issue
   - Results are still saved correctly
   - Or use: `chcp 65001` before running

4. **"File not found"**
   - Use absolute paths or ensure file is in current directory
   - Check file extension (.xlsx)

---

## 📧 Support

For any issues or questions:
- Check error messages carefully
- Review validation requirements
- Ensure all dependencies are installed

---

## 📄 License

MIT License - Feel free to use for academic purposes

---

## 👨‍🎓 Author Information

**Name**: Your Name  
**Roll Number**: Your Roll Number  
**Course**: [Your Course Name]  
**Date**: January 2026

---

## 🎯 Conclusion

This implementation provides a complete, production-ready TOPSIS solution with:
- Robust error handling
- Clear documentation
- Multiple interfaces (CLI, Package, Web)
- Email functionality
- Professional code structure

All requirements from the assignment have been fulfilled! 🎉
