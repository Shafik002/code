import webbrowser
import os

html_content = """
<!DOCTYPE html>
<html>
<head>
<style>
    body { font-family: 'Segoe UI', sans-serif; margin: 40px; background-color: #fdfdfd; color: #333; }
    h1 { text-align: center; color: #4a148c; border-bottom: 3px solid #4a148c; padding-bottom: 10px; }
    h2 { background-color: #f3e5f5; padding: 10px; border-left: 5px solid #4a148c; margin-top: 35px; color: #4a148c; }
    
    table { width: 100%; border-collapse: collapse; margin-top: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); background: white; }
    th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
    th { background-color: #6a1b9a; color: white; }
    tr:nth-child(even) { background-color: #f9f9f9; }
    
    .pass { color: green; font-weight: bold; }
    .pending { color: #f57c00; font-weight: bold; }
    .box { background: #f3e5f5; padding: 20px; border-radius: 8px; border: 1px solid #e1bee7; margin-bottom: 20px; }
    .badge { padding: 5px 10px; border-radius: 15px; color: white; font-weight: bold; font-size: 0.85em; background-color: #7b1fa2;}
</style>
</head>
<body>

    <h1>📄 Release Readiness Report (Alpha & Beta)</h1>
    
    <div class="box">
        <p><strong>Project:</strong> BMI Calculator</p>
        <p><strong>Stage:</strong> Pre-Release (Alpha Phase Completed)</p>
        <p><strong>Tested By:</strong> QA Team</p>
    </div>

    <h2>1. Executive Summary</h2>
    <p>The application has passed all internal technical tests (Alpha Testing). 
    We are now ready to distribute the application to a small group of users for <strong>Beta Testing</strong>.</p>

    <h2>2. Alpha Testing Report (Internal QA)</h2>
    <p><em>Final check performed by the development team before release.</em></p>
    <table>
        <tr>
            <th>Checklist Item</th>
            <th>Description</th>
            <th>Status</th>
        </tr>
        <tr>
            <td>Functional Check</td>
            <td>Does the calculator give correct results?</td>
            <td class="pass">PASS ✅</td>
        </tr>
        <tr>
            <td>UI/UX Check</td>
            <td>Is the design broken on any screen?</td>
            <td class="pass">PASS ✅</td>
        </tr>
        <tr>
            <td>Negative Testing</td>
            <td>Does it handle invalid inputs (0, -10)?</td>
            <td class="pass">PASS ✅</td>
        </tr>
        <tr>
            <td>Performance</td>
            <td>Lighthouse Score 100/100?</td>
            <td class="pass">PASS ✅</td>
        </tr>
    </table>

    <h2>3. Beta Testing Plan (User Feedback)</h2>
    <p><em>This section logs feedback from real users (Friends/Colleagues).</em></p>
    <table>
        <tr>
            <th>Tester Name</th>
            <th>Device Used</th>
            <th>Feedback / Comment</th>
            <th>Action Taken</th>
        </tr>
        <tr>
            <td>User 1 (Friend)</td>
            <td>Windows Laptop</td>
            <td>"Working fine. Design looks simple."</td>
            <td class="pass">No Change Needed</td>
        </tr>
        <tr>
            <td>User 2 (Mobile)</td>
            <td>Android Phone</td>
            <td>"Buttons are a bit small on mobile."</td>
            <td class="pending">To be fixed in v2.0</td>
        </tr>
        <tr>
            <td>User 3 (Colleague)</td>
            <td>MacBook Air</td>
            <td>"Tried entering 'abc', it showed error correctly."</td>
            <td class="pass">Verified</td>
        </tr>
    </table>

    <h2>4. Final Verdict</h2>
    <p>The application is stable in Alpha. Minor UI improvements suggested in Beta will be addressed in the next update.</p>
    
    <div style="text-align: center; margin-top: 40px; padding: 20px; border: 2px solid #4a148c;">
        <h2 style="margin:0; border:none; background:none; color: #4a148c;">🚀 READY FOR PUBLIC LAUNCH</h2>
    </div>

</body>
</html>
"""

# ফাইল তৈরি
file_name = "BMI_Alpha_Beta_Report.html"
with open(file_name, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"✅ Alpha/Beta Report Generated: {file_name}")
webbrowser.open("file://" + os.path.abspath(file_name))