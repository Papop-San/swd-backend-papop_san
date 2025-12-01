"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"
        if number > 10_000_000:
            return "number out of range"
        if number == 0:
            return "ศูนย์"
        
        units = ["", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
        positions = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]
       
        num_text = ""
        num_str = str(number)
        length = len(num_str)

        for i in range(length):
            n = int(num_str[i])
            if n == 0:
                continue
        
            pos = i % 6 
            million_count = i // 6
            
            if pos == 1:
                if n == 1:
                    num_text = "สิบ" + num_text
                elif n == 2:
                    num_text = "ยี่สิบ" + num_text
                else:
                    num_text = units[n] + "สิบ" + num_text
            elif pos == 0 and i != 0:
                if n == 1 and i > 0:
                    num_text = "เอ็ด" + num_text
                else:
                    num_text = units[n] + num_text
            else:
                num_text = units[n] + positions[pos] + num_text
            
            if pos == 5 and million_count > 0:
                num_text = "ล้าน" + num_text
            
        return num_text

s = Solution()
print(s.number_to_thai(101))
print(s.number_to_thai(21))
print(s.number_to_thai(1000000))