---
id: 27
title: 移除元素
difficulty: 简单
tag: 双指针
link: https://leetcode.cn/problems/remove-element/
---
## 题意
原地删掉所有等于 `val` 的元素，返回剩余个数。

## 思路
- 快慢指针：`fast` 读，`slow` 写
- `if` 里写要保留的条件 `nums[fast] != val`

## 代码
```cpp
int removeElement(vector<int>& nums, int val) {
    int slow = 0;
    for (int fast = 0; fast < nums.size(); fast++) {
        if (nums[fast] != val) nums[slow++] = nums[fast];
    }
    return slow;
}
```
