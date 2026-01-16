import requests
import json # 只是为了用来美化打印，不是必须的

def get_weather(city_name, lat, lon):
    print(f"📡 正在连接气象卫星查询 {city_name} 的天气...")
    
    # --- 步骤 1: 构造 URL ---
    # 这是一个标准的 API 接口，参数通过 ? 和 & 连接
    # current_weather=true 表示我们只要现在的天气，不要预测
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    
    try:
        # --- 步骤 2: 发送请求 ---
        # timeout=5 意思是如果 5 秒没反应就报错，防止程序卡死
        response = requests.get(url, timeout=5)
        
        # --- 步骤 3: 检查状态 ---
        # raise_for_status() 是个好习惯：如果状态码不是 200，它直接报错，跳到 except
        response.raise_for_status() 
        
        # --- 步骤 4: 解析数据 ---
        data = response.json()
        
        # (可选) 打印原始数据看看长什么样
        # print(json.dumps(data, indent=2)) 

        # --- 步骤 5: 提取核心信息 ---
        # 数据通常层层包裹，要像剥洋葱一样拿
        # 比如结构通常是: { "current_weather": { "temperature": 25.5, ... } }
        weather = data["current_weather"]
        temp = weather["temperature"]
        wind = weather["windspeed"]
        
        print(f"✅ 查询成功！")
        print(f"🌆 城市: {city_name}")
        print(f"🌡️ 气温: {temp}°C")
        print(f"💨 风速: {wind} km/h")
        
    except requests.exceptions.ConnectionError:
        print("❌ 网络连接失败！请检查网线或 Wi-Fi。")
    except requests.exceptions.Timeout:
        print("❌ 请求超时！服务器响应太慢。")
    except Exception as e:
        print(f"❌ 发生了其他错误: {e}")

# --- 主程序 ---
print("=== 🌍 环球天气站 ===")
print("1. 北京")
print("2. 上海")
print("3. 纽约")

choice = input("请选择城市 (1-3): ")

if choice == "1":
    get_weather("北京", 39.90, 116.40)
elif choice == "2":
    get_weather("上海", 31.23, 121.47)
elif choice == "3":
    get_weather("纽约", 40.71, -74.00)
else:
    print("输入无效。")