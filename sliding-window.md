# 滑动窗口

适用：**连续**子数组 / 子串，且窗口扩大、缩小时条件单调变化。
`j` 进，`i` 出，每个元素最多进出一次，时间 $O(n)$。

| 求什么 | 何时缩小 | 在哪记录长度 |
|---|---|---|
| 最短 | 条件**满足**时 | `while` 里面 |
| 最长 | 条件**不合法**时 | `while` 外面 |

## 最短：[209. 长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum/)

元素全为正数。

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

## 最长：[904. 水果成篮](https://leetcode.cn/problems/fruit-into-baskets/)（看了答案）

即"最多含两种数的最长子数组"。记住三句话：右边进来；种类超了，左边出去；记录长度。

```cpp
int totalFruit(vector<int>& fruits) {
    unordered_map<int, int> cnt;   // 种类 -> 数量
    int i = 0, result = 0;
    for (int j = 0; j < fruits.size(); j++) {
        cnt[fruits[j]]++;
        while (cnt.size() > 2) {
            if (--cnt[fruits[i]] == 0) cnt.erase(fruits[i]);
            i++;
        }
        result = max(result, j - i + 1);
    }
    return result;
}
```

## 易错点

- 209 的循环条件写成 `j < nums.size() - 1`，漏掉最后一个元素
- 长度是 `j - i + 1`
- 缩小用 `while`，不是 `if`
