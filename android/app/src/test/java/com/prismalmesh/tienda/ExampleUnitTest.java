package com.prismalmesh.tienda;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNotNull;

import org.junit.Test;

public class ExampleUnitTest {

    @Test
    public void mainActivityPackageMatchesAppId() {
        Package pkg = MainActivity.class.getPackage();
        assertNotNull(pkg);
        assertEquals("com.prismalmesh.tienda", pkg.getName());
    }
}
