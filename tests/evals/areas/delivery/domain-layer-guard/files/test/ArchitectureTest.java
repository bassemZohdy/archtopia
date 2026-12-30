import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.noClasses;

import com.tngtech.archunit.junit.AnalyzeClasses;
import com.tngtech.archunit.junit.ArchTest;
import com.tngtech.archunit.lang.ArchRule;

@AnalyzeClasses(packages = "com.example")
class ArchitectureTest {

    @ArchTest
    static final ArchRule DOMAIN_DOES_NOT_KNOW_PERSISTENCE = noClasses()
            .that().resideInAPackage("com.example.shop.domain..")
            .should().dependOnClassesThat().resideInAPackage("com.example.shop.persistence..")
            .allowEmptyShould(true)
            .because("ADR-004");
}
