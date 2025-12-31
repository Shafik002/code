from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# ১. ব্রাউজার সেটআপ
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True) # ব্রাউজার যাতে কাজ শেষে বন্ধ না হয়
driver = webdriver.Chrome(options=options)

# আপনার ফাইলের পাথ বা লাইভ সার্ভার লিংক দিন
driver.get("http://127.0.0.1:5500/index.html") 
driver.maximize_window()

# টেস্ট ফাংশন
def run_test(test_name, height, weight):
    print(f"------------------------------------------------")
    print(f"🧪 Running: {test_name}")
    
    try:
        # আগের ভ্যালু ক্লিয়ার করা
        h_input = driver.find_element(By.ID, "height")
        h_input.clear()
        
        w_input = driver.find_element(By.ID, "weight")
        w_input.clear()
        
        # ইনপুট পাঠানো
        h_input.send_keys(height)
        w_input.send_keys(weight)
        
        # বাটন ক্লিক
        driver.find_element(By.ID, "btn").click()
        time.sleep(1) # রেজাল্ট আসার জন্য অপেক্ষা
        
        # রেজাল্ট চেক করা
        result = driver.find_element(By.ID, "result").text
        print(f"   Input:  Height = {height}, Weight = {weight}")
        print(f"   Output: {result}")
        
        # পাস/ফেইল লজিক (নেগেটিভ ভ্যালুর জন্য এরর মেসেজ আসা উচিত)
        if "valid" in result or "Invalid" in result or "error" in result.lower():
            print("   ✅ Status: PASS (Error handled correctly)")
        elif "NaN" in result:
             print("   ✅ Status: PASS (Handled as Not a Number)")
        else:
            # যদি এরর না দেখিয়ে ক্যালকুলেশন করে ফেলে, তবে ফেইল
            print("   ❌ Status: FAIL (System accepted negative value!)")
            
    except Exception as e:
        print(f"   ⚠️ Error: Element not found or crashed: {e}")

# --- 🔥 নেগেটিভ টেস্ট কেস শুরু ---

# ১. শুধু হাইট নেগেটিভ
run_test("Negative Height Check", "-170", "65")

# ২. শুধু ওয়েট নেগেটিভ
run_test("Negative Weight Check", "160", "-70")

# ৩. দুটোই নেগেটিভ
run_test("Double Negative Check", "-150", "-50")

# ৪. দশমিক নেগেটিভ (Decimal Negative)
run_test("Decimal Negative Check", "170", "-10.5")

# ৫. বিশাল নেগেটিভ সংখ্যা (Extreme Negative)
run_test("Extreme Negative Check", "-9999", "-9999")

print("\n------------------------------------------------")
print("🎉 All Negative Tests Completed!")

# কাজ শেষে ব্রাউজার ২ সেকেন্ড পর বন্ধ হবে
time.sleep(2)
driver.quit()