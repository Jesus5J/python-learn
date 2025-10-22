import pymysql

"""
CREATE TABLE `users` (
    `id` int(11) NOT NULL AUTO_INCREMENT,
    `email` varchar(255) COLLATE utf8_bin NOT NULL,
    `password` varchar(255) COLLATE utf8_bin NOT NULL,
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin
AUTO_INCREMENT=1 ;
"""

connection = pymysql.connect(
    host='localhost',
    user='root',
    passwd='mysql',
    database = 'db',
    cursorclass=pymysql.cursors.DictCursor
)

with connection:
    # 插入一条数据
    with connection.cursor() as cursor:
        sql = "INSERT INTO `users` (`email`, `password`) VALUES (%s, %s)"
    try:
        cursor.execute(sql, ('webmaster@python.org', 'very-secret'))
        cursor.execute(sql, ('master@python.org', '123456'))
        # 手动提交请求
        connection.commit()
    except Exception as e:
        connection.rollback()

    with connection.cursor() as cursor:
        # 更新数据
        sql = "UPDATE `users` SET `password` = %s WHERE `email` = %s"

    try:
        cursor.execute(sql, ('654321', 'webmaster@python.org'))
        # 手动提交请求
        connection.commit()
    except Exception as e:
        connection.rollback()

    with connection.cursor() as cursor:
        # 删除数据
        sql = "DELETE FROM `users` WHERE `email` = %s"

    try:
        cursor.execute(sql, ('webmaster@python.org',))
        connection.commit()
    except Exception as e:
        connection.rollback()

    with connection.cursor() as cursor:
        # 读取数据
        sql = "SELECT * FROM `users` WHERE `email` = %s"
        cursor.execute(sql, ('master@python.org',))
        result = cursor.fetchall()
        print(result)

import socket
s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
s.connect(("8.8.8.8",80))
ip = s.getsockname()[0]
s.close()

with connection.cursor() as cursor:
    sql = "INSERT INTO `users`(email,password) VALUES(%s,%s)"
    try:
        cursor.execute(sql, (ip, '1234'))
        connection.commit()
    except:
        connection.rollback()
    connection.close()