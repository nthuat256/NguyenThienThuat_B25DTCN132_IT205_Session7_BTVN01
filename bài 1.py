# student_name.strip() không thay đổi biến gốc vì chuỗi trong Python là bất biến.
# student_name.title() không có tác dụng vì kết quả không được gán lại cho biến.
# student_code.upper() không chuyển thành chữ hoa vì chỉ gọi phương thức mà không lưu kết quả.
# email.lower() không chuyển thành chữ thường vì biến vẫn giữ giá trị ban đầu.
# Muốn các phương thức xử lý chuỗi hoạt động đúng phải gán lại giá trị cho biến.

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)