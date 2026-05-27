import sys
room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc.")
    sys.exit()  # Dừng chương trình ngay lập tức

print("\n--- BẮT ĐẦU TIẾN HÀNH KIỂM TRA ---")
for room_index in range(1, room_count + 1):
    print(f"\n>> Cấu hình cho Phòng học số {room_index}:")
    rows = int(input(f"   Nhập số hàng ghế: "))
    cols = int(input(f"   Nhập số ghế trên mỗi hàng: "))
    if rows > 10 or cols > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        break
    if rows <= 0 or cols <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue 
    print(f"   Sơ đồ chỗ ngồi phòng {room_index}:")
    
    for i in range(rows):
        for j in range(cols):
            print("*", end="")
        print()  
print("\n--- CHƯƠNG TRÌNH KẾT THÚC ---")