# Vòng lặp ngoài: Duyệt qua 3 chi nhánh
for chi_nhanh in range(1, 4):
    total_students = 0 
    
    print(f"--- Nhập liệu cho Chi nhánh {chi_nhanh} ---")
    
    # Vòng lặp trong duyệt qua 3 lớp của chi nhánh hiện tại
    for lop in range(1, 4):
        so_hoc_vien = int(input(f"Nhập số học viên của lớp {lop}: "))
        
        # Cộng dồn số học viên vào tổng của chi nhánh
        total_students += so_hoc_vien
        
    # In ra báo cáo tổng số học viên
    print(f"=> Tổng số học viên của Chi nhánh {chi_nhanh} là: {total_students}\n")