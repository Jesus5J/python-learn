"""
    match x:
        case a:
            语句1
        case b:
            语句2
        case _:
            语句3
"""

match month := 3:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        print(f"{month}月有31天")
    case 4 | 6 | 9 | 11:
        print(f"{month}月有30天")
    case 2:
        print(f"{month}月有28天")
    case _:
        print(f"{month}月有?天")
