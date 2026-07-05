def input_number(tip):
    """安全输入数字，防止报错"""
    while True:
        try:
            num = int(input(tip))
            return num
        except ValueError:
            print("输入错误，请输入数字！")

def print_line(char="-", length=30):
    """打印分割线美化界面"""
    print(char * length)

def find_student(student_list, sid):
    """根据学号查找学生，找到返回对象，没找到返回None"""
    for stu in student_list:
        if stu.sid == sid:
            return stu
    return None