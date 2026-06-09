def ti_le_nam(avg):
    if avg >= 100:
        return 'Hết khấu hao (Chờ thanh lý)'
    elif avg >= 99:
        return 'Khấu hao nhanh'
    elif avg >= 30:
        return 'Ổn định'
    else:
        return 'Mới mua'

def display_asset(list_asset):
    print('\n====== DANH SÁCH TÀI SẢN ======')
    if not list_asset:
        print('Danh sách rỗng !')
        return
        
    print(f"{'Mã định danh tài sản':<20} | {'Tên tài sản':<25} | {'Người/Phòng ban sử dụng':<30} | {'Nguyên giá trị ban đầu':<25} | {'Số năm sử dụng (Năm)':<25} | {'Số năm đã khấu hao':<20} | {'Số dư còn lại':<25} | {'Trạng thái':<40}")
    print('-' * 230)
    
    for a in list_asset:
        print(f"{a['id']:<20} | {a['name']:<25} | {a['use']:<30} | {a['price_old']:<25,} | {a['year_old']:<25} | {a['year_real']:<20} | {a['count']:<25,} | {a['status']:<40}")
        print('-' * 230)

def add_asset(list_asset):
    print('\n==== KHAI BÁO TÀI SẢN MỚI =====')
    new_id = input('Vui lòng nhập mã định danh tài sản mới: ').strip()
    
    for a in list_asset:
        if a['id'].lower() == new_id.lower():
            print('Mã tài sản đã tồn tại trên hệ thống !')
            return
            
    name = input('Nhập tên tài sản: ')
    use = input('Nhập người/phòng ban sử dụng: ')
    
    try:
        price_old = int(input('Nhập nguyên giá trị ban đầu (VNĐ): '))
        year_old = int(input('Nhập số năm sử dụng hữu ích: '))
        year_real = int(input('Nhập số năm thực tế đã khấu hao: '))
    except ValueError:
        print('Lỗi! Các giá trị giá và năm phải nhập bằng số.')
        return

    avg = (year_real / year_old) * 100 if year_old > 0 else 100
    status = ti_le_nam(avg)
    
    depreciated_value = (price_old / year_old) * year_real if year_old > 0 else price_old
    count = max(0, price_old - depreciated_value)

    new_asset = {
        'id': new_id,
        'name': name,
        'use': use,
        'price_old': price_old,
        'year_old': year_old,
        'year_real': year_real,
        'count': int(count),
        'status': status
    }
    list_asset.append(new_asset)
    print('Thêm tài sản mới thành công!')

def update_asset(list_asset):
    print('\n==== CẬP NHẬT THỜI GIAN KHẤU HAO ====')
    search_id = input('Nhập mã tài sản cần cập nhật số năm khấu hao: ').strip()
    
    for a in list_asset:
        if a['id'].lower() == search_id.lower():
            try:
                new_year_real = int(input(f"Nhập số năm thực tế đã khấu hao mới (Hiện tại là {a['year_real']} năm): "))
                a['year_real'] = new_year_real
                
                avg = (a['year_real'] / a['year_old']) * 100 if a['year_old'] > 0 else 100
                a['status'] = ti_le_nam(avg)
                depreciated_value = (a['price_old'] / a['year_old']) * a['year_real'] if a['year_old'] > 0 else a['price_old']
                a['count'] = int(max(0, a['price_old'] - depreciated_value))
                
                print('Cập nhật thời gian khấu hao thành công!')
                return
            except ValueError:
                print('Lỗi! Vui lòng nhập số hợp lệ.')
                return
    print('Không tìm thấy mã tài sản này trên hệ thống!')

def remove_asset(list_asset):
    print('\n==== XÓA TÀI SẢN KHỎI DANH MỤC ====')
    search_id = input('Nhập mã tài sản cần xóa: ').strip()
    
    for a in list_asset:
        if a['id'].lower() == search_id.lower():
            list_asset.remove(a)
            print(f'Đã xóa tài sản {search_id} thành công!')
            return
    print('Không tìm thấy mã tài sản này!')

def search_asset(list_asset):
    print('\n==== TÌM KIẾM TÀI SẢN ====')
    keyword = input('Nhập mã hoặc tên tài sản cần tìm: ').strip().lower()
    
    results = [a for a in list_asset if keyword in a['id'].lower() or keyword in a['name'].lower()]
    
    if not results:
        print('Không tìm thấy tài sản nào phù hợp!')
    else:
        display_asset(results)

def stats_asset(list_asset):
    print('\n==== THỐNG KÊ TRẠNG THÁI TÀI SẢN ====')
    if not list_asset:
        print('Hệ thống chưa có tài sản nào để thống kê.')
        return
        
    stats = {}
    for a in list_asset:
        status = a['status']
        stats[status] = stats.get(status, 0) + 1
        
    for status, count in stats.items():
        print(f"- Trạng thái '{status}': Có {count} tài sản")

def main():
    list_asset = [
        {
            'id': 'TS001',
            'name': 'May tinh Dell XPS 15',
            'use': 'Phòng Công Nghệ',
            'price_old': 35000000,
            'year_old': 5,
            'year_real': 2,
            'count': 21000000,
            'status': 'Khấu hao nhanh'
        }
    ]

    while True:
        print('\n===== HỆ THỐNG QUẢN LÝ TÀI SẢN =====')
        print('1. Hiển thị danh sách')
        print('2. Khai báo tài sản mới')
        print('3. Cập nhật thời gian khấu hao')
        print('4. Xóa tài sản khỏi danh mục')
        print('5. Tìm kiếm tài sản')
        print('6. Thống kê trạng thái tài sản')
        print('7. Tính toán khấu hao tự động (Bỏ qua)')
        print('8. Thoát')
        print('====================================')
        
        try:
            choice = int(input('Vui lòng chọn từ 1-8: '))
        except ValueError:
            print('Lỗi! Chỉ được nhập số.')
            continue
        
        match choice:
            case 1:
                display_asset(list_asset)
            case 2:
                add_asset(list_asset)
            case 3:
                update_asset(list_asset)
            case 4:
                remove_asset(list_asset)
            case 5:
                search_asset(list_asset)
            case 6:
                stats_asset(list_asset)
            # case 7:
            case 8:
                print('Đã thoát thành công!')
                break
            case _:
                print('Vui lòng nhập lại lựa chọn hợp lệ (1-8)!')

main()