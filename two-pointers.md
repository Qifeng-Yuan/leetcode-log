# 双指针

## 快慢指针（原地保留元素）

`fast` 负责读，`slow` 指向下一个保留元素该放的位置。`if` 里写的是**要保留的元素**的条件。

```cpp
int removeElement(vector<int>& nums, int val) {
    int slow = 0;
    for (int fast = 0; fast < nums.size(); fast++) {
        if (nums[fast] != val) nums[slow++] = nums[fast];
    }
    return slow;
}
```

因为 $slow \le fast$，被覆盖的位置一定已经读过。

## 相向指针（从两端向中间）

```cpp
vector<int> sortedSquares(vector<int>& nums) {
    vector<int> result(nums.size());
    int k = nums.size() - 1;
    for (int i = 0, j = nums.size() - 1; i <= j;) {
        if (nums[i] * nums[i] > nums[j] * nums[j]) {
            result[k--] = nums[i] * nums[i];
            i++;
        } else {
            result[k--] = nums[j] * nums[j];
            j--;
        }
    }
    return result;
}
```

## 题目与易错点

**[27. 移除元素](https://leetcode.cn/problems/remove-element/)**：快慢指针模板题。

**[283. 移动零](https://leetcode.cn/problems/move-zeroes/)**：保留非零元素，用 `swap` 把 0 换到后面。

- 条件写成 `== 0`，结果 0 全跑到前面

**[977. 有序数组的平方](https://leetcode.cn/problems/squares-of-a-sorted-array/)**：最大的平方一定在两端。

- `i++` 写成 `i--`，下标变成 -1，越界
