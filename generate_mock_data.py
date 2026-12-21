import csv
import random
from datetime import datetime, timedelta

# กำหนด Seed เพื่อให้ได้ข้อมูลชุดเดิมที่สมจริง
random.seed(42)

# รายการบริการและราคา/ต้นทุนมาตรฐาน (ระบบแอร์ vs ระบบไฟ)
services = [
    ("ระบบแอร์", "ล้างแอร์ไม่ถอดตู้", 150, 800, 0),
    ("ระบบแอร์", "เติมน้ำยาแอร์", 200, 500, 0),
    ("ระบบแอร์", "เปลี่ยนคอยล์เย็น", 2500, 4500, 6),
    ("ระบบแอร์", "เปลี่ยนคอมเพรสเซอร์", 4500, 7500, 6),
    ("ระบบแอร์", "เปลี่ยนพัดลมโบเวอร์", 1100, 1900, 6),
    ("ระบบแอร์", "เปลี่ยนวาล์วแอร์และน้ำยา", 700, 1800, 3),
    ("ระบบไฟ", "เปลี่ยนแบตเตอรี่", 1800, 2600, 12),
    ("ระบบไฟ", "ซ่อมไดชาร์จ", 1200, 2800, 3),
    ("ระบบไฟ", "เปลี่ยนไดสตาร์ท", 2200, 3800, 6),
    ("ระบบไฟ", "เช็กและไล่สายไฟ", 100, 600, 0),
]

brands_models = {
    "Toyota": ["Vios", "Altis", "Hilux Revo", "Fortuner"],
    "Isuzu": ["D-Max", "MU-X"],
    "Honda": ["Civic", "City", "CR-V"],
    "Mitsubishi": ["Triton", "Pajero Sport"],
    "Nissan": ["Navara", "Almera"],
    "Mazda": ["Mazda 2", "BT-50"],
}

# สร้างฐานข้อมูลรถจำลอง 120 คัน (เพื่อให้มีรถกลับมาซ่อมซ้ำ)
cars = []
for i in range(1, 121):
    car_id = f"CAR-{i:03d}"
    brand = random.choice(list(brands_models.keys()))
    model = random.choice(brands_models[brand])
    # แบ่งกลุ่มลูกค้าทั่วไป vs ลูกค้าประจำ (Repeat) vs ขาจร
    segment = random.choices(
        ["ลูกค้าประจำ", "ลูกค้าทั่วไป", "ลูกค้าขาจร"], weights=[0.50, 0.35, 0.15]
    )[0]
    base_mileage = random.randint(45000, 180000)
    cars.append({
        "car_id": car_id,
        "brand": brand,
        "model": model,
        "segment": segment,
        "last_date": datetime(2024, 10, 1) + timedelta(days=random.randint(0, 90)),
        "last_mileage": base_mileage,
    })

rows = []
start_date = datetime(2025, 1, 1)
end_date = datetime(2026, 12, 20)

