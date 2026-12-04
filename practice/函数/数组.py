# import random


def insert(nums: list[int], num: int, index: int):
    # 先在列表末尾增加一个元素，扩容，腾出空间
    nums.append(0)
    # 从后往前，元素后移
    for i in range(len(nums)-1, index, -1):
        nums[i] = nums[i - 1]
    # 循环结束后，空位 index 放入新数字
    nums[index] = num


if __name__ == "__main__":
    nums = [1, 3, 2, 5, 4]
    print("数组 nums=", nums)
    insert(nums, 6, 3)
    print("在索引3处插入数字6,得到 nums=", nums)
