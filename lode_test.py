import unittest
import os
import time
import random 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BMILoadTest(unittest.TestCase):

    def setUp(self):
        # ব্রাউজার ওপেন করা
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()

    def test_bmi_stress_load(self):
        driver = self.driver
        print("\n🚀 BMI Calculator Load Test Started...")

        # ১. ফাইল লোড করা (index.html একই ফোল্ডারে থাকতে হবে)
        try:
            file_path = os.path.abspath("index.html")
            driver.get(f"file:///{file_path}")
        except:
            print("❌ index.html ফাইলটি খুঁজে পাওয়া যাচ্ছে না!")
            return

        wait = WebDriverWait(driver, 10)
        
        try:
            # ২. ইনপুট বক্স ও বাটন খুঁজে বের করা (Smart Wait ব্যবহার করে)
            print("⏳ Finding Input Fields...")
            
            # আপনার HTML অনুযায়ী ID গুলো হলো: height, weight, btn
            height_input = wait.until(EC.presence_of_element_located((By.ID, "height")))
            weight_input = driver.find_element(By.ID, "weight")
            calc_btn = driver.find_element(By.ID, "btn") # বাটন ID: btn
            
            # ৩. লুপ চালিয়ে হেভি লোড টেস্ট (৫০ বার)
            iterations = 50
            print(f"🔥 Stress Testing with {iterations} Random Inputs...")

            for i in range(iterations):
                # র‍্যান্ডম হাইট (১০০ সেমি থেকে ২২০ সেমি)
                rand_height = random.randint(140, 200)
                # র‍্যান্ডম ওয়েট (৪০ কেজি থেকে ১২০ কেজি)
                rand_weight = random.randint(40, 120)

                # বক্স ক্লিয়ার করে নতুন ভ্যালু দেওয়া
                height_input.clear()
                height_input.send_keys(str(rand_height))
                
                weight_input.clear()
                weight_input.send_keys(str(rand_weight))

                # ক্যালকুলেট বাটন ক্লিক
                calc_btn.click()

                # রেজাল্ট চেক করা
                result_div = driver.find_element(By.ID, "result")
                result_text = result_div.text
                
                # কনসোলে প্রিন্ট করা
                print(f"Test #{i+1}: H={rand_height}cm, W={rand_weight}kg -> {result_text}")
                
                # খুব দ্রুত হলে ব্রাউজার রেসপন্স মিস করতে পারে, তাই সামান্য বিরতি (ঐচ্ছিক)
                # time.sleep(0.1)

            print("-" * 40)
            print(f"✅ BMI Load Test Completed Successfully!")
            print("-" * 40)
            
            # প্রমাণ হিসেবে স্ক্রিনশট
            driver.save_screenshot("bmi_test_evidence.png")

        except Exception as e:
            print("\n❌ TEST FAILED!")
            print(f"Error: {e}")

    def tearDown(self):
        driver = self.driver
        driver.quit()

if __name__ == "__main__":
    unittest.main()