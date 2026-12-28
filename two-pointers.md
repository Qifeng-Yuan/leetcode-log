# 双指针

## 快慢指针（原地保留元素）

`fast` 负责读，`slow` 指向下一个保留元素该放的位置。`if` 里写的是**要保留的元素**的条件。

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

因为 $slow \le fast$，被覆盖的位置一定已经读过。

## 相向指针（从两端向中间）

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

## 题目

- [27. 移除元素](https://leetcode.cn/problems/remove-element/)
- [283. 移动零](https://leetcode.cn/problems/move-zeroes/)
- [977. 有序数组的平方](https://leetcode.cn/problems/squares-of-a-sorted-array/)
