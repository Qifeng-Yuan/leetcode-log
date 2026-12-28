# 二分查找

前提：数组非递减（允许重复）。每次丢掉一半，时间 $O(\log n)$。

## 模板（闭区间 `[left, right]`）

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

## 找边界

| 目标 | 右移 `left` 的条件 | 返回 |
|---|---|---|
| 第一个位置 | `nums[middle] < target` | `left` |
| 最后一个位置 | `nums[middle] <= target` | `right` |

找到第一个位置后，要检查下标是否越界、该位置是否等于 `target`。

## 题目

- [704. 二分查找](https://leetcode.cn/problems/binary-search/)
- [34. 查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/)
