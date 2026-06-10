import logging

logging.basicConfig(
    level=logging.INFO,
    filename="arena_tickets.log",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]

def menu():
    """
    Hiển thị menu chương trình.
    """
    print("""=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===
1. Xem danh sách vé đã bán
2. Đặt vé mới
3. Đổi chỗ ngồi (Cập nhật vé)
4. Hủy vé
5. Báo cáo doanh thu
6. Thoát chương trình
========================================""")

def find_ticket_index(ticket_list, ticket_id):
    """
    Tìm vị trí vé theo mã vé.

    Args:
        ticket_list (list): Danh sách vé.
        ticket_id (str): Mã vé.

    Returns:
        int: Vị trí hoặc -1 nếu không tìm thấy.
    """
    for index, ticket in enumerate(ticket_list):
        if ticket.get("ticket_id") == ticket_id:
            return index
    return -1

def input_price():
    """
    Nhập giá vé hợp lệ.

    Returns:
        float: Giá vé hợp lệ.
    """
    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            return price
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

def input_seat_number(message):
    """
    Nhập số ghế hợp lệ.

    Args:
        message (str): Nội dung hiển thị.

    Returns:
        int: Số ghế hợp lệ.
    """
    while True:
        try:
            seat_number = int(input(message))
            if seat_number <= 0:
                print("Số ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            return seat_number
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")
            logging.warning("Invalid seat number input")

def calculate_total_revenue(ticket_list):
    """
    Tính tổng doanh thu từ các vé Booked.

    Args:
        ticket_list (list): Danh sách vé.

    Returns:
        float: Tổng doanh thu.
    """
    total = 0.0
    for ticket in ticket_list:
        try:
            if ticket["status"] == "Booked":
                total += ticket["price"]
        except KeyError as error:
            logging.error(f"Missing key while calculating revenue: {error}")
            return 0.0
    return total

def display_tickets(ticket_list):
    """
    Hiển thị danh sách vé.

    Args:
        ticket_list (list): Danh sách vé.
    """
    if not ticket_list:
        print("Hiện chưa có vé nào trong hệ thống.")
        return
    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<8} | {'Tên Khách Hàng':<20} | {'Giá Vé':<10} | {'Chỗ Ngồi':<10} | Trạng Thái")
    print("-" * 70)
    for ticket in ticket_list:
        try:
            seat = (f"{ticket['seat'][0]}-{ticket['seat'][1]}")
            status = ticket["status"]
            if status == "Cancelled":
                status += " [ĐÃ HỦY]"
            print(f"{ticket['ticket_id']:<8} | {ticket['buyer_name']:<20} | {ticket['price']:<10} | {seat:<10} | {status}")
        except KeyError as error:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: {error}")
    print("-" * 70)
    logging.info("User viewed ticket list.")

def book_ticket(ticket_list):
    """
    Đặt vé mới.

    Args:
        ticket_list (list): Danh sách vé.
    """
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip()
    if find_ticket_index(ticket_list, ticket_id) != -1:
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return
    buyer_name = input("Nhập tên khách hàng: ").strip()
    price = input_price()
    seat_area = input("Nhập khu vực ghế: ").strip().upper()
    seat_number = input_seat_number("Nhập số ghế: ")
    ticket_list.append({
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_area, seat_number)
    })
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")

def change_seat(ticket_list):
    """
    Đổi chỗ ngồi.

    Args:
        ticket_list (list): Danh sách vé.
    """
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()
    index = find_ticket_index(ticket_list, ticket_id)
    if index == -1:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return
    new_area = input("Nhập khu vực ghế mới: ").strip().upper()
    new_number = input_seat_number("Nhập số ghế mới: ")
    ticket_list[index]["seat"] = (new_area, new_number)
    print(f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_area}-{new_number}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {new_area}-{new_number}")

def cancel_ticket(ticket_list):
    """
    Hủy vé.

    Args:
        ticket_list (list): Danh sách vé.
    """
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()
    index = find_ticket_index(ticket_list,ticket_id)
    if index == -1:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return
    ticket = ticket_list[index]
    if ticket["status"] == "Cancelled":
        print(f"\nVé {ticket_id} đã ở trạng thái Cancelled trước đó.")
        return
    ticket["status"] = "Cancelled"
    print(
        f"\nThành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")

def calculate_revenue(ticket_list):
    """
    Báo cáo doanh thu.
    """
    print("\n--- BÁO CÁO DOANH THU ---")
    booked_count = 0
    cancelled_count = 0
    try:
        for ticket in ticket_list:
            if ticket["status"] == "Booked":
                booked_count += 1
            elif ticket["status"] == "Cancelled":
                cancelled_count += 1
        total_revenue = calculate_total_revenue(ticket_list)
        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {total_revenue}")
        logging.info(f"Revenue report generated. Total: {total_revenue}")
    except KeyError as error:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        logging.error(f"Missing key while calculating revenue: {error}")

def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            choice = int(choice)
            match choice:
                case 1:
                    display_tickets(ticket_db)
                case 2:
                    book_ticket(ticket_db)
                case 3:
                    change_seat(ticket_db)
                case 4:
                    cancel_ticket(ticket_db)
                case 5:
                    calculate_revenue(ticket_db)
                case 6:
                    print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
                    logging.info("Ticket management system closed.")
                    break
                case _:
                    print("Lựa chọn không hợp lệ.")
                    logging.warning("Invalid menu choice.")
        except ValueError:
            print("Lựa chọn phải là số từ 1 đến 6.")
            logging.warning("Invalid menu choice.")

if __name__ == "__main__":
    main()