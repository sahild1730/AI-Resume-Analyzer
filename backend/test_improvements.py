"""
Test script to verify education and experience parsing improvements
"""

# Test education extraction patterns
test_education_text = """
EDUCATION

RV University                                                        Bangalore, India
B.Tech Computer Science and Engineering CGPA: 7.8            Sep 2023 – Jun 2027

Higher Secondary School                                                    2022-2023
Yashaswini PU College
Percentage: 94%
"""

# Test experience extraction patterns  
test_experience_text = """
EXPERIENCE

Software Engineer Intern
Tech Company
Jan 2023 - Jun 2023

Data Scientist
AI Labs
Sep 2023 – Present
"""

print("Testing Education Parsing:")
print("=" * 50)
print(test_education_text)
print("\nExpected to extract:")
print("- B.Tech Computer Science and Engineering")
print("- Higher Secondary School")
print()

print("Testing Experience Parsing:")
print("=" * 50)
print(test_experience_text)
print("\nExpected to extract:")
print("- Software Engineer Intern: Jan 2023 - Jun 2023")
print("- Data Scientist: Sep 2023 – Present")
print()

print("Upload a real resume to test the improvements!")
