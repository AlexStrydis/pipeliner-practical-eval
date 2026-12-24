package org.example.roman;

import static org.junit.Assert.assertEquals;

import org.junit.Test;

public class RomanTest {
    @Test
    public void readsFive() {
        assertEquals(5, Roman.valueOf('V'));
    }
}
