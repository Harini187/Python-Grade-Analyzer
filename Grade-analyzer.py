# Task 1 :Process the Scores
def process_scores(students):
    averages = {}
    for name, scores in students.items():
        avg = sum(scores) / len(scores)
        averages[name] = round(avg, 2)
    return averages

# Task 2: CLassify the Grades
def classify_grades(averages):
   
    A, B, C = 90, 75, 60
    classified = {}
    for name, avg in averages.items():
        if avg >= A: grade = "A"
        elif avg >= B: grade = "B"
        elif avg >= C: grade = "C"
        else: grade = "F"
        classified[name] = (avg, grade)
    return classified

# Task 3: Generate the Report
def generate_report(classified, passing_avg=60):
    print("===== Student Grade Report =====")
    passed = 0
    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS": passed += 1
        print(f"{name:<10} | Avg: {avg:>6.2f} | Grade: {grade} | Status: {status}")
    
    print("================================")
    print(f"Total Students : {len(classified)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {len(classified) - passed}")
    return passed


data = {
    "Alice": [85, 90, 83.75],
    "Bob": [60, 65, 62.5],     
    "Clara": [95, 98, 95.75]
}

avgs = process_scores(data)
classed = classify_grades(avgs)

generate_report(classed, passing_avg=60)
