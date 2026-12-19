"""用于验证 PR Agent 审查流程的独立示例。"""


def average_score(scores):
    """返回平均分，空输入返回 0。"""
    if not scores:
        return 0
    return sum(scores) / len(scores)
