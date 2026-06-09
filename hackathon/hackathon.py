cong_viec = [
    {"id":"TS001","ten_viec":"Thiet ke giao dien App","ten_nv":"Nguyen Van A","ngay_dk":10,"ngay_tt":14,'chenh_lech':4,"tien_do":"Quá hạn"},
    {"id":"TS002","ten_viec":"quan ly co so du lieu","ten_nv":"Tran Thi B","ngay_dk":10,"ngay_tt":10,'chenh_lech':0,"tien_do":"Bình thường"}
]
# def chenh_lech(cong_viec):
#         chenh_lech = cong_viec['ngay_tt'] - cong_viec['ngay_dk']
#         if chenh_lech>3:
#             tien_do ="Quá hạn"
#         elif 1== chenh_lech <=3:
#             tien_do ="Cần tăng tốc"
#         elif chenh_lech == 0:
#             tien_do ="Bình thường"
#         else:
#             tien_do ="Hoàn thiện thêm"
# chenh_lech()
def hien_thi(cong_viec):
    print("id | ten_viec | ten_nv | ngay_ht | ngay_tt | chenh_lech | tien_do ")
    print("-"*70)
    for i in cong_viec:
        print(f"{i["id"]} | {i["ten_viec"]} | {i["ten_nv"]} | {i["ngay_dk"]} | {i["ngay_tt"]} | {i["chenh_lech"]} | {i["tien_do"]}")
        print("-"*70)
def them_cong_viec(cong_viec):
    new_id = input("Nhập ID muốn thêm: ").strip().upper()
    check = False
    for i in cong_viec:
        if i["id"] == new_id:
            print("id đã có từ trước vui lòng nhập lại")
            check = True
            break
    if not check:
        ten_cong_viec_moi = input("Nhập tên công viêc: ")
        ten_nv = input("Nhập tên Nhân viên mới: ")
        ngay_dk = int(input("Nhập ngày dự kiến: "))
        ngay_tt = int(input("Nhập ngày thực tế: "))
        chenh_lech = cong_viec['ngay_tt'] - cong_viec['ngay_dk']
        if chenh_lech>3:
            tien_do ="Quá hạn"
        elif 1== chenh_lech <=3:
            tien_do ="Cần tăng tốc"
        elif chenh_lech == 0:
            tien_do ="Bình thường"
        else:
            tien_do ="Hoàn thiện thêm"
        cong_viec_moi = {
            "id":new_id,
            "ten_viec":ten_cong_viec_moi,
            "ten_nv":ten_nv,
            "ngay_dk":ngay_dk,
            "ngay_tt":ngay_tt,
            'chenh_lech':chenh_lech,
            "tien_do":tien_do
        }
        cong_viec.append(cong_viec_moi)
        print("thêm thành công !!!")
def cap_nhat_tien_do(cong_viec):
    id_cn = input("Nhập ID cần cập nhật: ").strip().upper()
    check = False
    for i in cong_viec:
        if i["id"] == id_cn:
            ten_vn_cn = input("Nhập tên bạn muốn cập nhật: ")
            cn_ngay_dk = int(input("Nhập ngày dự kiến: "))
            cn_ngay_tt = int(input("Nhập ngày thực tế: "))
            chenh_lech = cong_viec['cn_ngay_tt'] - cong_viec['cn_ngay_dk']
            if chenh_lech>3:
                tien_do ="Quá hạn"
            elif 1== chenh_lech <=3:
                tien_do ="Cần tăng tốc"
            elif chenh_lech == 0:
                tien_do ="Bình thường"
            else:
                tien_do ="Hoàn thiện thêm"
            i["ten_viec"] = ten_vn_cn
            i["ngay_dk"] = cn_ngay_dk
            i["ngay_tt"] = cn_ngay_tt
            i["chenh_lech"] = chenh_lech
            i["tien_do"] = tien_do
            check = True
            print("Cập nhật thành công")
    if not check:
        print("Ko tìm thấy id cần cập nhật")
def xoa_cong_viec(cong_viec):
    id_can_xoa = input("Nhập ID cần xóa: ").strip().upper()
    check = False
    for i in cong_viec:
        if i["id"] == id_can_xoa:
            chon = input("Bạn có muốn xóa công việc này hay ko(Y/N): ").upper()
            check = True
            if chon == "Y":
                cong_viec.remove(i)
                print("Bạn đã xóa thành công")
            else:
                print("Lỗi ko xóa thành công!!!")
                break
    if not check:
        print("ko tìm thấy người cần xóa")
def tim_kiem(cong_viec):
    while True:
        choice = input('''
1.Tìm theo id
2.tìm gần giống tên
chọn (1-2): ''')
        match choice:
            case '1':
                find_id = input("nhập id cần tìm: ").strip().upper()
                check = False
                for i in cong_viec:
                    if i['id'] == find_id:
                        print(f"{i["id"]} | {i["ten_viec"]} | {i["ten_nv"]} | {i["ngay_dk"]} | {i["ngay_tt"]} | {i["chenh_lech"]} | {i["tien_do"]}")
                        print("-"*70) 
                        check = True
                if not check:
                    print("ko tìm thấy id")
            case "2":      
                find_name = input("nhập tên cần tìm: ").strip().upper()
                check = False
                for i in cong_viec:
                    if find_name in i["id"].upper():
                        print(f"{i["id"]} | {i["ten_viec"]} | {i["ten_nv"]} | {i["ngay_dk"]} | {i["ngay_tt"]} | {i["chenh_lech"]} | {i["tien_do"]}")
                        print("-"*70) 
                        check = True
                if not check:
                    print("ko tìm thấy ten")
def thong_ke(cong_viec):
    hoan_thanh_som = 0
    binh_thuong = 0
    can_tang_toc = 0
    qua_han =0
    for i in cong_viec:
        if i["tien_do"] == "Hoàn thành sớm":
            hoan_thanh_som += 1
        if i["tien_do"] == "Bình thường":
            binh_thuong += 1
        if i["tien_do"] == "Cần tăng tốc":
            can_tang_toc += 1
        if i["tien_do"] == "Quá hạn":
            qua_han += 1
    print("số người Hoàn thành sớm: ",hoan_thanh_som)
    print("số người Bình thương: ",binh_thuong)
    print("số người Cần tăng tốc: ",can_tang_toc)
    print("số người Quá hạn: ",qua_han)

while True:
    choice = input('''
1.Hiển thị danh sách
2.Thêm mới công việc
3.Cập nhật tiến độ 
4.Xóa công việc khỏi dự án
5.Tìm kiếm công việc
6.Thống kê trạng thái
7.Phân loại tiến độ tự động
8.Thoát chương trình
hay nhập lựa chọn của bạn(1-8): ''')
    match choice:
        case '1':
            hien_thi(cong_viec)
        case '2':
            them_cong_viec(cong_viec)
        case '3':
            cap_nhat_tien_do(cong_viec)
        case '4':
            xoa_cong_viec(cong_viec)
        case '5':
            tim_kiem(cong_viec)
        case '6':
            thong_ke(cong_viec)
        case '7':
            pass
        case '8':
            print("cảm ơn bạn đã sử dụng")
            break
        case _:
            print("Lỗi yêu cầu nhập lại!!!")
