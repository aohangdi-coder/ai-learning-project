def create_study_plan(subjects, hours):
    if not subjects:
        print("请至少输入一个科目")
        return

    if hours <= 0:
        print("学习时间必须大于0")
        return

    time_per_subject = hours / len(subjects)

    print("\n===== AI学习计划 =====")
    print("每日学习时间：", hours, "小时")

    for subject in subjects:
        print(subject, "：", round(time_per_subject, 1), "小时")

    print("\n计划生成成功！")


if __name__ == "__main__":
    subject_input = input("请输入科目，用逗号分隔：")
    subjects = [s.strip() for s in subject_input.split(",")]

    hours = float(input("请输入每天学习几小时："))

    create_study_plan(subjects, hours)