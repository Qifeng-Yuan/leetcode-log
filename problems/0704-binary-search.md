---
id: 704
title: 二分查找
difficulty: 简单
tag: 二分查找
link: https://leetcode.cn/problems/binary-search/
---
## 题意
有序数组中找 `target`，不存在返回 -1。

## 思路
- 闭区间 `[left, right]`
- 每次丢掉一半

## 代码
```cpp
int search(vector<int>& nums, int target) {
    int left = 0, right = nums.size() - 1;
    while (left <= right) {
        int middle = left + (right - left) / 2;   // 必须在循环内
        if (nums[middle] > target)      right = middle - 1;
        else if (nums[middle] < target) left = middle + 1;
        else return middle;
    }
    return -1;
}
```
