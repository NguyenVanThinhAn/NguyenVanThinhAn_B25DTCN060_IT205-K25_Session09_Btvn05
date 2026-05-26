order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    select = input("""
===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình
Nhập lựa chọn: """)
    
    if select == "1":
        if len(order_list) < 1:
            print("Danh sách đơn hàng hiện đang trống.")
            continue

        print("\nDanh sách đơn hàng hiện tại:")
        for i,v in enumerate(order_list):
            print(f"{i + 1}. {v}")
            
    elif select == "2":
        search_code = input("Nhập mã đơn hàng cần gán tài xế: ").strip().upper()
        found = False
        for i, order in enumerate(order_list):
            order_data = order.split(" - ")
            if order_data[0].strip() == search_code:
                found = True
                if order_data[1].strip() == "PENDING":
                    order_list[i] = order_data[0] + " - " + "ASSIGNED"
                    print("Gán tài xế thành công!")
                else:
                    print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                break
        if not found:
            print("Không tìm thấy mã đơn hàng.")
            
    elif select == "3":
        search_code = input("Nhập mã đơn hàng cần cập nhật trạng thái: ").strip().upper()
        found = False
        for i, order in enumerate(order_list):
            order_data = order.split(" - ")
            if order_data[0].strip() == search_code:
                found = True
                status = order_data[1].strip()
                if status == "ASSIGNED":
                    order_list[i] = order_data[0] + " - " + "DELIVERING"
                    print("Cập nhật trạng thái thành DELIVERING thành công!")
                elif status == "DELIVERING":
                    order_list[i] = order_data[0] + " - " + "COMPLETED"
                    print("Cập nhật trạng thái thành COMPLETED thành công!")
                elif status == "PENDING":
                    print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                elif status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
                elif status == "CANCELLED":
                    print("Đơn hàng đã bị hủy, không thể cập nhật.")
                break
        if not found:
            print("Không tìm thấy mã đơn hàng.")
            
    elif select == "4":
        search_code = input("Nhập mã đơn hàng cần hủy: ").strip().upper()
        found = False
        for i, order in enumerate(order_list):
            order_data = order.split(" - ")
            if order_data[0].strip() == search_code:
                found = True
                status = order_data[1].strip()
                if status == "PENDING" or status == "ASSIGNED":
                    order_list[i] = order_data[0] + " - " + "CANCELLED"
                    print("Hủy đơn hàng thành công!")
                elif status == "DELIVERING":
                    print("Đơn hàng đang được giao, không thể hủy.")
                elif status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể hủy.")
                elif status == "CANCELLED":
                    print("Đơn hàng đã được hủy trước đó.")
                break
        if not found:
            print("Không tìm thấy mã đơn hàng.")
            
    elif select == "5":
        print("Thoát chương trình")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")