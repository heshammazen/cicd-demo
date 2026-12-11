with open("index.html", encoding="utf-8") as f:
    data = f.read()

assert "المشروع شغال" in data, "النص المطلوب غير موجود في الصفحة!"
print("Test Passed!")
