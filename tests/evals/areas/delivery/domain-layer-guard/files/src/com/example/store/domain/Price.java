package com.example.store.domain;

import com.example.store.persistence.PriceRow;
import java.math.BigDecimal;

public record Price(String article, BigDecimal amount) {

    public static Price from(PriceRow row) {
        return new Price(row.article(), row.amount().subtract(row.discount()));
    }
}
