GIA_TRANG = 800
TRANG_TOI_DA = 20
giay_con = 30
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True


def xem_hang_doi():
    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        tong_trang += lenh["so_trang"]
        print(f"{stt}. {lenh['ma_sv']} - {lenh['so_trang']} trang")
    return tong_trang


def in_tiep():
    global giay_con
    if len(hang_doi) == 0:
        return -1
    lenh_dau = hang_doi[0]
    if giay_con < lenh_dau["so_trang"]:
        return -1
    hang_doi.pop(0)
    giay_con -= lenh_dau["so_trang"]
    return lenh_dau["so_trang"] * GIA_TRANG


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print(gui_lenh_in("25S1020001", 12))  # True
    print(gui_lenh_in("25S1020001", 5))   # False (SV đang có lệnh chờ)
    print(gui_lenh_in("25S1020002", 0))   # False (số trang < 1)
    print(gui_lenh_in("25S1020002", 25))  # False (> TRANG_TOI_DA)
    print(gui_lenh_in("25S1020002", 20))  # True
    print("Tổng số trang chờ in:", xem_hang_doi())  # 32
    print("Tiền in lệnh 1:", in_tiep())  # 12 * 800 = 9600 (giay_con còn 18)
    print("Lệnh 2 thiếu giấy:", in_tiep())  # -1 (cần 20 trang > 18)