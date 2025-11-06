from flask import Flask, request, jsonify, send_from_directory
import sqlite3
import json
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)  # 启用CORS，允许跨域访问

# 数据库连接函数
def get_db_connection():
    conn = sqlite3.connect('jobs.db')
    conn.row_factory = sqlite3.Row
    return conn

# 获取所有岗位
@app.route('/api/jobs', methods=['GET'])
def get_jobs():
    conn = get_db_connection()
    
    # 获取查询参数
    company = request.args.get('company')
    job_title = request.args.get('job_title')
    status = request.args.get('status')
    
    # 构建查询
    query = "SELECT * FROM jobs WHERE 1=1"
    params = []
    
    if company:
        query += " AND company_name LIKE ?"
        params.append(f"%{company}%")
    if job_title:
        query += " AND job_title LIKE ?"
        params.append(f"%{job_title}%")
    if status:
        query += " AND status = ?"
        params.append(status)
    
    query += " ORDER BY id DESC"
    
    jobs = conn.execute(query, params).fetchall()
    conn.close()
    
    return jsonify([dict(job) for job in jobs])

# 获取单个岗位
@app.route('/api/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    conn = get_db_connection()
    job = conn.execute('SELECT * FROM jobs WHERE id = ?', (job_id,)).fetchone()
    conn.close()
    
    if job is None:
        return jsonify({'error': '岗位不存在'}), 404
    
    return jsonify(dict(job))

# 添加岗位
@app.route('/api/jobs', methods=['POST'])
def add_job():
    new_job = request.json
    
    if not new_job or not 'company_name' in new_job or not 'job_title' in new_job:
        return jsonify({'error': '缺少必要字段'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO jobs (company_name, job_title, salary, requirements, location, post_date, application_link, notes, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        new_job.get('company_name'),
        new_job.get('job_title'),
        new_job.get('salary', ''),
        new_job.get('requirements', ''),
        new_job.get('location', ''),
        new_job.get('post_date', ''),
        new_job.get('application_link', ''),
        new_job.get('notes', ''),
        new_job.get('status', '待申请')
    ))
    
    conn.commit()
    job_id = cursor.lastrowid
    conn.close()
    
    return jsonify({'id': job_id, **new_job}), 201

# 更新岗位
@app.route('/api/jobs/<int:job_id>', methods=['PUT'])
def update_job(job_id):
    conn = get_db_connection()
    job = conn.execute('SELECT * FROM jobs WHERE id = ?', (job_id,)).fetchone()
    
    if job is None:
        conn.close()
        return jsonify({'error': '岗位不存在'}), 404
    
    update_data = request.json
    
    # 构建更新查询
    fields = []
    values = []
    
    for key, value in update_data.items():
        if key != 'id':  # 不更新id
            fields.append(f"{key} = ?")
            values.append(value)
    
    values.append(job_id)
    
    query = f"UPDATE jobs SET {', '.join(fields)} WHERE id = ?"
    
    conn.execute(query, values)
    conn.commit()
    conn.close()
    
    return jsonify({'message': '岗位更新成功'})

# 删除岗位
@app.route('/api/jobs/<int:job_id>', methods=['DELETE'])
def delete_job(job_id):
    conn = get_db_connection()
    
    # 检查岗位是否存在
    job = conn.execute('SELECT * FROM jobs WHERE id = ?', (job_id,)).fetchone()
    if job is None:
        conn.close()
        return jsonify({'error': '岗位不存在'}), 404
    
    conn.execute('DELETE FROM jobs WHERE id = ?', (job_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': '岗位删除成功'})

# 根路由，提供index.html页面
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)