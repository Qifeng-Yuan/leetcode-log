---
id: 904
title: 水果成篮
difficulty: 中等
tag: 滑动窗口
link: https://leetcode.cn/problems/fruit-into-baskets/
---
## 反思
- `fruits[j]` 是当前水果的种类，`cnt[种类]` 是这种水果的数量

## 代码
```cpp
int totalFruit(vector<int>& fruits) {
    unordered_map<int, int> cnt;
    int result = 0;
    int i = 0;
    for (int j = 0; j < fruits.size(); j++) {
        cnt[fruits[j]]++;
        while (cnt.size() > 2) {
            cnt[fruits[i]]--;
            if (cnt[fruits[i]] == 0) {
                cnt.erase(fruits[i]);
            }
            i++;
        }
        result = max(result, j - i + 1);
    }
    return result;
}
```
