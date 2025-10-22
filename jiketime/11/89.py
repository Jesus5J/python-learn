import json

import pymysql.cursors

# 连接数据库
connection = pymysql.connect(host='localhost',
                             user='root',
                             password='mysql',
                             database='db',
                             cursorclass=pymysql.cursors.DictCursor)

# with connection:
#     with connection.cursor() as cursor:
#         sql = "INSERT INTO `weather` (`city`,`date`,`temp`) VALUES (%s, %s,%s)"
#         cursor.execute(sql,('北京','20220620',30))
#         cursor.execute(sql,('北京','20220621',28))
#     connection.commit()

with connection:
    with connection.cursor() as cursor:
        sql = "SELECT * FROM `weather` WHERE `city` = %s"
        cursor.execute(sql,('北京'))
        results = cursor.fetchall()
        # [{'id': 1, 'city': '北京', 'date': '20220620', 'temp': '30'},
        # {'id': 2, 'city': '北京', 'date': '20220621', 'temp': '28'}]
        # print(result)
        city_data={}
        date_temp={}
        for result in results:
            date_temp[result['date']] = int(result['temp'])
            city_data[result['city']]=date_temp

        # print(date_temp) # {'20220620': 30, '20220621': 28}
        # print(city_data) # {'北京': {'20220620': 30, '20220621': 28}}

    with connection.cursor() as cursor:
        sql = "INSERT INTO `weather_new`(city,date_temp) VALUES(%s,%s)"
        for city, date_temp in city_data.items():
            value = json.dumps(date_temp)
            cursor.execute(sql,(city,value))
    connection.commit()

