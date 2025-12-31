import unittest
from selenium import webdriver
import time
import os

class MobileViewTest(unittest.TestCase):
    def test_mobile_layout(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        driver = webdriver.Chrome(options=options)
        
        file_path = os.path.abspath("index.html")
        driver.get(f"file:///{file_path}")
        
        # ১. মোবাইলের মতো উইন্ডো ছোট করা (iPhone SE সাইজ)
        print("Resizing window to Mobile View (375x667)...")
        driver.set_window_size(375, 667)
        time.sleep(2)
        
        # ২. ল্যাপটপ সাইজ
        print("Resizing to Laptop View (1366x768)...")
        driver.set_window_size(1366, 768)
        time.sleep(2)
        
        driver.quit()

if __name__ == "__main__":
    unittest.main()