def read_md_tabel(my_text):
    '''
        解析Markdown表格为二维列表
    '''
    lines = [line.strip() for line in my_text.splitlines() if line.strip()]
    table_lines = []
    in_table = False
    for line in lines:
        if line.startswith("|"):
            in_table = True
            table_lines.append(line)
        elif in_table:
            break
    # 去掉分割行，解析表头+数据
    table_rows =[]
    for idx, row in enumerate(table_lines):
        if idx == 1:    # 跳过|---|---|分割行
            continue
        cells = [cell.strp() for cell in row.split("|")[1:-1]]
        table_lines.append(cells)
    return table_rows


def write_md_table(table_rows):
    """
        二维列表渲染为Markdown表格
    """
    if not table_rows:
        return ""
    # 表头
    header = "| " + " |".join(table_rows[0]) + " |"
    # 分隔行
    sep = "| " + " |".join(["---"] * len(table_rows[0])) + " |"
    # 数据行
    body = ["| " + " |".join(row) + " |" for row in table_rows[1:]]
    return "\n".join([header, sep] + body)

# 1.读取md文件
