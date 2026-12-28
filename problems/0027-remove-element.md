---
id: 27
title: 移除元素
difficulty: 简单
tag: 双指针
link: https://leetcode.cn/problems/remove-element/
---
## 反思
- `if` 的条件是要保留元素的条件：如果 `nums[fast]` 不等于 `val`，就用 `fast` 指向的元素覆盖 `slow` 指向的位置

## 代码
```cpp
int removeElement(vector<int>& nums, int val) {
    int slow = 0;
    for (int fast = 0; fast < nums.size(); fast++) {
        if (nums[fast] != val) {
            nums[slow] = nums[fast];
            slow++;
        }
    }
    return slow;
}
```
