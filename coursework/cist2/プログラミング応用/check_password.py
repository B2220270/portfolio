import re
def validate_password(password):
        pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])[A-Za-z0-9]{12,}'
        if re.match(pattern, password):
                print("パスワードの強度は十分です")
        else:
                print("パスワードの強度は不十分です")

# 使用例
print("123456abcdef")
password = "123456abcdef"
validate_password(password)

print("123456AbCdEf")
password = "123456AbCdEf"
validate_password(password)
