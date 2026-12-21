#include <stdbool.h>
#include <string.h>
#include <ctype.h>

static bool visited[41][41][2001];

bool dfs(char* s1, char* s2, int i, int j, int diff, int n1, int n2) {
    // Base case: both strings fully traversed
    if (i == n1 && j == n2) {
        return diff == 0;
    }

    // Offset diff by +1000 so index stays in [0, 2000]
    if (visited[i][j][diff + 1000]) {
        return false;
    }
    visited[i][j][diff + 1000] = true;

    // 1. If diff <= 0 and s1[i] is a digit, expand all possible numbers from s1
    if (diff <= 0 && i < n1 && isdigit(s1[i])) {
        int val = 0;
        for (int k = i; k < n1 && isdigit(s1[k]); k++) {
            val = val * 10 + (s1[k] - '0');
            if (dfs(s1, s2, k + 1, j, diff + val, n1, n2)) {
                return true;
            }
        }
        return false;
    }

    // 2. If diff >= 0 and s2[j] is a digit, expand all possible numbers from s2
    if (diff >= 0 && j < n2 && isdigit(s2[j])) {
        int val = 0;
        for (int k = j; k < n2 && isdigit(s2[k]); k++) {
            val = val * 10 + (s2[k] - '0');
            if (dfs(s1, s2, i, k + 1, diff - val, n1, n2)) {
                return true;
            }
        }
        return false;
    }

    // 3. Handle letter comparisons based on pending wildcard difference (diff)
    if (diff == 0) {
        if (i < n1 && j < n2 && s1[i] == s2[j]) {
            return dfs(s1, s2, i + 1, j + 1, 0, n1, n2);
        }
    } else if (diff > 0) {
        // s1 has more wildcards pending: consume one letter from s2
        if (j < n2) {
            return dfs(s1, s2, i, j + 1, diff - 1, n1, n2);
        }
    } else {
        // diff < 0: s2 has more wildcards pending: consume one letter from s1
        if (i < n1) {
            return dfs(s1, s2, i + 1, j, diff + 1, n1, n2);
        }
    }

    return false;
}

bool possiblyEquals(char* s1, char* s2) {
    int n1 = strlen(s1);
    int n2 = strlen(s2);
    memset(visited, 0, sizeof(visited));
    return dfs(s1, s2, 0, 0, 0, n1, n2);
}