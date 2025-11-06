import requests

try:
    # 测试获取岗位列表API
    response = requests.get('http://localhost:5000/api/jobs')
    print(f"API响应状态码: {response.status_code}")
    print(f"API响应内容: {response.json()}")
    print("\nAPI测试成功！")
except Exception as e:
    print(f"API测试失败: {str(e)}")