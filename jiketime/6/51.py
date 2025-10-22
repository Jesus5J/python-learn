"""
    模拟电商购物车
    需求分析：
        1.确认商品名称，数量，金额，总额
        2.调整商品数量
        3.合并并付款
"""
# 用列表模拟商品
products = [[1000,'iphone','phone',12000.00],
            [1001,'ipad','pad',15000.00],
           [1002,"macbook","laptop",20000.00]]
# 字典模拟购物车 "product_id":"product_number"
cart = {1000:1,1001:2,1002:3}

# 获取产品名
def get_name(product_id):
    for product in products:
        if product[0] == product_id:
            return product[1]

# 获取产品价格
def get_price(product_id):
    for product in products:
        if product[0] == product_id:
            return product[3]

# 展示购物车内容
def showCart():
    total_money = 0
    for product in cart.keys():
        print(f"购物车中有：{get_name(product)}，数量：{cart[product]}")
        total_money += get_price(product)*cart[product]
    print(f"总金额：{total_money}")

# 添加商品
def add_product(product_id,product_num):
    if product_id in cart.keys():
        cart[product_id] += product_num
    else:
        cart[product_id] = product_num

# 删除商品
def remove_product(product_id):
    if product_id in cart.keys():
        if cart[product_id] == 0:
            del cart[product_id]
        else:
            cart[product_id] -= 1
# 清空购物车
def clean_cart():
    cart.clear()


clean_cart()
# remove_product(1000)
showCart()