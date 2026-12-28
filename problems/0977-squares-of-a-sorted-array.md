---
id: 977
title: 有序数组的平方
difficulty: 简单
tag: 双指针
status: 改错后
date: 2026-12-27
link: https://leetcode.cn/problems/squares-of-a-sorted-array/
---
## 题意
非递减数组，返回每个数平方后的有序数组。

## 思路
- 最大的平方一定在两端
- 相向指针，从结果数组末尾往前填

## 易错点
- `i++` 写成 `i--`，下标 -1 越界

## 代码
```cpp
vector<int> sortedSquares(vector<int>& nums) {
    vector<int> result(nums.size());
    int k = nums.size() - 1;
    for (int i = 0, j = nums.size() - 1; i <= j;) {
        if (nums[i] * nums[i] > nums[j] * nums[j]) {
            result[k--] = nums[i] * nums[i];
            i++;
        } else {
            result[k--] = nums[j] * nums[j];
            j--;
        }
    }
    return result;
}
```
