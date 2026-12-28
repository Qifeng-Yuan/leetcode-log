---
id: 283
title: 移动零
difficulty: 简单
tag: 双指针
link: https://leetcode.cn/problems/move-zeroes/
---
## 反思
- `slow` 指向下一个非零元素的位置
- 遇到非零就 `swap`

## 代码
```cpp
void moveZeroes(vector<int>& nums) {
    int slow = 0;
    for (int fast = 0; fast < nums.size(); fast++) {
        if (nums[fast] != 0) {
            swap(nums[slow], nums[fast]);
            slow++;
        }
    }
}
```
