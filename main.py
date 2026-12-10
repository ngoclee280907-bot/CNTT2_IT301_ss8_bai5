"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")

def show_benchmark(rows):
    print("n | list (ms) | danh sách liên kết (ms)")
    for n, list_ms, linked_ms in rows:
        print(f"{n} | {list_ms:.2f} | {linked_ms:.2f}")

def main():
    feed = make_feed()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                k = input("Số thông báo: ")
                notices = latest(feed, k)
                for i, text in enumerate(notices, 1):
                    print(f"{i}. {text}")
            elif choice == "2":
                text = input("Nội dung: ")
                push(feed, text)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            elif choice == "3":
                i = input("Thứ tự: ")
                print(notice_at(feed, i))
            elif choice == "4":
                print("1. Đo thêm vào đầu")
                print("2. Đo đọc theo vị trí")
                sub_choice = input("Chọn chức năng (1-2): ").strip()
                if sub_choice == "1":
                    rows = bench_front(FRONT_SIZES)
                    show_benchmark(rows)
                elif sub_choice == "2":
                    rows = bench_index(INDEX_SIZES)
                    show_benchmark(rows)
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "5":
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")

if __name__ == "__main__":
    main()