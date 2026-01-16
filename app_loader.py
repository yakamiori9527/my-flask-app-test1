import json

def load_settings(file_path):
    try:
        # 打开 JSON 文件
        with open(file_path, "r", encoding="utf-8") as f:
            # 魔法时刻：自动把 JSON 文本变成了 Python 字典
            data = json.load(f)
            return data
    except FileNotFoundError:
        print("❌ 找不到配置文件！")
        return None
    except json.JSONDecodeError:
        print("❌ 配置文件格式错误！请检查逗号或引号。")
        return None

# --- 模拟程序启动 ---
print("⚙️ 系统正在初始化...")
config = load_settings("config.json")

if config:
    print(f"✅ 成功加载: {config['app_name']} (v{config['version']})")
    
    # 像操作普通字典一样操作它
    if config['debug_mode']:
        print("⚠️ 警告：当前处于调试模式 (Debug Mode)")
    
    print("管理员名单:")
    for user in config['admin_users']:
        print(f" - {user}")
        
    # 甚至可以修改数据并存回去
    # 假设系统自动升级了
    config['version'] = 1.6
    
    print("\n系统升级中...正在写入新配置...")
    with open("config.json", "w", encoding="utf-8") as f:
        # ensure_ascii=False 保证中文能正常显示，indent=4 保证缩进美观
        json.dump(config, f, ensure_ascii=False, indent=4)
        
    print("✅ 配置已更新！")