---
id: 209
title: 长度最小的子数组
difficulty: 中等
tag: 滑动窗口
status: 参考题解
date: 2026-12-27
link: https://leetcode.cn/problems/minimum-size-subarray-sum/
---
## 题意
正整数数组，和 >= `target` 的最短连续子数组长度。

## 思路
- `j` 右移加进来
- 和够了就记录长度并移出左边，用 `while`

## 易错点
- 子数组必须连续，不能挑最大值
- `j < nums.size() - 1` 漏掉最后一个元素

## 代码
```cpp
int minSubArrayLen(int target, vector<int>& nums) {
    int i = 0, sum = 0, result = INT_MAX;
    for (int j = 0; j < nums.size(); j++) {
        sum += nums[j];
        while (sum >= target) {
            result = min(result, j - i + 1);
            sum -= nums[i++];
        }
    }
    return result == INT_MAX ? 0 : result;
}
```
