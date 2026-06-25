import re


class MemberCard:
    # Class Attribute
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    # Getter cho points
    @property
    def points(self):
        return self.__points

    # Getter cho tier
    @property
    def tier(self):
        return self.__tier

    # Static Method kiểm tra mã thẻ
    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))

    # Instance Method tích điểm
    def earn_points(self, bill_amount):
        earned_points = bill_amount // 10000

        old_tier = self.__tier

        self.__points += earned_points

        if self.__points >= 100:
            self.__tier = "VIP"

        upgraded = (
            old_tier == "Standard"
            and self.__tier == "VIP"
        )

        return earned_points, upgraded

    # Instance Method đổi điểm
    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = (
            points_to_use
            * MemberCard.point_value_vnd
        )

        return True, discount

    # Class Method cập nhật tỷ giá
    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value


# ==========================
# DỮ LIỆU MẪU
# ==========================

cards = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

# Tạo dữ liệu điểm mẫu
cards[0].earn_points(1500000)  # 150 điểm => VIP
cards[1].earn_points(200000)   # 20 điểm


# ==========================
# HÀM HỖ TRỢ
# ==========================

def find_card(card_id):
    for card in cards:
        if card.card_id == card_id:
            return card
    return None


def display_cards():
    print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

    if len(cards) == 0:
        print("Chưa có thẻ thành viên nào!")
        return

    for index, card in enumerate(cards, start=1):
        print(
            f"{index}. Mã: {card.card_id} | "
            f"Tên: {card.name:<20} | "
            f"Điểm: {card.points:<5} | "
            f"Hạng: {card.tier}"
        )


def register_card():
    print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

    card_id = input("Nhập mã thẻ: ").strip()

    if not MemberCard.is_valid_card_id(card_id):
        print("Mã thẻ không hợp lệ!")
        print("Định dạng đúng: RC01, RC99...")
        return

    if find_card(card_id):
        print("\nMã thẻ đã tồn tại trong hệ thống!")
        print("Vui lòng kiểm tra lại.")
        return

    name = input("Nhập tên khách hàng: ").strip()

    new_card = MemberCard(card_id, name)

    cards.append(new_card)

    print("\nĐăng ký thẻ thành viên thành công!")
    print(f"Mã thẻ: {new_card.card_id}")
    print(f"Tên khách hàng: {new_card.name}")
    print(f"Điểm ban đầu: {new_card.points}")
    print(f"Hạng thẻ: {new_card.tier}")


def earn_points_menu():
    print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

    card_id = input("Nhập mã thẻ: ").strip()

    card = find_card(card_id)

    if not card:
        print("Không tìm thấy thẻ thành viên!")
        return

    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))

        if bill_amount <= 0:
            print("Hóa đơn không hợp lệ!")
            return

    except ValueError:
        print("Hóa đơn không hợp lệ!")
        return

    earned_points, upgraded = card.earn_points(bill_amount)

    print(f"\nKhách hàng: {card.name}")
    print(f"Hóa đơn: {bill_amount:,} VNĐ")
    print(f"Số điểm được tích: {earned_points}")
    print(f"Tổng điểm hiện tại: {card.points}")

    if upgraded:
        print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

    print(f"Hạng thẻ hiện tại: {card.tier}")


def redeem_points_menu():
    print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

    print(
        f"Tỷ giá hiện tại: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )

    card_id = input("Nhập mã thẻ: ").strip()

    card = find_card(card_id)

    if not card:
        print("Không tìm thấy thẻ thành viên!")
        return

    try:
        points_to_use = int(
            input("Nhập số điểm muốn sử dụng: ")
        )

    except ValueError:
        print("Số điểm không hợp lệ!")
        return

    success, discount = card.redeem_points(points_to_use)

    if success:
        print(f"\nĐã trừ {points_to_use} điểm.")
        print(
            f"Khách hàng được giảm giá "
            f"{discount:,} VNĐ vào hóa đơn!"
        )
        print(f"Số điểm còn lại: {card.points}")
        print(f"Hạng thẻ hiện tại: {card.tier}")

    else:
        print("\nKhông thể đổi điểm!")

        if points_to_use > card.points:
            print(
                "Số điểm muốn sử dụng vượt quá "
                "số điểm hiện có."
            )

        print(f"Điểm hiện tại của khách: {card.points}")
        print("Điểm cũ được giữ nguyên.")
        print(f"Số điểm sau giao dịch: {card.points}")


def update_rate():
    print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

    print(
        f"Tỷ giá hiện tại: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )

    try:
        new_value = int(
            input("Nhập tỷ giá mới cho 1 điểm: ")
        )

        if new_value <= 0:
            print("Tỷ giá phải lớn hơn 0!")
            return

    except ValueError:
        print("Tỷ giá không hợp lệ!")
        return

    MemberCard.update_point_value(new_value)

    print("\nCập nhật tỷ giá thành công!")
    print(
        f"Tỷ giá mới: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )


# ==========================
# MAIN
# ==========================

def main():
    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("================================================")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            display_cards()

        elif choice == "2":
            register_card()

        elif choice == "3":
            earn_points_menu()

        elif choice == "4":
            redeem_points_menu()

        elif choice == "5":
            update_rate()

        elif choice == "6":
            print(
                "\nCảm ơn bạn đã sử dụng hệ thống "
                "thẻ thành viên Rikkei Coffee!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()