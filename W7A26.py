import re
# W7A26
def extract_and_calculate(text: str):
    # Tìm các chuỗi số (hỗ trợ số âm và số thập phân)
    str_nums = re.findall(r'-?\d+(?:\.\d+)?', text)
    nums = [float(x) for x in str_nums]
    
    if not nums:
        return 0, 0
        
    total = sum(nums)
    avg = total / len(nums)
    return total, avg


