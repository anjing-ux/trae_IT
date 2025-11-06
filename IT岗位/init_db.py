import sqlite3

# 连接到SQLite数据库
conn = sqlite3.connect('jobs.db')
cursor = conn.cursor()

# 创建岗位信息表
cursor.execute('''
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT NOT NULL,
    job_title TEXT NOT NULL,
    salary TEXT,
    requirements TEXT,
    location TEXT,
    post_date TEXT,
    application_link TEXT,
    notes TEXT,
    status TEXT DEFAULT '待申请'
)
''')

# 提交更改并关闭连接
conn.commit()
conn.close()

print("数据库表创建成功！")