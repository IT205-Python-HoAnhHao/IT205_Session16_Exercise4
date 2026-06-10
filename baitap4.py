'''
Phân tích Thiết kế Hàm
    Hàm phụ trợ
        Tên hàm: find_patient_index(records, patient_id)
            Input: records: List[str], patient_id: str
            Output: int (vị trí index nếu tìm thấy, ngược lại trả về -1)
        Luồng xử lý:
            Duyệt qua danh sách records.
            Với mỗi chuỗi, kiểm tra .startswith(patient_id).
            Nếu đúng, trả về index.
            Nếu không tìm thấy, trả về -1.
        Chức năng 1: Xem danh sách hồ sơ bệnh án
            Tên hàm: display_records(records)
                Input: records: List[str]
                Output: None (in ra màn hình)
            Luồng xử lý:
                Nếu danh sách rỗng, in thông báo.
                Ngược lại, duyệt qua từng chuỗi.
                Tách chuỗi bằng .split("-").
                In ra theo format bảng căn lề.
        Chức năng 2: Thêm hồ sơ bệnh nhân mới
            Tên hàm: add_patient(records)
                Input: records: List[str]
                Output: None (cập nhật danh sách, in kết quả)
            Luồng xử lý:
                Nhập dữ liệu từ người dùng.
                Chuẩn hóa:
                    Mã BN: .upper().replace(" ", "").
                    Tên BN: thay - bằng khoảng trắng, viết hoa chữ cái đầu mỗi từ.
                    Năm sinh: kiểm tra .isdigit() và trong khoảng [1900, năm hiện tại].
                    Chẩn đoán: thay - bằng khoảng trắng, viết hoa chữ cái đầu tiên.
                    Kiểm tra trùng mã BN bằng find_patient_index.
                    Nếu hợp lệ, ghép chuỗi "BNxxx-Tên-Năm-Chẩn đoán" và thêm vào danh sách.
        Chức năng 3: Cập nhật chẩn đoán theo Mã BN
            Tên hàm: update_diagnosis(records)
                Input: records: List[str]
                Output: None
            Luồng xử lý:
                Nhập mã BN, chuẩn hóa .upper().replace(" ", "").
                Tìm index bằng find_patient_index.
                Nếu không thấy, in thông báo.
                Nếu thấy, tách chuỗi thành list.
                Nhập chẩn đoán mới, chuẩn hóa (xóa -, viết hoa chữ cái đầu).
                Gán lại phần tử cuối, ghép chuỗi mới, cập nhật vào danh sách.
        Chức năng 4: Báo cáo phân loại theo độ tuổi
            Tên hàm: generate_age_report(records)
            Input: records: List[str]
            Output: None
            Luồng xử lý:
                Lấy năm hiện tại bằng datetime.now().year.
                Duyệt qua danh sách, lấy năm sinh
                Tính tuổi = năm hiện tại - năm sinh.
                Phân loại:
                    - <16: trẻ em
                    - 16–60: trưởng thành
                    - >60: cao tuổi
                    - Đếm số lượng và in báo cáo.

        Chức năng 5: Thoát chương trình
            Luồng xử lý: In thông báo cảm ơn và thoát vòng lặp.
'''

# Triển khai code
from datetime import datetime

def find_patient_index(records, patient_id):
    for i, record in enumerate(records):
        if record.startswith(patient_id):
            return i
    return -1

def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for i, record in enumerate(records, start=1):
        parts = record.split("-")
        print(f"{i}. [{parts[0]}] {parts[1]:15} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")
    print("--------------------------------------------------------------------------")

def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    patient_id = input("Nhập mã bệnh nhân: ").upper().replace(" ", "")
    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
    
    name = input("Nhập tên bệnh nhân: ").replace("-", " ").title()
    year = input("Nhập năm sinh: ")
    if not year.isdigit():
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return
    year = int(year)
    current_year = datetime.now().year
    if year < 1900 or year > current_year:
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return
    
    diagnosis = input("Nhập chẩn đoán: ").replace("-", " ")
    diagnosis = diagnosis.capitalize()
    
    new_record = f"{patient_id}-{name}-{year}-{diagnosis}"
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_record)

def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").upper().replace(" ", "")
    index = find_patient_index(records, patient_id)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return
    
    parts = records[index].split("-")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    new_diag = input("Nhập chẩn đoán mới: ").replace("-", " ").capitalize()
    parts[3] = new_diag
    records[index] = "-".join(parts)
    print("\nCập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(records[index])

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.now().year
    child = adult = senior = 0
    for record in records:
        year = int(record.split("-")[2])
        age = current_year - year
        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            senior += 1
    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {senior} bệnh nhân")
    print("--------------------------------------")    

def main():
    patient_records = [
        "BN001-Nguyen Van A-1985-Viem Phoi",
        "BN002-Tran Thi B-1990-Sot Xuat Huyet",
        "BN003-Le Van C-2015-Viem Phe Quan"
    ]
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_records(patient_records)
            case "2":
                add_patient(patient_records)
            case "3":
                update_diagnosis(patient_records)
            case "4":
                generate_age_report(patient_records)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()