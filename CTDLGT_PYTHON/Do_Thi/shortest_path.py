import math

def tao_do_thi_tu_file():
    f=open(r"D:\PYTHON\CTDLGT_PYTHON\Đồ Thị\du_lieu.txt")
    so_dinh = int(f.readline().strip()) # strip để xóa /n và kí tự xuống dòng + int --> in ra số đỉnh =9
    cac_canh=f.readlines() # readline đọc 1 dòng còn cái này đọc hết các dòng còn lại lưu vào list
    f.close()

    dt = [[0 for _ in range(so_dinh)] for _ in range(so_dinh)] #Tạo một ma trận kề (adjacency matrix) kích thước so_dinh x so_dinh, khởi tạo tất cả giá trị bằng 0.
    for canh in cac_canh:
        canh = canh.strip()
        ds_gt=canh.split() # Tách chuỗi thành danh sách các chuỗi nhỏ dựa trên dấu cách. vd " 0 1 2"->["0","1","2"]
        if len(ds_gt) != 3:
            continue
        dong = int(ds_gt[0])
        cot = int(ds_gt[1])
        kcanh = int(ds_gt[2])
        dt[dong][cot]=kcanh
        dt[cot][dong]=kcanh
    return dt

def duong_di(ds_dinh_truoc,dinh_dich):
    ds = [dinh_dich]
    dinh = dinh_dich
    while True:
        dinh =ds_dinh_truoc[dinh] # lấy đỉnh trước đích đến điểm xuất phát thì dừng
        if dinh == None:
            break

        ds.insert(0,dinh) # chèn vào đầu danh sách
    ds= [str(x) for x in ds]
    return '-->'.join(ds)
def khoang_canh_ngan_nhat(ds_khoang_cach, ds_dinh_cay_ngan_nhat):
    nho_nhat= math.inf
    for dinh in range(len(ds_khoang_cach)):
        if ds_khoang_cach[dinh]<nho_nhat and ds_dinh_cay_ngan_nhat[dinh]==False:
            nho_nhat=ds_khoang_cach[dinh]
            dinh_nho_nhat=dinh

    return dinh_nho_nhat        
def dijkstra(do_thi, dinh_nguon):
    so_luong_dinh = len(do_thi)
    ds_khoang_canh = [math.inf] * so_luong_dinh
    ds_khoang_canh[dinh_nguon] = 0
    ds_dinh_cay_ngan_nhat = [False] * so_luong_dinh
    ds_dinh_truoc = [None] * so_luong_dinh

    for _ in range(so_luong_dinh):
        x = khoang_canh_ngan_nhat(ds_khoang_canh, ds_dinh_cay_ngan_nhat)
        ds_dinh_cay_ngan_nhat[x] = True

        for y in range(so_luong_dinh):
            if do_thi[x][y] > 0 and not ds_dinh_cay_ngan_nhat[y] and ds_khoang_canh[y] > ds_khoang_canh[x] + do_thi[x][y]:
                ds_khoang_canh[y] = ds_khoang_canh[x] + do_thi[x][y]
                ds_dinh_truoc[y] = x

    for dinh_dich in range(so_luong_dinh):
        noi_dung = str(dinh_dich) + " : "
        noi_dung += duong_di(ds_dinh_truoc, dinh_dich) + " : "
        noi_dung += str(ds_khoang_canh[dinh_dich])
        print(noi_dung)

def main():
    do_thi = tao_do_thi_tu_file()
    dinh_nguon = int(input("Nhập đỉnh nguồn: "))
    if dinh_nguon in range(len(do_thi)):
        dijkstra(do_thi, dinh_nguon)
    else:
        print("Nhập sai đỉnh nguồn!")

if __name__ == "__main__":
    main()