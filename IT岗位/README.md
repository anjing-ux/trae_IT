# IT岗位求职记录系统

这是一个使用Flask和SQLite开发的IT岗位求职记录系统，用于记录和管理个人的IT岗位求职信息。

## 系统功能

- **岗位添加**：添加新的岗位信息，包括企业名称、岗位名称、薪资、要求等字段
- **岗位列表**：查看所有岗位信息，支持按企业名称、岗位名称和申请状态进行筛选
- **岗位编辑**：修改已有岗位的详细信息
- **岗位删除**：删除不需要的岗位记录
- **分页显示**：当岗位数量较多时，支持分页浏览

## 技术栈

- **后端**：Python Flask
- **数据库**：SQLite
- **前端**：HTML, CSS, JavaScript

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
python init_db.py
```

### 3. 启动后端服务

```bash
python app.py
```

服务将在 http://localhost:5000 上运行

### 4. 访问系统

在浏览器中打开 `index.html` 文件即可访问系统界面

## 数据库结构

系统使用SQLite数据库，包含以下字段：

- `id`：岗位ID（主键，自动递增）
- `company_name`：企业名称（必填）
- `job_title`：岗位名称（必填）
- `salary`：薪资
- `requirements`：岗位要求
- `location`：工作地点
- `post_date`：发布日期
- `application_link`：申请链接
- `notes`：备注信息
- `status`：申请状态（默认为"待申请"）

## API接口

系统提供以下RESTful API接口：

- `GET /api/jobs`：获取岗位列表，支持筛选参数
- `GET /api/jobs/<id>`：获取单个岗位详情
- `POST /api/jobs`：添加新岗位
- `PUT /api/jobs/<id>`：更新岗位信息
- `DELETE /api/jobs/<id>`：删除岗位

## 使用说明

1. 在"添加岗位"标签页填写岗位信息并保存
2. 在"岗位列表"标签页查看所有岗位
3. 使用搜索功能筛选特定岗位
4. 点击"编辑"按钮修改岗位信息
5. 点击"删除"按钮删除不需要的岗位

## 注意事项

- 确保在使用系统前先启动后端服务
- 本系统仅用于学习和个人使用，不适合生产环境
- 浏览器需要支持JavaScript才能正常使用所有功能