def by_price(trips):
    # Giá tăng dần, cùng giá thì giờ khởi hành sớm trước.
    return sorted(trips, key=lambda t: (t[2], t[1]))


def by_rating(trips):
    # Điểm giảm dần, cùng điểm thì giá thấp trước.
    return sorted(trips, key=lambda t: (-t[3], t[2]))