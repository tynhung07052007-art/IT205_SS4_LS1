# Nhập tổng tiền hóa đơn: 600000
# ---- HÓA ĐƠN THANH TOÁN RIKKEI STORE ----
# Số tiền được giảm giá : 60000 VND
# Tổng tiền khách phải trả: 540000 VND 
# yêu cầu 1: Cho nhập vào tổng số tiền ban đầu của hóa đơn(số nguyên)
# yêu cầu 2: Tính số tiền giảm giá cho 2 trường hợp 
# nếu hóa đơn từ 500,,000 VND trở lên: Giam 10% tổng giá tiền
# nếu hóa đơn dưới 500,000 VND : không được giảm giá ( Giam 0% )
# yêu cầu 3: Tính toán số tiền thực tế khách phải trả thì sẽ dựa trên tổng tiền ban đầu trừ đi số tiền giảm giá 
# sau đó in kết quả.
# Yêu cầu 1: Nhập tổng số tiền ban đầu của hóa đơn (số nguyên)

tong_tien = int(input("Nhập tổng tiền hóa đơn: "))

if tong_tien >= 500000:
    giam_gia = tong_tien * 0.10   
else:
    giam_gia = 0                  
so_tien_phai_tra = tong_tien - giam_gia
print("---- HÓA ĐƠN THANH TOÁN RIKKEI STORE ----")
print(f"Số tiền được giảm giá : {int(giam_gia)} VND")
print(f"Tổng tiền khách phải trả: {int(so_tien_phai_tra)} VND")
