window.onload = () => {
    let button = document.querySelector("#btn");
    
    // বাটনে ক্লিক করলে calculateBMI ফাংশন রান করবে
    button.addEventListener("click", calculateBMI);
    
    // (বোনাস) ইউজার যদি Enter বাটন চাপে, তাও কাজ করবে
    document.addEventListener("keypress", function(event) {
        if (event.key === "Enter") {
            calculateBMI();
        }
    });
};

/**
 * পার্ট ১: লজিক ফাংশন (Logic / Calculation)
 * এটি আপনি কনসোলে টেস্ট করেছেন।
 */
function calculateBMIValue(height, weight) {
    // ভ্যালিডেশন চেক
    if (!height || !weight || isNaN(height) || isNaN(weight) || height <= 0 || weight <= 0) {
        return "Invalid Input";
    }

    // BMI সূত্র: weight (kg) / [height (m)]^2
    let bmi = (weight / ((height * height) / 10000)).toFixed(2);
    let status = "";

    // লজিক কন্ডিশন
    if (bmi < 18.5) {
        status = "Under Weight";
    } else if (bmi >= 18.5 && bmi <= 24.9) {
        status = "Normal";
    } else if (bmi >= 25 && bmi <= 29.9) {
        status = "Over Weight";
    } else {
        status = "Obese";
    }

    // রেজাল্ট রিটার্ন করা
    return { bmi: bmi, status: status };
}

/**
 * পার্ট ২: UI ফাংশন (User Interface)
 * এটি ওয়েবসাইট থেকে ইনপুট নিয়ে স্ক্রিনে দেখায়।
 */
function calculateBMI() {
    // HTML থেকে ইনপুট নেওয়া
    let heightInput = document.querySelector("#height").value;
    let weightInput = document.querySelector("#weight").value;
    let result = document.querySelector("#result");

    let height = parseFloat(heightInput);
    let weight = parseFloat(weightInput);

    // লজিক ফাংশন কল করা
    let output = calculateBMIValue(height, weight);

    // স্ক্রিনে রেজাল্ট দেখানো
    if (output === "Invalid Input") {
        result.innerHTML = "Provide valid Height & Weight!";
        result.style.color = "red";
    } else {
        // স্ট্যাটাস অনুযায়ী কালার সেট করা
        let color = "";
        if (output.status === "Normal") color = "green";
        else if (output.status === "Over Weight") color = "orange";
        else if (output.status === "Under Weight") color = "#e2cc00"; // Yellow
        else color = "red"; // Obese

        result.innerHTML = `${output.status} : <span>${output.bmi}</span>`;
        result.style.color = color;
    }
}