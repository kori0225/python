import configparser

# 创建 ConfigParser 对象
config = configparser.ConfigParser()

# 读取 INI 文件
config.read('config.ini')

# 获取所有节（section）
sections = config.sections()
print(f"所有节: {sections}")

# 检查某个节是否存在
if 'section1' in config:
    print("section1 存在")

# 获取某个节的所有键
options = config.options('section1')
print(f"section1 的所有键: {options}")

# 获取某个节的所有键值对
items = config.items('section1')
print(f"section1 的所有键值对: {items}")

# 获取具体的值
value1 = config.get('section1', 'key1')
print(f"section1.key1 = {value1}")

# 获取其他类型的值
int_value = config.getint('section1', 'int_key')  # 整数值
float_value = config.getfloat('section1', 'float_key')  # 浮点值
bool_value = config.getboolean('section1', 'bool_key')  # 布尔值