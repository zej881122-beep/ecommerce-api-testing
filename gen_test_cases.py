import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
ws = wb.active
ws.title = '功能测试用例'

# Styles
header_font = Font(name='微软雅黑', bold=True, size=11, color='FFFFFF')
header_fill = PatternFill(start_color='1E293B', end_color='1E293B', fill_type='solid')
module_fill = PatternFill(start_color='EDE9FE', end_color='EDE9FE', fill_type='solid')
module_font = Font(name='微软雅黑', bold=True, size=11, color='4F46E5')
normal_font = Font(name='微软雅黑', size=10)
wrap_align = Alignment(wrap_text=True, vertical='center', horizontal='left')
center_align = Alignment(wrap_text=True, vertical='center', horizontal='center')
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)

headers = ['用例ID', '模块', '用例标题', '前置条件', '测试步骤', '预期结果', '优先级', '测试状态']
col_widths = [12, 12, 28, 22, 40, 40, 8, 10]

for col, (h, w) in enumerate(zip(headers, col_widths), 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center_align
    cell.border = thin_border
    ws.column_dimensions[get_column_letter(col)].width = w

# Test case data
test_cases = [
    # Auth module
    ('用户认证', '验证正常注册', '数据库无同名用户', 'POST /auth/register\nBody: {"username":"test1","email":"t1@t.com","password":"Test123"}', '201, {"msg":"User registered successfully"}', 'P0'),
    ('用户认证', '验证重复用户名注册', '已存在用户 test1', 'POST /auth/register\nBody: {"username":"test1","email":"new@t.com","password":"Test123"}', '400, {"msg":"Username already exists"}', 'P1'),
    ('用户认证', '验证重复邮箱注册', '已存在用户 test1', 'POST /auth/register\nBody: {"username":"new","email":"t1@t.com","password":"Test123"}', '400, {"msg":"Email already exists"}', 'P1'),
    ('用户认证', '验证注册缺少必填字段(username)', '无', 'POST /auth/register\nBody: {"email":"t@t.com","password":"Test123"}', '返回错误码(400或500)', 'P2'),
    ('用户认证', '验证注册缺少必填字段(password)', '无', 'POST /auth/register\nBody: {"username":"u1","email":"u1@t.com"}', '返回错误码(400或500)', 'P2'),
    ('用户认证', '验证正确登录并获取Token', '已注册用户 test1', 'POST /auth/login\nBody: {"username":"test1","password":"Test123"}', '200, 返回access_token', 'P0'),
    ('用户认证', '验证错误密码登录', '已注册用户 test1', 'POST /auth/login\nBody: {"username":"test1","password":"wrong"}', '401, {"msg":"Invalid credentials"}', 'P0'),
    ('用户认证', '验证不存在的用户登录', '无', 'POST /auth/login\nBody: {"username":"nobody","password":"xxx"}', '401, {"msg":"Invalid credentials"}', 'P1'),
    ('用户认证', '验证空用户名登录', '无', 'POST /auth/login\nBody: {"username":"","password":"xxx"}', '返回错误码', 'P2'),
    ('用户认证', '验证含特殊字符的密码', '已注册', '注册密码为 Test@#$%^ 的用户\n使用该密码登录', '200, 登录成功', 'P2'),

    # Product module
    ('商品管理', '验证获取全部商品列表', '数据库至少有1个商品', 'GET /products', '200, 返回商品列表JSON数组', 'P0'),
    ('商品管理', '验证获取单个商品详情', '存在 product_id=1', 'GET /products/1', '200, 返回商品详情JSON对象', 'P0'),
    ('商品管理', '验证获取不存在的商品', '不存在 product_id=9999', 'GET /products/9999', '404, 商品不存在', 'P1'),
    ('商品管理', '验证管理员新增商品', '已获得Admin JWT Token', 'POST /products\nHeader: Authorization: Bearer <admin_token>\nBody: {"name":"New","price":99.9,"stock":10}', '201, 商品创建成功', 'P0'),
    ('商品管理', '验证非管理员新增商品', '已获得普通用户JWT Token', 'POST /products\nHeader: Authorization: Bearer <user_token>\nBody: {"name":"x","price":1}', '403, Admin privilege required', 'P0'),
    ('商品管理', '验证无Token新增商品', '无Token', 'POST /products\nBody: {"name":"x","price":1}', '401, 未授权 Missing Authorization Header', 'P0'),
    ('商品管理', '验证新增商品缺少name字段', 'Admin JWT Token', 'POST /products\nBody: {"price":99.9}', '400, 缺少必填字段', 'P1'),
    ('商品管理', '验证新增商品价格字段为负数', 'Admin JWT Token', 'POST /products\nBody: {"name":"Test","price":-10}', '400或成功(取决于业务实现)', 'P2'),
    ('商品管理', '验证管理员编辑商品信息', 'Admin JWT, 存在商品1', 'PUT /products/1\nBody: {"name":"Updated","price":199.9}', '200, 更新成功', 'P1'),
    ('商品管理', '验证非管理员编辑商品', '普通用户JWT Token', 'PUT /products/1\nBody: {"name":"x"}', '403, Admin privilege required', 'P1'),
    ('商品管理', '验证编辑不存在的商品', 'Admin JWT Token', 'PUT /products/9999\nBody: {"name":"x"}', '404, 商品不存在', 'P2'),
    ('商品管理', '验证管理员删除商品', 'Admin JWT, 存在商品1', 'DELETE /products/1', '200, 删除成功', 'P1'),
    ('商品管理', '验证非管理员删除商品', '普通用户JWT Token', 'DELETE /products/1', '403, Admin privilege required', 'P1'),

    # Cart module
    ('购物车', '验证查看空购物车', 'JWT Token, 新用户无购物车', 'GET /cart\nHeader: Authorization: Bearer <token>', '200, {"cart":[]}', 'P0'),
    ('购物车', '验证添加商品到购物车', 'JWT Token, 存在商品1', 'POST /cart\nBody: {"product_id":1,"quantity":2}', '200, {"msg":"Product added to cart"}', 'P0'),
    ('购物车', '验证无Token访问购物车', '无Token', 'GET /cart', '401, Missing Authorization Header', 'P0'),
    ('购物车', '验证添加商品后查购物车', '已添加商品1数量2', 'GET /cart', '200, cart数组包含{"product_id":1,"quantity":2}', 'P0'),
    ('购物车', '验证更新已有商品数量', '购物车已有product_id=1,qty=2', 'POST /cart\nBody: {"product_id":1,"quantity":5}', '200, 数量更新为5', 'P1'),
    ('购物车', '验证添加不存在的商品到购物车', 'JWT Token', 'POST /cart\nBody: {"product_id":9999,"quantity":1}', '404 或错误响应', 'P2'),
    ('购物车', '验证从购物车删除商品', '购物车有product_id=1', 'DELETE /cart/1', '200, 商品已删除', 'P0'),
    ('购物车', '验证删除购物车中不存在的商品', 'JWT Token, 购物车无该商品', 'DELETE /cart/999', '404, 错误信息', 'P2'),
    ('购物车', '验证清空购物车', '购物车有商品', 'DELETE /cart/clear', '200, {"msg":"Cart cleared"}', 'P1'),
    ('购物车', '验证清空后购物车状态', '已清空购物车', 'GET /cart', '200, {"cart":[]}', 'P1'),
    ('购物车', '验证添加商品quantity为0', 'JWT Token', 'POST /cart\nBody: {"product_id":1,"quantity":0}', '应返回错误或忽略', 'P3'),
    ('购物车', '验证添加商品quantity为负数', 'JWT Token', 'POST /cart\nBody: {"product_id":1,"quantity":-1}', '应返回错误', 'P3'),

    # Order module
    ('订单管理', '验证空购物车下单', 'JWT Token, 购物车为空', 'POST /orders', '400, {"msg":"Cart is empty"}', 'P0'),
    ('订单管理', '验证正常下单流程', '购物车有商品', 'POST /orders', '201, 返回order_id, msg含成功', 'P0'),
    ('订单管理', '验证下单后购物车已清空', '已完成下单', 'GET /cart', '200, {"cart":[]}', 'P0'),
    ('订单管理', '验证无Token下单', '无Token', 'POST /orders', '401, Missing Authorization Header', 'P0'),
    ('订单管理', '验证查看订单历史', '已完成至少1个订单', 'GET /orders/history', '200, 返回订单列表含id/total/date', 'P0'),
    ('订单管理', '验证新用户空订单历史', 'JWT Token, 无订单记录', 'GET /orders/history', '200, 返回空列表', 'P1'),
    ('订单管理', '验证查看指定订单详情', '已完成下单, 已知order_id', 'GET /orders/<order_id>', '200, 返回订单详情含商品列表和价格', 'P1'),
    ('订单管理', '验证查看不存在的订单', 'JWT Token', 'GET /orders/9999', '404, 订单不存在', 'P2'),
    ('订单管理', '验证连续两次下单', '下单后重新加购物车', '重新添加商品后POST /orders', '201, 生成新order_id(非前次ID)', 'P1'),
    ('订单管理', '验证订单总额计算正确', '购物车: 商品单价99.99, quantity=2', 'POST /orders\nGET /orders/<id>', 'total应为199.98', 'P1'),
    ('订单管理', '验证多商品下单', '购物车包含多个不同商品', 'POST /orders', '201, 订单包含所有购物车商品', 'P1'),

    # Edge cases
    ('异常测试', '验证请求体非JSON格式', '无', 'POST /auth/login\nHeader: Content-Type: text/plain\nBody: "plain text"', '400 或 415', 'P3'),
    ('异常测试', '验证不支持的HTTP方法', '无', 'GET /auth/register (注册接口用GET)', '405 Method Not Allowed', 'P2'),
    ('异常测试', '验证超长username注册', '无', 'POST /auth/register\nBody: username为1000字符', '400 或截断错误', 'P3'),
    ('异常测试', '验证SQL注入防御', '无', 'POST /auth/login\nBody: {"username":"admin\'--","password":"x"}', '401, 不返回数据库错误信息', 'P2'),
    ('异常测试', '验证XSS注入防御', 'Admin JWT', 'POST /products\nBody: {"name":"<script>alert(1)</script>","price":10}', '201, XSS内容原样存储或转义', 'P3'),
]

row = 2
current_module = ''
tc_num = 0

for module, title, precondition, steps, expected, priority in test_cases:
    if module != current_module:
        current_module = module
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)
        cell = ws.cell(row=row, column=1, value=f'【{module}】')
        cell.font = module_font
        cell.fill = module_fill
        cell.alignment = center_align
        cell.border = thin_border
        for c in range(2, 9):
            ws.cell(row=row, column=c).fill = module_fill
            ws.cell(row=row, column=c).border = thin_border
        row += 1

    tc_num += 1
    values = [f'TC-{tc_num:03d}', module, title, precondition, steps, expected, priority, '待测试']
    for col, val in enumerate(values, 1):
        cell = ws.cell(row=row, column=col, value=val)
        cell.font = normal_font
        cell.alignment = wrap_align if col in (5, 6) else center_align
        cell.border = thin_border
        if col == 7:
            if val == 'P0':
                cell.fill = PatternFill(start_color='FEE2E2', end_color='FEE2E2', fill_type='solid')
            elif val == 'P1':
                cell.fill = PatternFill(start_color='FEF3C7', end_color='FEF3C7', fill_type='solid')
            elif val == 'P2':
                cell.fill = PatternFill(start_color='DBEAFE', end_color='DBEAFE', fill_type='solid')
            else:
                cell.fill = PatternFill(start_color='F1F5F9', end_color='F1F5F9', fill_type='solid')
    row += 1

