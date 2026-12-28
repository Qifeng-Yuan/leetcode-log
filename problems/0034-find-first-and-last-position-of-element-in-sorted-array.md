---
id: 34
title: 查找元素的第一个和最后一个位置
difficulty: 中等
tag: 二分查找
link: https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/
---
## 反思
- 两次二分：第一个位置返回 `left`
- 最后一个位置返回 `right`

## 代码
```cpp
vector<int> searchRange(vector<int>& nums, int target) {
    int left = 0;
    int right = nums.size() - 1;
    while (left <= right) {
        int middle = left + (right - left) / 2;
        if (nums[middle] < target) {
            left = middle + 1;
        } else {
            right = middle - 1;
        }
    }

    int start = left;
    if (start == nums.size() || nums[start] != target) {
        return {-1, -1};
    }

    right = nums.size() - 1;
    while (left <= right) {
        int middle = left + (right - left) / 2;
        if (nums[middle] <= target) {
            left = middle + 1;
        } else {
            right = middle - 1;
        }
    }
    return {start, right};
}
```
