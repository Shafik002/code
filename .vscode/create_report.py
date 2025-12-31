import webbrowser
import os

# রিপোর্টের কন্টেন্ট (HTML ফরম্যাটে)
html_content = """
<!DOCTYPE html>
<html>
<head>
<style>
    body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 40px; line-height: 1.6; color: #333; background-color: #fdfdfd; }
    h1 { text-align: center; color: #2E7D32; border-bottom: 3px solid #2E7D32; padding-bottom: 10px; }
    h2 { background-color: #e8f5e9; padding: 10px; border-left: 5px solid #2E7D32; margin-top: 30px; color: #1b5e20; }
    h3 { color: #444; margin-top: 25px; border-bottom: 1px solid #ccc; display: inline-block; }
    
    /* টেবিল ডিজাইন */
    table { width: 100%; border-collapse: collapse; margin-top: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); background: white; }
    th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
    th { background-color: #2E7D32; color: white; font-weight: bold; }
    tr:nth-child(even) { background-color: #f9f9f9; }
    tr:hover { background-color: #f1f1f1; }

    /* স্ট্যাটাস কালার */
    .pass { color: green; font-weight: bold; }
    .fail { color: red; font-weight: bold; }
    .average { color: #e67e22; font-weight: bold; }
    .fixed { color: blue; font-weight: bold; }
    
    /* ইনফো বক্স */
    .box { background: #e8f5e9; padding: 20px; border-radius: 8px; border: 1px solid #c8e6c9; margin-bottom: 20px; }
    
    /* স্কোর ব্যাজ */
    .score-badge { display: inline-block; padding: 6px 12px; border-radius: 20px; color: white; font-weight: bold; font-size: 0.9em;}
    .bg-green { background-color: #00c853; }
    .bg-orange { background-color: #ff9800; }
</style>
</head>
<body>

    <h1>📄 Software Test Report (Final Release)</h1>
    
    <div class="box">
        <p><strong>Project Name:</strong> BMI Calculator Web Application</p>
        <p><strong>Date:</strong> December 19, 2025</p>
        <p><strong>Tested By:</strong> QA Engineer</p>
        <p><strong>Testing Types:</strong> 1. UI Automation, 2. Unit Testing, 3. Performance (Lighthouse)</p>
    </div>

    <h2>1. Executive Summary</h2>
    <p>The purpose of this report is to document the complete testing phase for the BMI Calculator project. The testing included:</p>
    <ul>
        <li><strong>UI Automation:</strong> Validating user interactions using Selenium.</li>
        <li><strong>Unit Testing:</strong> Verifying internal logic (Math calculations) in Console.</li>
        <li><strong>Non-Functional Testing:</strong> Analyzing Performance, SEO, and Accessibility using Google Lighthouse.</li>
    </ul>
    <p>All critical bugs have been resolved, and the application achieved a <strong>100/100 Performance Score</strong>.</p>

    <h2>2. Test Execution Summary</h2>
    <table>
        <tr>
            <th>Test Type</th>
            <th>Total Cases/Checks</th>
            <th>Passed</th>
            <th>Pass Rate</th>
        </tr>
        <tr>
            <td>UI Automation (Selenium)</td>
            <td>3</td>
            <td>3</td>
            <td class="pass">100%</td>
        </tr>
        <tr>
            <td>Unit Testing (Logic)</td>
            <td>2</td>
            <td>2</td>
            <td class="pass">100%</td>
        </tr>
        <tr>
            <td>Performance (Lighthouse)</td>
            <td>4 Categories</td>
            <td>4</td>
            <td class="pass">100%</td>
        </tr>
        <tr style="background-color: #e0f2f1; font-weight: bold;">
            <td><strong>TOTAL OVERALL</strong></td>
            <td><strong>9</strong></td>
            <td><strong>9</strong></td>
            <td class="pass">100%</td>
        </tr>
    </table>

    <h2>3. Defect Report (Bugs Found & Fixed)</h2>
    <p><em>These bugs were identified during the initial phase and are now FIXED.</em></p>
    <table>
        <tr>
            <th>Bug ID</th>
            <th>Description</th>
            <th>Severity</th>
            <th>Status</th>
        </tr>
        <tr>
            <td>BUG_001</td>
            <td>Incorrect Logic: Input (160cm, 90kg) showed "Over Weight" instead of "Obese".</td>
            <td>High</td>
            <td class="fixed">✅ Fixed</td>
        </tr>
        <tr>
            <td>BUG_002</td>
            <td>Zero Validation: Input (0cm, 50kg) caused "Infinity" error.</td>
            <td>Medium</td>
            <td class="fixed">✅ Fixed</td>
        </tr>
    </table>

    <h2>4. Detailed Test Results</h2>
    
    <h3>4.1 UI Automation (Selenium)</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
            <th>Input (H/W)</th>
            <th>Expected Result</th>
            <th>Actual Result</th>
            <th>Status</th>
        </tr>
        <tr>
            <td>UI_01</td>
            <td>Verify Normal Weight</td>
            <td>177 / 58</td>
            <td>Text: "Normal"</td>
            <td>"Normal : 18.51"</td>
            <td class="pass">PASS ✅</td>
        </tr>
        <tr>
            <td>UI_02</td>
            <td>Verify Obese Category</td>
            <td>160 / 90</td>
            <td>Text: "Obese"</td>
            <td>"Obese : 35.16"</td>
            <td class="pass">PASS ✅</td>
        </tr>
        <tr>
            <td>UI_03</td>
            <td>Verify Error Handling</td>
            <td>0 / 50</td>
            <td>Text: "Valid Height"</td>
            <td>"Provide valid Height!"</td>
            <td class="pass">PASS ✅</td>
        </tr>
    </table>

    <h3>4.2 Unit Testing (Logic Verification)</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Function</th>
            <th>Input Data</th>
            <th>Expected Output</th>
            <th>Actual Output</th>
            <th>Status</th>
        </tr>
        <tr>
            <td>UNIT_01</td>
            <td>calculateBMIValue()</td>
            <td>177, 58</td>
            <td>{ bmi: '18.51', status: 'Normal' }</td>
            <td>{ bmi: '18.51', status: 'Normal' }</td>
            <td class="pass">PASS ✅</td>
        </tr>
        <tr>
            <td>UNIT_02</td>
            <td>calculateBMIValue()</td>
            <td>160, 90</td>
            <td>{ bmi: '35.16', status: 'Obese' }</td>
            <td>{ bmi: '35.16', status: 'Obese' }</td>
            <td class="pass">PASS ✅</td>
        </tr>
    </table>

    <h3>4.3 Non-Functional Testing (Lighthouse Report)</h3>
    <table>
        <tr>
            <th>Category</th>
            <th>Score (Out of 100)</th>
            <th>Grade</th>
            <th>Verdict</th>
        </tr>
        <tr>
            <td><strong>Performance</strong> 🚀</td>
            <td><span class="score-badge bg-green">100</span></td>
            <td class="pass">Excellent</td>
            <td class="pass">PASS</td>
        </tr>
        <tr>
            <td><strong>Best Practices</strong> 🛡️</td>
            <td><span class="score-badge bg-green">96</span></td>
            <td class="pass">Excellent</td>
            <td class="pass">PASS</td>
        </tr>
        <tr>
            <td><strong>SEO</strong> 🔍</td>
            <td><span class="score-badge bg-green">90</span></td>
            <td class="pass">Good</td>
            <td class="pass">PASS</td>
        </tr>
        <tr>
            <td><strong>Accessibility</strong> ♿</td>
            <td><span class="score-badge bg-orange">84</span></td>
            <td class="average">Average</td>
            <td class="pass">Review Needed</td>
        </tr>
    </table>

    <h2>5. Conclusion</h2>
    <p>The BMI Calculator has successfully passed all three testing phases (UI, Unit, and Performance).</p>
    <ul>
        <li>The UI handles user inputs correctly.</li>
        <li>The internal math logic is accurate according to health standards.</li>
        <li>The application is highly optimized with a 100% performance score.</li>
    </ul>
    <p style="text-align: center; font-size: 22px; font-weight: bold; color: #2E7D32; margin-top: 40px; border: 2px dashed #2E7D32; padding: 10px;">
        🚀 FINAL VERDICT: READY FOR DEPLOYMENT
    </p>

</body>
</html>
"""

# ফাইলটি সেভ করা হচ্ছে
file_name = "BMI_Final_Project_Report.html"
with open(file_name, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"✅ Full Report Created Successfully: {file_name}")

# অটোমেটিক ওপেন হবে
full_path = "file://" + os.path.abspath(file_name)
webbrowser.open(full_path)