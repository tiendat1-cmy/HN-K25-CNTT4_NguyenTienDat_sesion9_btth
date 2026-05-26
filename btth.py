branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False]

while True:
    choice = input(''' ===== HE THONG QUAN LÝ DOANH THU HIGHLANDS
1. Hien thị báo cáo doanh thu tổng hợp
2. Thong ke chi nhanh Cao nhat / Thap nhat
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoat chuong trinh

Nhập lựa chọn của bạn (1-4): ''')
    match choice:
        case '1' :
            print(f"{'Tên cơ sở':<30}      | {'Doanh thu':<15} | {'Trạng thái':<10}")
            print('-' * 65)
            for i in range(len(branch_names)):
                status = "Đạt" if target_achieved[i] else "Không đạt "
                print(f"{branch_names[i]:<35} | "f"{daily_revenues[i]:<15,} | "f"{status}")
            print('-' * 65)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues):,} VNĐ")
        case '2' :
            max_index = daily_revenues.index(max(daily_revenues))
            max_index = daily_revenues.index(max(daily_revenues))
            min_index = daily_revenues.index(min(daily_revenues))

            print("\n===== THỐNG KÊ DOANH THU =====")

            print(
                f"- Cơ sở có doanh thu CAO NHẤT: "
                f"{branch_names[max_index]} "
                f"({daily_revenues[max_index]:,} VNĐ)"
            )
            print(
                f"- Cơ sở có doanh thu THẤP NHẤT: "
                f"{branch_names[min_index]} "
                f"({daily_revenues[min_index]:,} VNĐ)"
            )
        case '3':
            failed_branches = []
            for i in range(len(branch_names)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])
            print("\n===== DANH SÁCH CƠ SỞ KHÔNG ĐẠT =====")
            if len(failed_branches) == 0:
                print("Tất cả cơ sở đều đạt chỉ tiêu.")
            else:
                for branch in failed_branches:
                    print("-", branch)
        case '4':
            print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break
        case _:
            print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 4!")
