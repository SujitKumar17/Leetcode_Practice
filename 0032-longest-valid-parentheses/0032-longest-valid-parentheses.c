int longestValidParentheses(char* s) {
    int n = strlen(s);
    int best = 0, open = 0, close = 0;

    /* Left to right */
    for (int i = 0; i < n; i++) {
        if (s[i] == '(') open++;
        else close++;

        if (open == close) {
            if (2 * close > best) best = 2 * close;
        } else if (close > open) {
            open = close = 0;
        }
    }

    /* Right to left */
    open = close = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (s[i] == '(') open++;
        else close++;

        if (open == close) {
            if (2 * open > best) best = 2 * open;
        } else if (open > close) {
            open = close = 0;
        }
    }

    return best;
}