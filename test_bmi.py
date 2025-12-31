import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# ১. অটোমেটিক ফাইল পাথ খুঁজে বের করা (Smart Path Finding)
# এটি ধরে নিচ্ছে আপনার test_bmi.py এবং index.html একই ফোল্ডারে (E:\BMA) আছে
file_path = os.path.abspath("index.html") 
project_url = f"file:///{file_path}"

print("Opening URL:", project_url) # কনসোলে প্রিন্ট করে দেখাবে কোন ফাইল ওপেন হচ্ছে

# ২. ব্রাউজার সেটআপ
driver = webdriver.Chrome()
driver.get(project_url)

# পেজ লোড হওয়ার জন্য ২ সেকেন্ড অপেক্ষা (খুবই জরুরি)
time.sleep(2) 

def run_test(height_val, weight_val, expected_status):
    try:
        # ইনপুট ফিল্ড খুঁজে বের করা
        h_input = driver.find_element(By.ID, "height")
        w_input = driver.find_element(By.ID, "weight")
        btn = driver.find_element(By.ID, "btn")
        result_div = driver.find_element(By.ID, "result")

        # ডাটা ইনপুট দেওয়া
        h_input.clear()
        h_input.send_keys(height_val)
        w_input.clear()
        w_input.send_keys(weight_val)
        
        # বাটন ক্লিক
        btn.click()
        time.sleep(1) # রেজাল্ট আসার জন্য ১ সেকেন্ড অপেক্ষা
        
        # রেজাল্ট চেক করা
        actual_text = result_div.text
        if expected_status in actual_text:
            print(f"✅ PASS: Input({height_val}, {weight_val}) -> Output: {actual_text}")
        else:
            print(f"❌ FAIL: Input({height_val}, {weight_val}) -> Expected '{expected_status}', Got '{actual_text}'")
            
    except Exception as e:
        print(f"⚠️ Error in test case: {e}")

# ৩. টেস্ট চালানো
try:
    print("--- Testing Started ---")
    run_test("177", "58", "Normal")       # Test Case 1
    run_test("160", "90", "Obese")        # Test Case 2
    run_test("0", "50", "valid Height")   # Test Case 3
    print("--- Testing Finished ---")
finally:
    time.sleep(5)
    driver.quit()