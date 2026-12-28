---
id: 283
title: 移动零
difficulty: 简单
tag: 双指针
status: 看提示
date: 2026-12-27
link: https://leetcode.cn/problems/move-zeroes/
---
## 题意
原地把 0 移到末尾，非零元素顺序不变。

## 思路
- `slow` 指向下一个非零元素的位置
- 遇到非零就 `swap`

## 易错点
- 条件写成 `== 0`，0 全跑到前面
- `=` 和 `==` 混用

## 代码
```cpp
void moveZeroes(vector<int>& nums) {
    int slow = 0;
    for (int fast = 0; fast < nums.size(); fast++) {
        if (nums[fast] != 0) swap(nums[slow++], nums[fast]);
    }
}
```
