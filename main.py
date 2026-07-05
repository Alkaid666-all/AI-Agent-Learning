from student import Student
from utils import input_number, print_line, find_student

# 全局存储所有学生
student_list = []

def show_menu():
    print_line()
    print("===== 学生信息管理系统 =====")
    print("1. 添加学生")
    print("2. 查询学生")
    print("3. 修改学生成绩")
    print("4. 删除学生")
    print("5. 展示全部学生")
    print("0. 退出系统")
    print_line()

def add_student():
    print("----- 添加学生 -----")
    sid = input("请输入学号：")
    name = input("请输入姓名：")
    score = input_number("请输入成绩：")
    # 判断学号是否重复
    if find_student(student_list, sid):
        print("该学号已存在，添加失败！")
        return
    new_stu = Student(sid, name, score)
    student_list.append(new_stu)
    print("添加成功！")

def search_student():
    print("----- 查询学生 -----")
    sid = input("输入要查询的学号：")
    stu = find_student(student_list, sid)
    if stu:
        stu.show_info()
    else:
        print("未找到该学生！")

def modify_score():
    print("----- 修改成绩 -----")
    sid = input("输入要修改的学号：")
    stu = find_student(student_list, sid)
    if not stu:
        print("未找到该学生！")
        return
    new_score = input_number("输入新成绩：")
    stu.set_score(new_score)
    print("成绩修改完成！")

def delete_student():
    print("----- 删除学生 -----")
    sid = input("输入要删除的学号：")
    stu = find_student(student_list, sid)
    if not stu:
        print("未找到该学生！")
        return
    student_list.remove(stu)
    print("删除成功！")

def show_all():
    print("----- 全部学生列表 -----")
    if len(student_list) == 0:
        print("暂无学生数据")
        return
    for s in student_list:
        s.show_info()

if __name__ == "__main__":
    while True:
        show_menu()
        opt = input_number("请输入功能序号：")
        if opt == 1:
            add_student()
        elif opt == 2:
            search_student()
        elif opt == 3:
            modify_score()
        elif opt == 4:
            delete_student()
        elif opt == 5:
            show_all()
        elif opt == 0:
            print("程序退出，再见！")
            break
        else:
            print("输入序号无效，请重新选择！")