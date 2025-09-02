import os
import pytest
import subprocess
import glob


def check_allure_available():
    """检查Allure命令行工具是否可用"""
    try:
        result = subprocess.run("allure --version", shell=True,
                                capture_output=True, text=True)
        return result.returncode == 0
    except:
        return False


def run_tests():
    """运行测试并生成报告"""

    # 目录设置
    results_dir = "allure-results"
    report_dir = "test-report"

    # 确保目录存在
    os.makedirs(results_dir, exist_ok=True)
    os.makedirs(report_dir, exist_ok=True)

    print("=" * 50)
    print("开始执行测试...")

    # 检查Allure是否可用
    if not check_allure_available():
        print("错误: Allure命令行工具未安装或未配置到PATH中")
        print("请参考: https://docs.qameta.io/allure/#_installing_a_commandline")
        return False

    # 执行测试
    pytest_args = [
        "-s", "-v",
        "Test_framework.py",
        "--clean-alluredir",
        f"--alluredir={results_dir}"
    ]

    print(f"执行命令: pytest {' '.join(pytest_args)}")
    exit_code = pytest.main(pytest_args)
    print(f"测试执行完成，退出代码: {exit_code}")

    # 检查结果文件
    json_files = glob.glob(os.path.join(results_dir, "*.json"))
    print(f"找到 {len(json_files)} 个JSON结果文件")

    if not json_files:
        print("未找到任何测试结果，可能原因:")
        print("1. 测试文件路径错误")
        print("2. 测试被跳过或过滤")
        print("3. 测试框架配置问题")
        return False

    # 生成Allure报告
    print("\n" + "=" * 50)
    print("生成Allure报告...")

    cmd = f"allure generate {results_dir} -o {report_dir} --clean"
    print(f"执行命令: {cmd}")

    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)

    if result.returncode != 0:
        print("报告生成失败!")
        print("标准输出:", result.stdout)
        print("错误输出:", result.stderr)
        return False

    # 检查报告是否生成成功
    report_index = os.path.join(report_dir, "index.html")
    if os.path.exists(report_index):
        print("报告生成成功!")
        print(f"报告位置: {os.path.abspath(report_index)}")

        # 尝试打开报告
        try:
            open_report = input("是否在浏览器中打开报告? (y/n): ")
            if open_report.lower() == 'y':
                open_cmd = f"allure open {report_dir}"
                subprocess.run(open_cmd, shell=True)
        except:
            print("无法自动打开报告，请手动打开")

        return True
    else:
        print("报告生成失败: 未找到index.html文件")
        return False


if __name__ == "__main__":
    success = run_tests()
    if not success:
        print("\n问题排查建议:")
        print("1. 确保已安装Allure命令行工具")
        print("2. 运行 'allure --version' 检查安装")
        print("3. 确保测试文件存在且包含可执行的测试用例")
        print("4. 检查pytest和allure-pytest插件是否已安装")