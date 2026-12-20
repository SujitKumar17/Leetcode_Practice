#include <stdlib.h>

long long subArrayRanges(int* nums, int numsSize) {
    int* stack = (int*)malloc(numsSize * sizeof(int));
    int top = -1;
    long long minSum = 0;
    long long maxSum = 0;

    // 1. Sum of subarray minimums
    for (int i = 0; i <= numsSize; i++) {
        while (top != -1 && (i == numsSize || nums[stack[top]] >= nums[i])) {
            int mid = stack[top--];
            int left = (top == -1) ? -1 : stack[top];
            int right = i;
            minSum += (long long)nums[mid] * (mid - left) * (right - mid);
        }
        if (i < numsSize) {
            stack[++top] = i;
        }
    }

    top = -1;

    // 2. Sum of subarray maximums
    for (int i = 0; i <= numsSize; i++) {
        while (top != -1 && (i == numsSize || nums[stack[top]] <= nums[i])) {
            int mid = stack[top--];
            int left = (top == -1) ? -1 : stack[top];
            int right = i;
            maxSum += (long long)nums[mid] * (mid - left) * (right - mid);
        }
        if (i < numsSize) {
            stack[++top] = i;
        }
    }

    free(stack);
    return maxSum - minSum;
}