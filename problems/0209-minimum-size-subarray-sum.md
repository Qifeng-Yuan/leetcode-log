---
id: 209
title: 长度最小的子数组
difficulty: 中等
tag: 滑动窗口
link: https://leetcode.cn/problems/minimum-size-subarray-sum/
---
## 反思
- `result = min(result, j - i + 1)`：窗口和已达到 `target`，用当前窗口长度 `j - i + 1` 更新最短长度
- `return result == INT_MAX ? 0 : result`：`result` 还是初值说明没有符合条件的子数组，返回 0；否则返回 `result`

## 代码
```cpp
int minSubArrayLen(int target, vector<int>& nums) {
    int result = INT_MAX;
    int sum = 0;
    int i = 0;
    for (int j = 0; j < nums.size(); j++) {
        sum += nums[j];
        while (sum >= target) {
            result = min(result, j - i + 1);
            sum -= nums[i];
            i++;
        }
    }
    return result == INT_MAX ? 0 : result;
}
```
