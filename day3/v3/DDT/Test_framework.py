import requests,jsonpath,os,allure
from xToolkit import xfile
import pytest
from hctest_excel_to.excel_to import Excel
from string import Template
from gobal_value import g_var
import os

#方法1：使用pytest库读取excel并读取出来变成列表
测试数据列表 = xfile.read("接口测试用例.xls").excel_to_dict(sheet=1)

#方法2：读取Excel
ex = Excel("接口测试用例.xls")
ex.sheet_name="Sheet1"
#把Excel里的数据用不同的格式读取（列表，json，元组）
data = ex.get_key_value_list_to_list(start=1)
js_data  = ex.get_key_value_list_to_json(start=1)
tp_data = ex.get_key_value_list_to_tuple(start=1)

#把读取到的Excel数据传到test_excel，使用assert函数通过状态码判断接口
#ecal的作用是根据括号变更数据的格式，（）变成元组，[]变成字典
@pytest.mark.parametrize("case_info",js_data)
def test_excel(case_info):

    #先拿到URL，再用g_var拿到字典对象，如果URL里有$，Template会自动把url替换掉
    url = case_info["接口URL"]
    dic = g_var().show_dict()
    if "$" in url:
        url = Template(url).substitute(dic)

    #核心内容
    rep = requests.request(
        url = url,
        method = case_info["请求方式"],
        params = eval(case_info["URL参数"]),
        data = eval(case_info["JSON参数"])
    )
    #把拿到的对应数据写入对应的对象中去
    if case_info["提取参数"] is not None or case_info["提取参数"] != "":     #判断excel表中的提取参数是否不为空
        lst = jsonpath.jsonpath(rep.json(),"$.."+case_info["提取参数"])     #不为空时，用jsonpath提取参数，如（“$..token”）
        g_var().set_dict(case_info["提取参数"],lst[0])                  #提取的参数存放在g_var，如{“token”：“d4hry77erwqbncx12”}

    assert rep.status_code == case_info["预期状态码"]

    #启动pytest的测试运行器
if __name__ == "__main__":
    pytest.main(["-s","-v","--capture=sys","Test_framework.py","--clean-alluredir","--alluredir=allure-results"])
    os.system(r"allure generate -c -o TestReport")
    os.system(f"allure serve {os.getcwd()}\\allure-results")

#需要在终端运行，.\+文件名