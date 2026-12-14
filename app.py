HOC_PHI = 50000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def _tim_lop(ma_lop):
    for l in lop:
        if l["ma"] == ma_lop:
            return l
    return None


def dang_ky(ma_lop, ma_sv):
    l = _tim_lop(ma_lop)
    if l is None:
        return False
    if ma_sv in l["ds_sv"] or len(l["ds_sv"]) >= l["si_so"]:
        return False
    l["ds_sv"].append(ma_sv)
    return True


def xem_lop():
    tong_sv = 0
    for l in lop:
        so_sv = len(l["ds_sv"])
        tong_sv += so_sv
        print(f"{l['ma']} - {l['ten']}: {so_sv}/{l['si_so']}")
    return tong_sv * HOC_PHI


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    old_l = _tim_lop(lop_cu)
    new_l = _tim_lop(lop_moi)
    if old_l is None or new_l is None:
        return False
    if ma_sv not in old_l["ds_sv"]:
        return False
    if len(new_l["ds_sv"]) >= new_l["si_so"] or ma_sv in new_l["ds_sv"]:
        return False

    old_l["ds_sv"].remove(ma_sv)
    new_l["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print("L01 hợp lệ:", dang_ky("L01", "SV01"))
    print("L01 trùng SV:", dang_ky("L01", "SV01"))
    print("L01 SV2 hợp lệ:", dang_ky("L01", "SV02"))
    print("L01 đủ sĩ số:", dang_ky("L01", "SV03"))
    print("Lớp không tồn tại:", dang_ky("L99", "SV04"))
    dang_ky("L02", "SV05")

    print("--- Kiểm thử chuyển lớp ---")
    print("Chuyển lớp không tồn tại:", chuyen_lop("SV01", "L01", "L99"))
    print("SV không có ở lớp cũ:", chuyen_lop("SV99", "L01", "L02"))
    print("Chuyển sang lớp đã có mặt:", chuyen_lop("SV01", "L01", "L01"))
    print("Chuyển SV01 L01 -> L02 hợp lệ:", chuyen_lop("SV01", "L01", "L02"))
    print("Chuyển SV05 L02 -> L01 khi L01 trống 1 chỗ:", chuyen_lop("SV05", "L02", "L01"))
    print("Chuyển SV01 L02 -> L01 khi L01 đã đủ sĩ số:", chuyen_lop("SV01", "L02", "L01"))

    tong_hoc_phi = xem_lop()
    print("Tổng học phí đã thu:", tong_hoc_phi)
