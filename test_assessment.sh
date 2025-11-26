#!/bin/bash
# Test script for Cybersecurity Assessment Tool

echo "==============================================="
echo "Cybersecurity Assessment Tool - Test Suite"
echo "==============================================="
echo ""

# Test 1: Generate sample report from pre-loaded data
echo "Test 1: Generating sample assessment report..."
python3 cyber_assessment_tool.py \
  --name "TechStart Industries" \
  --assessor "Security Consultant" \
  --output sample_report.txt \
  --format text \
  --load sample_assessment_data.json

if [ $? -eq 0 ]; then
  echo "✓ Sample report generated successfully"
  echo ""
else
  echo "✗ Failed to generate sample report"
  exit 1
fi

# Test 2: Check if output files were created
echo "Test 2: Verifying output files..."
if [ -f "sample_report.txt" ] && [ -f "sample_report.json" ]; then
  echo "✓ Output files created successfully"
  echo "  - sample_report.txt ($(wc -l < sample_report.txt) lines)"
  echo "  - sample_report.json ($(wc -l < sample_report.json) lines)"
  echo ""
else
  echo "✗ Output files not created"
  exit 1
fi

# Test 3: Validate JSON structure
echo "Test 3: Validating JSON output..."
python3 -c "import json; json.load(open('sample_report.json'))" 2>/dev/null
if [ $? -eq 0 ]; then
  echo "✓ JSON output is valid"
  echo ""
else
  echo "✗ JSON output is invalid"
  exit 1
fi

# Test 4: Check report content
echo "Test 4: Checking report content..."
if grep -q "CYBERSECURITY ASSESSMENT REPORT" sample_report.txt && \
   grep -q "TechStart Industries" sample_report.txt && \
   grep -q "Overall Security Score" sample_report.txt; then
  echo "✓ Report contains expected content"
  echo ""
else
  echo "✗ Report missing expected content"
  exit 1
fi

# Test 5: Display sample results
echo "Test 5: Sample assessment results:"
echo "────────────────────────────────────────────────"
grep -A 5 "Overall Security Score" sample_report.txt | head -6
echo ""

# Test 6: Show category scores
echo "Test 6: Category scores summary:"
echo "────────────────────────────────────────────────"
sed -n '/CATEGORY SCORES/,/CRITICAL FINDINGS/p' sample_report.txt | grep -v "^─" | grep -v "CATEGORY SCORES" | grep -v "CRITICAL FINDINGS" | head -10
echo ""

# Test 7: Verify script permissions
echo "Test 7: Checking script permissions..."
if [ -x "cyber_assessment_tool.py" ] || python3 cyber_assessment_tool.py --help &>/dev/null; then
  echo "✓ Main script is executable"
else
  echo "✗ Main script is not executable"
  echo "  Run: chmod +x cyber_assessment_tool.py"
fi

if [ -x "quick_assessment.py" ] || python3 quick_assessment.py --help &>/dev/null; then
  echo "✓ Quick assessment script is executable"
else
  echo "✗ Quick assessment script is not executable"
  echo "  Run: chmod +x quick_assessment.py"
fi
echo ""

echo "==============================================="
echo "Test Summary"
echo "==============================================="
echo "All tests completed successfully!"
echo ""
echo "Generated files:"
echo "  - sample_report.txt    (Text format report)"
echo "  - sample_report.json   (JSON format report)"
echo ""
echo "You can view the sample report with:"
echo "  cat sample_report.txt"
echo "  or"
echo "  less sample_report.txt"
echo ""
echo "==============================================="
