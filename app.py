import os
import sys
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for

# Add the dataset_analyzer folder to the Python path
analyzer_path = os.path.join(os.path.dirname(__file__), 'dataset_analyzer')
sys.path.append(analyzer_path)

# Add the dataset_cleaner folder to the Python path
cleaner_path = os.path.join(os.path.dirname(__file__), 'dataset_cleaner')
sys.path.append(cleaner_path)

from dataset_module import run_dataset_analysis
from cleaner import run_cleaning_pipeline

app = Flask(__name__, template_folder='.')

# Set upload folder for temporary files
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'dataset' not in request.files:
        return "No file part", 400
    
    file = request.files['dataset']
    
    if file.filename == '':
        return "No selected file", 400
    
    if file and file.filename.endswith('.csv'):
        # Save original file safely for cleaning pipeline
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        # Read the uploaded CSV directly into pandas dataframe
        df = pd.read_csv(filepath)
        
        # Run the analysis
        analysis_result = run_dataset_analysis(df)
        report = analysis_result["report"]
        score = analysis_result["score"]
        
        # Calculate frontend-specific metrics
        total_rows = report["num_rows"]
        total_columns = report["num_columns"]
        
        duplicate_count = report["duplicate_rows"]
        
        # Determine column health objects
        column_health = {}
        columns_with_nulls = []
        
        overall_null_cells = 0
        total_cells = total_rows * total_columns
        
        for col_name, missing_count in report["missing_values"].items():
            overall_null_cells += missing_count
            if missing_count > 0:
                columns_with_nulls.append(col_name)
            
            # Frontend uses null percentage per column
            col_null_pct = 0
            if total_rows > 0:
                col_null_pct = (missing_count / total_rows) * 100
                
            column_health[col_name] = {
                "null_count": missing_count,
                "null_percentage": col_null_pct
            }
            
        overall_null_percentage = 0
        if total_cells > 0:
            overall_null_percentage = round((overall_null_cells / total_cells) * 100, 1)
            
        # Format metrics to be passed to Jinja
        return render_template(
            'results.html',
            file_name=file.filename,
            health_score=score,
            total_rows=f"{total_rows:,}",
            duplicate_count=duplicate_count,
            overall_null_percentage=overall_null_percentage,
            columns_with_nulls=columns_with_nulls,
            total_columns=total_columns,
            column_health=column_health
        )
        
    return "Invalid file type. Please upload a CSV.", 400

from flask import send_file

@app.route('/clean/<filename>', methods=['POST'])
def clean(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    if not os.path.exists(filepath):
        return "Source file not found. Please upload again.", 404
        
    try:
        df = pd.read_csv(filepath)
        cleaned_df = run_cleaning_pipeline(df)
        
        # Save cleaned file to a new path
        cleaned_filename = f"cleaned_{filename}"
        cleaned_filepath = os.path.join(app.config['UPLOAD_FOLDER'], cleaned_filename)
        
        cleaned_df.to_csv(cleaned_filepath, index=False)
        
        # Send file back to user
        return send_file(
            cleaned_filepath,
            as_attachment=True,
            download_name=cleaned_filename,
            mimetype='text/csv'
        )
    except Exception as e:
         return f"An error occurred during cleaning: {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
