---
id: 704
title: 二分查找
difficulty: 简单
tag: 二分查找
link: https://leetcode.cn/problems/binary-search/
---
## 反思

## 代码
```cpp
int search(vector<int>& nums, int target) {
    int left = 0;
    int right = nums.size() - 1;
    while (left <= right) {
        int middle = left + (right - left) / 2;
        if (nums[middle] > target) {
            right = middle - 1;
        } else if (nums[middle] < target) {
            left = middle + 1;
        } else {
            return middle;
        }
    }
    return -1;
}
```
