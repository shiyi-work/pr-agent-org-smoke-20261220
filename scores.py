"""用于验证 PR Agent 审查流程的独立示例。"""


def average_score(scores):
    """返回可迭代分数的平均值，空输入返回 0。"""
    values = tuple(scores)
    if not values:
        return 0
    return sum(values) / len(values)
