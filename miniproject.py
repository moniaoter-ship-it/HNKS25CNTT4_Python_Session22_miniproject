import logging


def show_devices(devices):
    if len(devices) == 0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print("\n{:<10}{:<25}{:<15}{:<15}{:<15}".format(
        "ID", "LOCATION", "OLD", "NEW", "STATUS"
    ))

    for device in devices:
        print("{:<10}{:<25}{:<15}{:<15}{:<15}".format(
            device["id"],
            device["location"],
            device["old_index"],
            device["new_index"],
            device["status"]
        ))


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ")

    found = False

    for device in devices:
        if device["id"] == device_id:
            found = True

            while True:
                try:
                    old_index = float(input("Nhập chỉ số cũ: "))

                    if old_index < 0:
                        print("[Lỗi] (ERR-E03)")
                        continue

                    break

                except ValueError:
                    print("[Lỗi] (ERR-E03)")

            while True:
                try:
                    new_index = float(input("Nhập chỉ số mới: "))

                    if new_index < 0:
                        print("[Lỗi] (ERR-E03)")
                        continue

                    if new_index < old_index:
                        print("[Lỗi] (ERR-E02)")
                        continue

                    break

                except ValueError:
                    print("[Lỗi] (ERR-E03)")

            device["old_index"] = old_index
            device["new_index"] = new_index

            logging.info("Cap nhat thanh cong")
            print("[Thành công] Cập nhật thành công")
            break

    if not found:
        print("[Lỗi] (ERR-E01): Mã thiết bị không tồn tại")


def trigger_overload_alert(devices):
    device_id = input("Nhập mã thiết bị: ")

    found = False

    for device in devices:
        if device["id"] == device_id:
            found = True

            if device["status"] == "Overload":
                print("[Lỗi] (ERR-E04)")
                return

            consumption = device["new_index"] - device["old_index"]

            if consumption > 5000:
                device["status"] = "Overload"

                logging.warning(
                    f"Thiết bị {device_id} vượt ngưỡng an toàn"
                )

                print("[Thành công] Đã chuyển sang OVERLOAD")
            else:
                print("Thiết bị chưa vượt ngưỡng 5000 kWh")

    if not found:
        print("[Lỗi] (ERR-E01): Mã thiết bị không tồn tại")


def calculate_energy_financials(devices):
    total_kwh = 0

    for device in devices:
        total_kwh += (
            device["new_index"] - device["old_index"]
        )

    discount = 0

    if total_kwh >= 50000:
        discount = 3

    total_money = total_kwh * 3000
    total_money = total_money * (100 - discount) / 100

    return total_kwh, discount, total_money


def main():
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        print("\n===== SMART ENERGY MONITOR =====")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng điện và chi phí")
        print("5. Thoát")

        try:
            choice = int(input("Chọn chức năng: "))

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(devices)

            elif choice == 3:
                trigger_overload_alert(devices)

            elif choice == 4:
                total_kwh, discount, total_money = (
                    calculate_energy_financials(devices)
                )

                print("\nTổng điện tiêu thụ:", total_kwh, "kWh")
                print("Chiết khấu:", discount, "%")
                print("Tổng tiền:", format(total_money, ",.0f"), "VND")

            elif choice == 5:
                print("Tạm biệt!")
                break

            else:
                print("[Lỗi] (ERR-E05)")

        except ValueError:
            print("[Lỗi] (ERR-E05)")


main()