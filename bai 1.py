""" 
    Phân tích lỗi: 
        khi chạy như vậy ta thấy rằng 
            Chi nhánh 1 tháng 1 là 120 tr
            NHƯNG khi lấy chi nhánh 1 tháng 2 thì lại là 90 không phải là 150 tr

            tương tự với các như Chi nhánh 2 tháng 1 
            và Chi nhánh 3 tháng 2 
        
        Giải thích 
            + Chi nhánh 1 tháng 2 thì là 150 nhưng lại là 90 là vì
                + code nó lấy từ hàng cột với dữ liệu [tháng][chi nhánh]
                => Sẽ lấy hàng 2 cột 1 không phải là hàng 1 cột 2 !
            + Chi nhánh 2 tháng 1 thì đúng lấy 90 nhưng lại là 150
                + code nó lấy từ hàng cột với dữ liệu [tháng][chi nhánh]
                => Sẽ lấy hàng 1 cột 2 không phải là hàng 2 cột 1 !
            + Chi nhánh 3 tháng 2 thì lấy đúng là 210 nhưng  hệ thống lại là 130
                + code nó lấy từ hàng cột với dữ liệu [tháng][chi nhánh]
                => Sẽ lấy hàng 2 cột 3 không phải là hàng 3 cột 2 !

        Lỗi 
            + Người dùng để lộn cột là chi nhánh thành tháng => Từ đó gây lẫn lộn giá trị
        Sửa lỗi
            Thay lại tháng thành cột còn chi nhánh sẽ là hàng
"""

revenues = [
    [120, 150, 100],
    [90, 110, 130],
    [200, 210, 220],
]

for branch in range(len(revenues)):
    for month in range(len(revenues)):
        revenue = revenues[branch][month]
        print(f"Chi nhánh {branch + 1}, Tháng {month + 1}: {revenue} triệu đồng")