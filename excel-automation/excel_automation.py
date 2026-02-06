"""
Excel Data Automation - Teng Studio
Process data, generate reports, send emails
"""
import pandas as pd
import os
from datetime import datetime
from pathlib import Path

class ExcelAutomation:
    """Automate Excel data processing workflows"""
    
    def __init__(self, input_dir="./data", output_dir="./output"):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def read_data(self, filename):
        """Read Excel or CSV file"""
        filepath = self.input_dir / filename
        
        if filename.endswith('.csv'):
            return pd.read_csv(filepath)
        elif filename.endswith(('.xlsx', '.xls')):
            return pd.read_excel(filepath)
        else:
            raise ValueError("Unsupported file format")
    
    def clean_data(self, df):
        """Clean and standardize data"""
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Remove rows with all NaN
        df = df.dropna(how='all')
        
        # Strip whitespace from strings
        df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
        
        return df
    
    def generate_report(self, df, report_type="summary"):
        """Generate automated report"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"report_{report_type}_{timestamp}.xlsx"
        
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            # Summary sheet
            summary = pd.DataFrame({
                'Metric': ['Total Rows', 'Total Columns', 'Date Generated'],
                'Value': [len(df), len(df.columns), datetime.now()]
            })
            summary.to_excel(writer, sheet_name='Summary', index=False)
            
            # Data sheet
            df.to_excel(writer, sheet_name='Data', index=False)
            
            # Statistics sheet (for numeric columns)
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                stats = df[numeric_cols].describe()
                stats.to_excel(writer, sheet_name='Statistics')
        
        return output_file
    
    def merge_files(self, file_list, merge_key=None):
        """Merge multiple Excel/CSV files"""
        dfs = []
        for filename in file_list:
            df = self.read_data(filename)
            df['source_file'] = filename
            dfs.append(df)
        
        if merge_key:
            result = dfs[0]
            for df in dfs[1:]:
                result = result.merge(df, on=merge_key, how='outer')
        else:
            result = pd.concat(dfs, ignore_index=True)
        
        return result
    
    def export(self, df, filename, format='xlsx'):
        """Export to various formats"""
        output_path = self.output_dir / filename
        
        if format == 'xlsx':
            df.to_excel(output_path, index=False, engine='openpyxl')
        elif format == 'csv':
            df.to_csv(output_path, index=False)
        elif format == 'json':
            df.to_json(output_path, orient='records', indent=2)
        
        return output_path

# Example usage
if __name__ == "__main__":
    # Initialize
    auto = ExcelAutomation()
    
    # Example workflow
    print("Excel Automation Tool - Teng Studio")
    print("1. Place your data files in ./data/")
    print("2. Run custom processing")
    print("3. Get reports in ./output/")
