package org.example.roman;

public final class Roman {
    private Roman() {
    }

    public static int valueOf(char numeral) {
        switch (numeral) {
            case 'I':
                return 1;
            case 'V':
                return 5;
            case 'X':
                return 10;
            default:
                throw new IllegalArgumentException("unknown numeral " + numeral);
        }
    }
}
