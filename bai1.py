menu = '''
+=================================================+
|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK         |
+=================================================+
|  1. Nhập và phân tích thông tin video           |
|  2. Chuẩn hóa tên tài khoản                     |
|  3. Kiểm tra tính hợp lệ của hashtag            |
|  4. Tìm kiếm và thay thế từ khóa trong mô tả    |
|  5. Thoát chương trình                          |
+=================================================+
'''
status= False

while True:
    print(menu)
    
    choice = input("MỜI BẠN CHỌN CHỨC NĂNG TỪ 1-5: ").strip()

    if choice.isdigit():
        choice = int(choice)
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập một số từ 1 đến 5.")
        continue

    match choice:

        case 1:
            while True:
                user_name = input("Nhập tên tài khoản TikTok: ").strip()
                
                if user_name:
                    break
                else:
                    print("Tên tài khoản không được để trống. Vui lòng nhập lại.")
            while True:
                video_title = input("Nhập tiêu đề video: ").strip().title()

                if video_title:
                    break
                else:
                    print("Tiêu đề video không được để trống. Vui lòng nhập lại.")
            while True:       
                description = input("Nhập mô tả video: ").strip()

                if description:
                    break
                else:
                    print("Mô tả video không được để trống. Vui lòng nhập lại.")
            while True:
                hashtags = input("Nhập hashtag (cách nhau bằng dấu phẩy): ").strip()
                list_hashtags = hashtags.split(",")
                list_temp = []
                for hashtag in list_hashtags:
                    if hashtag.strip():
                        list_temp.append('#' + hashtag.strip())
                if list_temp:
                    break
                else:
                    print("Hashtag không được để trống. Vui lòng nhập lại.")
            print(f"""
=====Thông tin video đã nhập=====
- Tên tài khoản: {user_name}
- Tiêu đề video: {video_title}
- Mô tả video: {description}
- Độ dài mô tả: {len(description)} ký tự
- Số lượng từ trong mô tả: {len(description.split())} từ
- Danh sách hashtag: {list_temp}
- Số lượng hashtag: {len(list_temp)}
- Mô tả video chuyển sang chữ thường: {description.lower()}
- Mô tả video chuyển sang chữ hoa: {description.upper()}
==================================
""")
            status = True
            

        case 2:
            if status == False:
                print("Bạn chưa nhập thông tin video. Vui lòng chọn chức năng 1 để nhập thông tin trước.")
                continue
            print(f"""
Tên tài khoản ban đầu là: {user_name}
Tên tài khoản đã được chuẩn hóa: @{user_name.lower()}
""")
        case 3:
            if status == False:
                print("Bạn chưa nhập thông tin video. Vui lòng chọn chức năng 1 để nhập thông tin trước.")
                continue

            new_hashtags = input("Hãy nhập một hashtag mới: ").strip()

            if not new_hashtags:
                print("Hashtag không được rỗng.")

            elif len(new_hashtags) < 2:
                print("Hashtag phải có ít nhất 2 ký tự.")

            elif not new_hashtags.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự '#'.")

            elif " " in new_hashtags:
                print("Hashtag không được chứa khoảng trắng.")

            else:
                valid = True
                for hashtag in new_hashtags[1:]:
                    if not (hashtag.isalnum() or hashtag == "_"):
                        valid = False
                        break
                if valid:
                    print(f"Hashtag '{new_hashtags}' hợp lệ.")
                    list_temp.append(new_hashtags)
                    print("Đã thêm hashtag vào danh sách.")
                    print(f"Danh sách hashtag hiện tại: {list_temp}")

                else:
                    print("Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới.")
            
        case 4:
                
            if status == False:
                print("Bạn chưa nhập thông tin video. Vui lòng chọn chức năng 1 để nhập thông tin trước.")
                continue

            find_keyword = input("Nhập từ khóa cần tìm: ").strip()
            replace_keyword = input("Nhập từ khóa thay thế: ").strip()

            if not find_keyword:
                print("Từ khóa cần tìm không được để trống.")

            elif find_keyword in description:

                count_keyword = description.count(find_keyword)

                new_description = description.replace(find_keyword, replace_keyword)

                print(f"""
===== KẾT QUẢ THAY THẾ =====
- Từ khóa cần tìm: {find_keyword}
- Từ khóa thay thế: {replace_keyword}
- Số lần xuất hiện: {count_keyword}

Mô tả sau khi thay thế:
{new_description}
============================
""")

            else:
                print(f"Không tìm thấy từ khóa '{find_keyword}' trong mô tả video.")
            
        case 5:
            print("Cảm ơn bạn đã sử dụng chương trình. Hẹn gặp lại!")
            break
        case _: 
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")  
