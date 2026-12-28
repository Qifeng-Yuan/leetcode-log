---
id: 34
title: 查找元素的第一个和最后一个位置
difficulty: 中等
tag: 二分查找
status: 看答案
date: 2026-12-27
link: https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/
---
## 题意
非递减数组中找 `target` 的起止下标，要求 O(log n)。

## 思路
- 两次二分：第一个位置返回 `left`
- 最后一个位置返回 `right`

## 易错点
- 相等时没处理，死循环
- 第二段的 `<=` 写成 `<`
- 向后线性扫描是 O(n)

## 代码
```cpp
vector<int> searchRange(vector<int>& nums, int target) {
    int left = 0, right = nums.size() - 1;
    while (left <= right) {          // 第一个 >= target
        int middle = left + (right - left) / 2;
        if (nums[middle] < target) left = middle + 1;
        else right = middle - 1;
    }
    int start = left;
    if (start == nums.size() || nums[start] != target) return {-1, -1};

    right = nums.size() - 1;
    while (left <= right) {          // 最后一个 <= target
        int middle = left + (right - left) / 2;
        if (nums[middle] <= target) left = middle + 1;
        else right = middle - 1;
    }
    return {start, right};
}
```
