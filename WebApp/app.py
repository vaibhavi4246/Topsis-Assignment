"""
TOPSIS Web Service - Flask Application
Provides web interface for TOPSIS analysis with email functionality
"""

from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import numpy as np
import os
from datetime import datetime
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import re

app = Flask(__name__)

# Use /tmp for Vercel serverless deployment
import tempfile
app.config['UPLOAD_FOLDER'] = os.path.join(tempfile.gettempdir(), 'uploads')
app.config['RESULTS_FOLDER'] = os.path.join(tempfile.gettempdir(), 'results')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['RESULTS_FOLDER'], exist_ok=True)


def validate_email(email):
    """
    Validate email address format
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_weights_impacts(weights_str, impacts_str, num_criteria):
    """
    Validate weights and impacts
    Returns: (weights_list, impacts_list, error_message)
    """
    # Parse weights
    try:
        weights = [float(w.strip()) for w in weights_str.split(',')]
    except ValueError:
        return None, None, "Weights must be numeric values separated by commas!"
    
    # Parse impacts
    impacts = [i.strip() for i in impacts_str.split(',')]
    
    # Validate impacts are + or -
    for impact in impacts:
        if impact not in ['+', '-']:
            return None, None, f"Invalid impact '{impact}'! Impacts must be '+' or '-' only."
    
    # Check counts
    if len(weights) != num_criteria:
        return None, None, f"Number of weights ({len(weights)}) must equal number of criteria ({num_criteria})!"
    
    if len(impacts) != num_criteria:
        return None, None, f"Number of impacts ({len(impacts)}) must equal number of criteria ({num_criteria})!"
    
    if len(weights) != len(impacts):
        return None, None, "Number of weights must equal number of impacts!"
    
    return weights, impacts, None


def normalize_matrix(df):
    """Normalize the decision matrix"""
    criteria_data = df.iloc[:, 1:].values
    norms = np.sqrt(np.sum(criteria_data**2, axis=0))
    normalized = criteria_data / norms
    return normalized


def apply_weights(normalized_matrix, weights):
    """Apply weights to normalized matrix"""
    return normalized_matrix * weights


def calculate_ideal_solutions(weighted_matrix, impacts):
    """Calculate ideal best and worst solutions"""
    ideal_best = []
    ideal_worst = []
    
    for i, impact in enumerate(impacts):
        if impact == '+':
            ideal_best.append(np.max(weighted_matrix[:, i]))
            ideal_worst.append(np.min(weighted_matrix[:, i]))
        else:
            ideal_best.append(np.min(weighted_matrix[:, i]))
            ideal_worst.append(np.max(weighted_matrix[:, i]))
    
    return np.array(ideal_best), np.array(ideal_worst)


def calculate_distances(weighted_matrix, ideal_best, ideal_worst):
    """Calculate Euclidean distances"""
    distance_to_best = np.sqrt(np.sum((weighted_matrix - ideal_best)**2, axis=1))
    distance_to_worst = np.sqrt(np.sum((weighted_matrix - ideal_worst)**2, axis=1))
    return distance_to_best, distance_to_worst


def calculate_topsis_score(distance_to_best, distance_to_worst):
    """Calculate TOPSIS scores"""
    scores = distance_to_worst / (distance_to_best + distance_to_worst)
    return scores


def calculate_rank(scores):
    """Calculate ranks"""
    temp = scores.argsort()
    ranks = np.empty_like(temp)
    ranks[temp] = np.arange(len(scores), 0, -1)
    return ranks


def perform_topsis(df, weights, impacts):
    """
    Perform TOPSIS analysis
    Returns: DataFrame with results
    """
    normalized = normalize_matrix(df)
    weighted = apply_weights(normalized, weights)
    ideal_best, ideal_worst = calculate_ideal_solutions(weighted, impacts)
    dist_to_best, dist_to_worst = calculate_distances(weighted, ideal_best, ideal_worst)
    scores = calculate_topsis_score(dist_to_best, dist_to_worst)
    ranks = calculate_rank(scores)
    
    df['Topsis Score'] = scores
    df['Rank'] = ranks.astype(int)
    
    return df


def send_email_with_attachment(to_email, attachment_path):
    """
    Send email with TOPSIS results as attachment
    
    IMPORTANT: Configure these settings with your email credentials
    For Gmail, you need to:
    1. Enable 2-Factor Authentication
    2. Generate an "App Password" from Google Account settings
    3. Use that app password here (not your regular Gmail password)
    """
    # ⚠️ CONFIGURE THESE SETTINGS ⚠️
    from_email = "vaibhavijain1234@gmail.com"
    password = "njbp euli krth narw"  # Get from: https://myaccount.google.com/apppasswords
    
    # Create message
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = 'TOPSIS Analysis Results'
    
    # Email body
    body = """
    Dear User,
    
    Please find attached the results of your TOPSIS analysis.
    
    The attachment contains:
    - Topsis Score: Performance score for each alternative (0-1, higher is better)
    - Rank: Ranking of alternatives (1 = best)
    
    Thank you for using TOPSIS Web Service!
    
    Best regards,
    TOPSIS Analysis Team
    """
    
    msg.attach(MIMEText(body, 'plain'))
    
    # Attach file
    try:
        with open(attachment_path, 'rb') as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            part.add_header('Content-Disposition', f'attachment; filename= {os.path.basename(attachment_path)}')
            msg.attach(part)
    except Exception as e:
        raise Exception(f"Error attaching file: {e}")
    
    # Send email
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(from_email, password)
        text = msg.as_string()
        server.sendmail(from_email, to_email, text)
        server.quit()
        return True
    except Exception as e:
        raise Exception(f"Error sending email: {e}")


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Handle TOPSIS analysis request
    """
    try:
        # Check if file is uploaded
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded!'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected!'}), 400
        
        if not file.filename.endswith('.xlsx'):
            return jsonify({'error': 'File must be an Excel file (.xlsx)!'}), 400
        
        # Get form data
        weights_str = request.form.get('weights', '').strip()
        impacts_str = request.form.get('impacts', '').strip()
        email = request.form.get('email', '').strip()
        
        # Validate email
        if not email:
            return jsonify({'error': 'Email address is required!'}), 400
        
        if not validate_email(email):
            return jsonify({'error': 'Invalid email address format!'}), 400
        
        # Save uploaded file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        input_filename = f"input_{timestamp}.xlsx"
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], input_filename)
        file.save(input_path)
        
        # Read Excel file
        try:
            df = pd.read_excel(input_path, engine='openpyxl')
        except Exception as e:
            return jsonify({'error': f'Error reading Excel file: {e}'}), 400
        
        # Validate Excel structure
        if df.shape[1] < 3:
            return jsonify({'error': f'Excel file must have at least 3 columns! Found: {df.shape[1]}'}), 400
        
        # Check numeric columns
        criteria_columns = df.columns[1:]
        for col in criteria_columns:
            if not pd.api.types.is_numeric_dtype(df[col]):
                return jsonify({'error': f'Column "{col}" contains non-numeric values!'}), 400
        
        num_criteria = len(criteria_columns)
        
        # Validate weights and impacts
        weights, impacts, error = validate_weights_impacts(weights_str, impacts_str, num_criteria)
        if error:
            return jsonify({'error': error}), 400
        
        # Perform TOPSIS
        result_df = perform_topsis(df, weights, impacts)
        
        # Save result
        output_filename = f"result_{timestamp}.xlsx"
        output_path = os.path.join(app.config['RESULTS_FOLDER'], output_filename)
        result_df.to_excel(output_path, index=False, engine='openpyxl')
        
        # Send email
        try:
            send_email_with_attachment(email, output_path)
            email_sent = True
            email_message = f'Results sent to {email}'
        except Exception as e:
            email_sent = False
            email_message = f'Warning: Could not send email. Error: {str(e)}'
        
        # Prepare response with top results
        top_3 = result_df.nsmallest(3, 'Rank')
        results = []
        for idx, row in top_3.iterrows():
            results.append({
                'rank': int(row['Rank']),
                'alternative': str(row.iloc[0]),
                'score': float(row['Topsis Score'])
            })
        
        return jsonify({
            'success': True,
            'message': 'TOPSIS analysis completed successfully!',
            'email_sent': email_sent,
            'email_message': email_message,
            'results': results,
            'total_alternatives': len(result_df),
            'download_url': f'/download/{output_filename}'
        })
    
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500


@app.route('/download/<filename>')
def download(filename):
    """
    Download result file
    """
    try:
        file_path = os.path.join(app.config['RESULTS_FOLDER'], filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("=" * 60)
    print("TOPSIS Web Service")
    print("=" * 60)
    print("Server starting...")
    print("Access the application at: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)

# For Vercel serverless deployment
app = app
