---
id: 977
title: 有序数组的平方
difficulty: 简单
tag: 双指针
link: https://leetcode.cn/problems/squares-of-a-sorted-array/
---
## 反思
- 最大的平方一定在两端
- 相向指针，从结果数组末尾往前填

## 代码
```cpp
vector<int> sortedSquares(vector<int>& nums) {
    vector<int> result(nums.size(), 0);
    int k = nums.size() - 1;
    int i = 0;
    int j = nums.size() - 1;
    while (i <= j) {
        if (nums[i] * nums[i] > nums[j] * nums[j]) {
            result[k] = nums[i] * nums[i];
            i++;
        } else {
            result[k] = nums[j] * nums[j];
            j--;
        }
        k--;
    }
    return result;
}
```
