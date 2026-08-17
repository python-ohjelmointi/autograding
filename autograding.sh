#!/bin/bash

# find all unknwon files. stop if any are found
find students -type f ! -name '[a-z_]*.py' -exec echo "Unknown file found: {}" \; -exec false \;

# create the folder to save individual reports in
rm -rf reports
mkdir reports

# find all unique student directories and run tests
find students -type f -name '*.py' -exec dirname {} \; | sort | uniq | while read -r dir; do
    # student name should be found in the directory name
    student_name=$(echo "$dir" | cut -d'/' -f2 | cut -d'_' -f1)

    echo "Testing $dir for $student_name"
    PYTHONPATH="$dir" pytest -v  --continue-on-collection-errors --json-report --json-report-file=reports/"$student_name".json --timeout=5 tests/ > reports/"$student_name".txt
done

# Create a summary of the tests, save it, and print it out
python test_summary.py > summary.txt
cat summary.txt
