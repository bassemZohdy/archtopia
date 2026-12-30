package com.example.store.persistence;

import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import java.math.BigDecimal;

@Entity
public class PriceRow {

    @Id
    private String article;
    private BigDecimal amount;
    private BigDecimal discount;

    public String article() { return article; }
    public BigDecimal amount() { return amount; }
    public BigDecimal discount() { return discount; }
}
