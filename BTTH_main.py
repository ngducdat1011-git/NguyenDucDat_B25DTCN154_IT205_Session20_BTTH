import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B",   "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C",     "price": 500.0, "status": "Booked", "seat": ("A", 2)},
]


def display_tickets(tickets):
    logging.info("User viewed ticket list.")
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<6}| {'Tên Khách Hàng':<16}| {'Giá Vé':<8}| {'Chỗ Ngồi':<9}| Trạng Thái")

    for ticket in tickets:
        try:
            seat_str = f"{ticket['seat'][0]}-{ticket['seat'][1]}"
            cancelled_tag = " [ĐÃ HỦY]" if ticket["status"] == "Cancelled" else ""
            print(
                f"{ticket['ticket_id']:<6}| {ticket['buyer_name']:<16}| {ticket['price']:<8}| {seat_str:<9}| {ticket['status']}{cancelled_tag}"
            )
        except KeyError as e:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: {e}")
            break


def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip()

    for t in tickets:
        if t["ticket_id"] == ticket_id:
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return

    buyer_name = input("Nhập tên khách hàng: ").strip()

    price = None
    while price is None:
        raw = input("Nhập giá vé: ").strip()
        try:
            price = float(raw)
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                price = None
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    seat_row = input("Nhập khu vực ghế: ").strip().upper()

    seat_num = None
    while seat_num is None:
        raw = input("Nhập số ghế: ").strip()
        if raw.isdigit():
            seat_num = int(raw)
        else:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_row, seat_num),
    }
    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()

    target = None
    for t in tickets:
        if t["ticket_id"] == ticket_id:
            target = t
            break

    if target is None:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    new_row = input("Nhập khu vực ghế mới: ").strip().upper()

    new_num = None
    while new_num is None:
        raw = input("Nhập số ghế mới: ").strip()
        if raw.isdigit():
            new_num = int(raw)
        else:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    target["seat"] = (new_row, new_num)
    print(f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_row}-{new_num}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {new_row}-{new_num}")


def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()

    target = None
    for t in tickets:
        if t["ticket_id"] == ticket_id:
            target = t
            break

    if target is None:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return

    if target["status"] == "Cancelled":
        print(f"\nVé {ticket_id} đã ở trạng thái Cancelled trước đó.")
        return

    target["status"] = "Cancelled"
    print(f"\nThành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")


def calculate_total_revenue(ticket_list):
    total = 0.0
    for ticket in ticket_list:
        if ticket.get("status") == "Booked":
            total += ticket["price"]
    return total


def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    try:
        booked_count = 0
        cancelled_count = 0
        total = 0.0

        for ticket in tickets:
            if ticket["status"] == "Booked":
                total += ticket["price"]
                booked_count += 1
            else:
                cancelled_count += 1

        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {total:,.1f}")
        logging.info(f"Revenue report generated. Total: {total}")

    except KeyError as e:
        print(f"Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(f"Missing key while calculating revenue: {e}")


if __name__ == "__main__":
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            display_tickets(ticket_db)
        elif choice == "2":
            book_ticket(ticket_db)
        elif choice == "3":
            change_seat(ticket_db)
        elif choice == "4":
            cancel_ticket(ticket_db)
        elif choice == "5":
            calculate_revenue(ticket_db)
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
            logging.info("Ticket management system closed.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")