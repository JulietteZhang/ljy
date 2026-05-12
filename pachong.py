# 导入爬虫必备库
import requests

# 1. 目标网页地址（豆瓣阅读，安全无反爬，适合新手）
url = "https://read.douban.com"

# 2. 发送请求，获取网页内容
try:
    # 模拟浏览器访问，防止被网站拦截
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # 检查请求是否成功

    # 3. 提取网页里的书籍标题（简单文本匹配，新手易懂）
    html = response.text
    book_list = []
    # 查找所有推荐书籍标题
    start_flag = '<div class="title">'
    end_flag = '</div>'
    
    start = 0
    while True:
        # 查找标题开始位置
        start_idx = html.find(start_flag, start)
        if start_idx == -1:
            break
        # 查找标题结束位置
        end_idx = html.find(end_flag, start_idx)
        # 截取标题文本
        title = html[start_idx + len(start_flag):end_idx].strip()
        book_list.append(title)
        start = end_idx

    # 4. 保存到本地 TXT 文件
    with open("豆瓣推荐书籍.txt", "w", encoding="utf-8") as f:
        f.write("=== 豆瓣阅读推荐书籍 ===\n\n")
        for i, book in enumerate(book_list, 1):
            f.write(f"{i}. {book}\n")

    print("✅ 爬虫完成！文件已保存：豆瓣推荐书籍.txt")
    print(f"📚 共抓取到 {len(book_list)} 本书籍标题")

# 异常处理（网络报错、网站打不开时提示）
except Exception as e:
    print(f"❌ 出错了：{e}")