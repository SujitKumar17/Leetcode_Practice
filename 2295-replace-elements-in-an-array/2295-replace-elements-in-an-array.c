/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* arrayChange(int* nums, int numsSize, int** operations, int operationsSize, int* operationsColSize, int* returnSize) {
    static int pos[1000001];

    for (int i = 0; i < numsSize; i++) {
        pos[nums[i]] = i;
    }

    for (int i = 0; i < operationsSize; i++) {
        int from = operations[i][0];
        int to   = operations[i][1];
        int idx  = pos[from];
        nums[idx] = to;
        pos[to]   = idx;
    }

    *returnSize = numsSize;

    int* result = (int*)malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) {
        result[i] = nums[i];
    }
    return result;
}