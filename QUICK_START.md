# 🚀 Quick Start Guide - TOPSIS Assignment

## ⚡ Test All Three Parts in 5 Minutes

### Prerequisites
```bash
cd c:\Users\ASUS\Downloads\Topsis
pip install pandas numpy openpyxl flask
```

---

## 📍 PART I: CLI Program (1 minute)

```bash
# Test the CLI program
python topsis.py data.xlsx "1,1,1,2,1" "+,+,-,+,+" output.xlsx
```

**Expected Output:**
```
============================================================
TOPSIS - Multi-Criteria Decision Analysis
============================================================
✓ Input file: data.xlsx
✓ Alternatives: 8
✓ Criteria: 5
✓ Weights: [1, 1, 1, 2, 1]
✓ Impacts: ['+', '+', '-', '+', '+']

Running TOPSIS algorithm...
✓ Results saved to: output.xlsx

============================================================
Top 3 Alternatives:
============================================================
Rank 1: M5 (Score: 0.xxxx)
Rank 2: M8 (Score: 0.xxxx)
Rank 3: M6 (Score: 0.xxxx)
============================================================
✓ TOPSIS analysis completed successfully!
```

**Check output.xlsx** - it should have 2 new columns: "Topsis Score" and "Rank"

---

## 📍 PART II: Python Package (2 minutes)

### Test Package Locally (Without PyPI)

```bash
cd Topsis-YourName-RollNumber

# Test as module
python -m . ../data.xlsx "1,1,1,2,1" "+,+,-,+,+" test_output.xlsx
```

### Build & Upload to PyPI

**⚠️ Before uploading, customize:**
1. Rename folder: `Topsis-YourName-RollNumber` → `Topsis-Shyam-10155792`
2. Update in all files:
   - setup.py (lines 10, 11, 12, 14)
   - __init__.py (lines 4, 5)

```bash
# Install build tools
pip install setuptools wheel twine

# Build the package
python setup.py sdist bdist_wheel

# Upload to PyPI
twine upload dist/*
# Username: __token__
# Password: <your PyPI API token>

# Test installation
pip install Topsis-YourName-RollNumber

# Run installed package
python -m Topsis-YourName-RollNumber data.xlsx "1,1,1,2,1" "+,+,-,+,+" result.xlsx
```

---

## 📍 PART III: Web Service (2 minutes)

### Setup Email (⚠️ IMPORTANT)

Edit `WebApp/app.py` (lines 118-119):

```python
from_email = "your-email@gmail.com"        # Your Gmail address
password = "abcd efgh ijkl mnop"           # Your 16-char App Password
```

**Get Gmail App Password:**
1. Go to: https://myaccount.google.com/security
2. Enable 2-Step Verification
3. Go to "App passwords"
4. Generate password for "Mail" / "Windows Computer"
5. Copy the 16-character password

### Run Web Service

```bash
cd WebApp
python app.py
```

**Expected Output:**
```
============================================================
TOPSIS Web Service
============================================================
Server starting...
Access the application at: http://127.0.0.1:5000
============================================================
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
```

### Test in Browser

1. Open: http://127.0.0.1:5000
2. Upload `data.xlsx`
3. Enter Weights: `1,1,1,2,1`
4. Enter Impacts: `+,+,-,+,+`
5. Enter your email
6. Click "Analyze with TOPSIS"
7. Check your email for results!

---

## 🧪 Test Error Handling

### CLI Program

```bash
# Wrong arguments count
python topsis.py data.xlsx

# File not found
python topsis.py missing.xlsx "1,1,1,2,1" "+,+,-,+,+" out.xlsx

# Mismatched weights
python topsis.py data.xlsx "1,1,1" "+,+,-,+,+" out.xlsx

# Invalid impacts
python topsis.py data.xlsx "1,1,1,2,1" "+,+,*,+,+" out.xlsx

# Less than 3 columns
python topsis.py test_error_cases.csv "1" "+" out.xlsx
```

Each should show a clear error message!

---

## 📊 Sample Data Explanation

**data.xlsx contains:**
- 8 mutual funds (M1 to M8)
- 5 criteria (P1 to P5)

**Recommended weights and impacts:**
```
Weights: 1,1,1,2,1
Impacts: +,+,-,+,+

Meaning:
P1 (+) - Higher is better (e.g., Returns)
P2 (+) - Higher is better (e.g., Consistency)  
P3 (-) - Lower is better (e.g., Risk)
P4 (+) - Higher is better, DOUBLE weight (e.g., Performance)
P5 (+) - Higher is better (e.g., Growth)
```

---

## ✅ Verification Checklist

### Part I ✅
- [ ] CLI runs without errors
- [ ] Output file created with 2 new columns
- [ ] Error messages work for all test cases
- [ ] Top 3 alternatives displayed

### Part II ✅
- [ ] Package structure correct
- [ ] Runs as module locally
- [ ] Builds without errors
- [ ] Uploaded to PyPI (optional for testing)
- [ ] Installs via pip (if uploaded)

### Part III ✅
- [ ] Web server starts on port 5000
- [ ] Web page loads in browser
- [ ] File upload works
- [ ] Validation messages appear
- [ ] Email receives results (if configured)
- [ ] Download button works

---

## 🐛 Common Issues & Fixes

### "ModuleNotFoundError: No module named 'openpyxl'"
```bash
pip install openpyxl
```

### "No module named 'flask'"
```bash
pip install flask
```

### Email Not Sending
- Check App Password (not regular Gmail password)
- Ensure 2FA is enabled
- Check internet connection
- Results still saved to `WebApp/results/` folder

### "UnicodeEncodeError" in Windows
```bash
# Run this first
chcp 65001

# Then run your command
python topsis.py data.xlsx "1,1,1,2,1" "+,+,-,+,+" output.xlsx
```

### Web Page Doesn't Load
- Check if port 5000 is already in use
- Try: `http://localhost:5000` instead of `http://127.0.0.1:5000`

---

## 📁 Files Created During Testing

After running all tests, you'll have:

```
Topsis/
├── data.xlsx (input)
├── output.xlsx (from CLI test)
├── test_output.xlsx (from package test)
├── result.xlsx (from pip installed package)
│
├── Topsis-YourName-RollNumber/
│   └── dist/
│       ├── *.tar.gz (source distribution)
│       └── *.whl (wheel distribution)
│
└── WebApp/
    ├── uploads/
    │   └── input_*.xlsx (uploaded files)
    └── results/
        └── result_*.xlsx (generated results)
```

---

## 🎓 Ready for Submission!

All three parts are now complete and tested. You have:

1. ✅ Working CLI program with full validation
2. ✅ Python package ready for PyPI
3. ✅ Web service with email functionality
4. ✅ Comprehensive documentation
5. ✅ Sample data and test cases

**Next Steps:**
1. Customize with your name and roll number
2. Test all error cases
3. Take screenshots for report
4. Upload package to PyPI
5. Submit!

---

## 📸 Screenshots to Take

1. CLI program successful execution
2. CLI program error handling (2-3 cases)
3. Package build output
4. PyPI package page (after upload)
5. pip install output
6. Web interface home page
7. Web form filled with data
8. Results displayed on web page
9. Email received with attachment
10. Downloaded Excel file open in Excel

---

Good luck with your submission! 🎉
