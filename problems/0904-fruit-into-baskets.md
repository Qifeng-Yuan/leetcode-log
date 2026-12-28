---
id: 904
title: 水果成篮
difficulty: 中等
tag: 滑动窗口
status: 看答案
date: 2026-12-27
link: https://leetcode.cn/problems/fruit-into-baskets/
---
## 题意
最多含两种数的最长连续子数组。

## 思路
- 哈希表记录窗口里每种的个数
- 种类超过 2 时从左边移出

## 易错点
- 数量减到 0 要 `erase`

## 代码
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
