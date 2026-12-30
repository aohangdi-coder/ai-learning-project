def create_study_plan(subjects, hours):
    if not subjects:
        return "请至少输入一个学习科目"

    if hours <= 0:
        return "学习时间必须大于0"

    time_per_subject = hours / len(subjects)

    print("\n===== AI Learning Planner =====")
    print(f"每日学习时间：{hours}小时")
    print("\n今日学习安排：")

    for subject in subjects:
        print(
            f"{subject}: "
            f"{time_per_subject:.1f}小时"
        )

    print("\n加油，今天也要进步！")


if __name__ == "__main__":
    subjects = ["数学", "英语", "物理", "化学", "生物"]

    create_study_plan(subjects, 5)