# Summary sheet
ws2 = wb.create_sheet('统计')
ws2['A1'] = '测试用例统计'
ws2['A1'].font = Font(name='微软雅黑', bold=True, size=14, color='1E293B')

p0 = sum(1 for t in test_cases if t[5] == 'P0')
p1 = sum(1 for t in test_cases if t[5] == 'P1')
p2 = sum(1 for t in test_cases if t[5] == 'P2')
p3 = sum(1 for t in test_cases if t[5] == 'P3')
modules = len(set(t[0] for t in test_cases))

summary = [
    ('项目', '数值'),
    ('用例总数', tc_num),
    ('P0 核心用例', p0),
    ('P1 重要用例', p1),
    ('P2 一般用例', p2),
    ('P3 边缘用例', p3),
    ('覆盖模块数', modules),
]

for r, (k, v) in enumerate(summary, 3):
    ws2.cell(row=r, column=1, value=k).font = Font(name='微软雅黑', bold=True, size=11)
    ws2.cell(row=r, column=2, value=v).font = Font(name='微软雅黑', size=11)
    ws2.cell(row=r, column=1).border = thin_border
    ws2.cell(row=r, column=2).border = thin_border
ws2.column_dimensions['A'].width = 20
ws2.column_dimensions['B'].width = 14

path = r'D:\测试\ecommerce-api-testing\docs\测试用例-ecommerce电商系统.xlsx'
wb.save(path)
print(f'已生成 {tc_num} 条测试用例 (P0:{p0} P1:{p1} P2:{p2} P3:{p3}) 覆盖{modules}个模块')
print(f'文件: {path}')
