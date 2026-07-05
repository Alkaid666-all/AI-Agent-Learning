class Student:
    def __init__(self, sid, name, score):
        self.sid = sid    # 学号
        self.name = name  # 姓名
        self.score = score# 分数

    # 格式化输出学生信息
    def show_info(self):
        print(f"学号：{self.sid}，姓名：{self.name}，成绩：{self.score}")

    # 修改分数
    def set_score(self, new_score):
        self.score = new_score