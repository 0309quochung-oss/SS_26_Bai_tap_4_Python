from abc import ABC, abstractmethod


class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass


class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + self.upgrade_level * 10

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + other.base_damage
        new_upgrade_level = self.upgrade_level + other.upgrade_level
        return Weapon(new_name, new_base_damage, new_upgrade_level)


class MagicMixin:
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"{self.name} đang phát sáng rực rỡ!")


class MagicSword(Weapon, MagicMixin):
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        return self.base_damage + self.upgrade_level * 10 + self.magic_power


def nhap_so_duong(prompt):
    try:
        value = int(input(prompt))
    except ValueError:
        print("\nGiá trị không hợp lệ!")
        return None
    if value <= 0:
        print("\nGiá trị phải lớn hơn 0!")
        return None
    return value


def hien_thi_kho(inventory):
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
        return
    print(f"{'STT':<6}| {'Tên vũ khí':<30} | {'Loại':<12} | {'Cấp':<6}| Sát thương tổng")
    print("-" * 80)
    for i, item in enumerate(inventory, start=1):
        loai = type(item).__name__
        print(f"{i:<6}| {item.name:<30} | {loai:<12} | {item.upgrade_level:<6}| {item.calculate_total_damage()}")


def ren_vu_khi_vat_ly(inventory):
    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
    name = input("Nhập tên vũ khí: ").strip().title()
    base_damage = nhap_so_duong("Nhập sát thương gốc: ")
    if base_damage is None:
        return
    upgrade_level = nhap_so_duong("Nhập cấp cường hóa: ")
    if upgrade_level is None:
        return

    weapon = Weapon(name, base_damage, upgrade_level)
    inventory.append(weapon)

    print("\n>> Rèn vũ khí vật lý thành công!")
    print(f"Tên vũ khí: {weapon.name}")
    print("Loại: Weapon")
    print(f"Cấp cường hóa: {weapon.upgrade_level}")
    print(f"Sát thương tổng: {weapon.calculate_total_damage()}")


def ren_kiem_ma_thuat(inventory):
    print("\n--- RÈN KIẾM MA THUẬT ---")
    name = input("Nhập tên kiếm ma thuật: ").strip().title()
    base_damage = nhap_so_duong("Nhập sát thương gốc: ")
    if base_damage is None:
        return
    upgrade_level = nhap_so_duong("Nhập cấp cường hóa: ")
    if upgrade_level is None:
        return
    magic_power = nhap_so_duong("Nhập sức mạnh phép thuật: ")
    if magic_power is None:
        return

    sword = MagicSword(name, base_damage, upgrade_level, magic_power)
    inventory.append(sword)

    print("\n>> Rèn kiếm ma thuật thành công!")
    print(f"Tên vũ khí: {sword.name}")
    print("Loại: MagicSword")
    print(f"Cấp cường hóa: {sword.upgrade_level}")
    print(f"Sát thương gốc: {sword.base_damage}")
    print(f"Sức mạnh phép thuật: {sword.magic_power}")
    print(f"Sát thương tổng: {sword.calculate_total_damage()}")


def tham_dinh_vu_khi(inventory):
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return

    w1, w2 = inventory[0], inventory[1]
    print("Vũ khí thứ nhất:")
    print(f"{w1.name} | Loại: {type(w1).__name__} | Sát thương: {w1.calculate_total_damage()}")
    print("\nVũ khí thứ hai:")
    print(f"{w2.name} | Loại: {type(w2).__name__} | Sát thương: {w2.calculate_total_damage()}")

    try:
        if w1 > w2:
            print(f"\nKết quả: {w1.name} mạnh hơn {w2.name}.")
        elif w2 > w1:
            print(f"\nKết quả: {w2.name} mạnh hơn {w1.name}.")
        else:
            print("\nKết quả: Hai vũ khí có sức mạnh ngang nhau.")
    except TypeError as e:
        print(f"\n{e}")


def dung_hop_vu_khi(inventory):
    print("\n--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return

    w1, w2 = inventory[0], inventory[1]
    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
    print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage()}")
    print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương: {w2.calculate_total_damage()}")

    try:
        new_weapon = w1 + w2
    except TypeError as e:
        print(f"\n{e}")
        return

    inventory.remove(w1)
    inventory.remove(w2)
    inventory.append(new_weapon)

    print("\n>> Dung hợp vũ khí thành công!")
    print(f"Đã xóa khỏi kho: {w1.name}")
    print(f"Đã xóa khỏi kho: {w2.name}")
    print(f"\nVũ khí mới: {new_weapon.name}")
    print("Loại: Weapon")
    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
    print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")


def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            hien_thi_kho(inventory)
        elif choice == "2":
            ren_vu_khi_vat_ly(inventory)
        elif choice == "3":
            ren_kiem_ma_thuat(inventory)
        elif choice == "4":
            tham_dinh_vu_khi(inventory)
        elif choice == "5":
            dung_hop_vu_khi(inventory)
        elif choice == "6":
            print("\nThoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1-6.")


if __name__ == "__main__":
    main()