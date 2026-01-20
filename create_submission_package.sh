#!/bin/bash
# Script to create submission package

echo "Creating CS688 Project Submission Package..."
echo ""

# Create submission directory
mkdir -p submission
cd submission

# Copy required files
echo "Copying required files..."
cp ../CS688_Privacy_Vagueness_Index_Project.docx .
cp ../scraper.py .
cp ../analysis.py .
cp ../run_all.py .
cp ../requirements.txt .
cp ../README.md .
cp ../verify_setup.py .

# Copy results
mkdir -p results
cp ../results/vagueness_ranking.csv results/
cp ../results/cluster_plot.png results/

# Create a simple file list
echo "Files included in submission:" > FILES_INCLUDED.txt
echo "" >> FILES_INCLUDED.txt
ls -lh *.py *.txt *.md *.docx 2>/dev/null >> FILES_INCLUDED.txt
echo "" >> FILES_INCLUDED.txt
echo "Results:" >> FILES_INCLUDED.txt
ls -lh results/ >> FILES_INCLUDED.txt

cd ..

# Create zip file
echo "Creating zip file..."
zip -r CS688_Project_Submission.zip submission/ -x "*.DS_Store" "*/__pycache__/*" "*.pyc"

echo ""
echo "=========================================="
echo "Submission package created!"
echo "=========================================="
echo ""
echo "Files included:"
ls -lh submission/
echo ""
echo "Zip file: CS688_Project_Submission.zip"
echo ""
echo "You can now upload CS688_Project_Submission.zip"