for job_num in range(1, 501):
    car = random.choice(cars)
    
    # จำลองวันที่ให้หน้าร้อน (มี.ค.-พ.ค.) และเสาร์-อาทิตย์มีความถี่สูงขึ้น
    while True:
        random_days = random.randint(0, (end_date - start_date).days)
        svc_date = start_date + timedelta(days=random_days)
        # เพิ่มโอกาสออกวันเสาร์-อาทิตย์ และช่วงหน้าร้อน
        weight = 1.0
        if svc_date.weekday() in [5, 6]:  # เสาร์-อาทิตย์
            weight += 0.6
        if svc_date.month in [3, 4, 5]:   # หน้าร้อน
            weight += 0.5
        if random.random() < (weight / 2.1):
            break

    # ตรวจสอบให้เวลาเรียงเดินหน้าสำหรับรถคันเดิม
    if svc_date <= car["last_date"]:
        svc_date = car["last_date"] + timedelta(days=random.randint(15, 120))
    if svc_date > end_date:
        svc_date = end_date

    # เพิ่มเวลาเข้าร้าน (08:30 - 17:30)
    hour = random.randint(8, 17)
    minute = random.choice([0, 15, 30, 45])
    timestamp_str = svc_date.strftime(f"%Y-%m-%d {hour:02d}:{minute:02d}:00")
    day_of_week = svc_date.strftime("%A")

    # คำนวณเลขไมล์ที่วิ่งเพิ่มขึ้นจริงตามจำนวนวันที่ผ่านไป
    days_diff = max(1, (svc_date - car["last_date"]).days)
    km_driven = days_diff * random.randint(35, 95)
    mileage_in = car["last_mileage"] + km_driven

    car["last_date"] = svc_date
    car["last_mileage"] = mileage_in

    # เลือกบริการ (หน้าร้อนเน้นแอร์)
    if svc_date.month in [3, 4, 5]:
        svc = random.choices(services, weights=[12, 15, 12, 8, 10, 10, 8, 8, 8, 9])[0]
    else:
        svc = random.choice(services)

    category, part_name, part_cost, total_price, warranty_m = svc

    # จำลองการเคลมประกัน (เกิดเฉพาะรายการที่มีประกัน และสุ่มเล็กน้อย)
    is_claim = "No"
    if warranty_m > 0 and random.random() < 0.08:
        is_claim = "Yes"
        part_cost = 0
        total_price = 0

    # จำลองสถานะการชำระเงิน (กลุ่มขาจรมีความเสี่ยงหนี้สูญ)
    if is_claim == "Yes":
        pay_status = "เคลมฟรี (ในประกัน)"
    elif car["segment"] == "ลูกค้าขาจร" and random.random() < 0.18:
        pay_status = random.choice(["ค้างชำระ", "หนี้สูญ (ตามไม่ได้)"])
    else:
        pay_status = "จ่ายครบ"

    # การออกบิล/ใบเสร็จ (ลูกค้าประจำขอเบิกบ่อย)
    receipt = "Yes" if (car["segment"] == "ลูกค้าประจำ" and random.random() < 0.75) else (
        "Yes" if random.random() < 0.2 else "No"
    )

    # ช่องทางที่พบเจอร้านและการจดจำร้าน
    source = random.choices(
        ["รู้จักร้านเดิมอยู่แล้ว", "Google Maps", "ป้ายหน้าร้าน", "นามบัตร", "กลุ่ม LINE หมู่บ้าน"],
        weights=[0.35, 0.25, 0.15, 0.10, 0.15]
    )[0]

    # สาเหตุ/เหตุการณ์ความสับสนร้านใกล้เคียง
    confusion = random.choices(
        ["ไม่มี", "เกือบเข้าผิดร้าน (สับสนป้าย)", "ดูหมุดแผนที่พลาด", "เคยเข้าผิดร้านแล้วกลับมา"],
        weights=[0.80, 0.10, 0.05, 0.05]
    )[0]

    rows.append([
        f"JOB-{job_num:04d}",
        timestamp_str,
        day_of_week,
        car["car_id"],
        car["brand"],
        car["model"],
        mileage_in,
        category,
        part_name,
        warranty_m,
        is_claim,
        car["segment"],
        receipt,
        pay_status,
        source,
        confusion,
        part_cost,
        total_price
    ])

headers = [
    "job_id", "service_timestamp", "day_of_week", "car_id", "car_brand", "car_model",
    "mileage_in", "service_category", "part_or_service", "warranty_months",
    "is_warranty_claim", "customer_segment", "receipt_issued", "payment_status",
    "traffic_source", "shop_confusion_issue", "part_cost", "total_price"
]

with open("aek_service_mock_500.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(rows)

print("สร้างไฟล์ aek_service_mock_500.csv จำนวน 500 แถวเรียบร้อยแล้วครับ!")
