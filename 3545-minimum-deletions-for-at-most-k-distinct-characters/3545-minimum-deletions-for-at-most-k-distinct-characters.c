#include <stdlib.h>

int cmp(const void* a, const void* b) {
    return (*(const int*)a - *(const int*)b);
}

int minDeletion(char* s, int k) {
    int freq[26] = {0};

    for (int i = 0; s[i] != '\0'; i++) {
        freq[s[i] - 'a']++;
    }
    
    // Collect non-zero frequencies
    int counts[26];
    int distinct = 0;
    for (int i = 0; i < 26; i++) {
        if (freq[i] > 0) {
            counts[distinct++] = freq[i];
        }
    }
    if (distinct <= k) {
        return 0;
    }
    
    // Sort frequencies in ascending order
    qsort(counts, distinct, sizeof(int), cmp);
    
    int deletions = 0;
    int to_remove = distinct - k;
    for (int i = 0; i < to_remove; i++) {
        deletions += counts[i];
    }
    
    return deletions;
}