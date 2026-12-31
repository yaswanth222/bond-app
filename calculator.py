import sys

coupon = float(sys.argv[1])
price = float(sys.argv[2])
current_yield = coupon / price

print(f"Current yield: {current_yield:.2%}")