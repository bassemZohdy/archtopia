package practice.privacy;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.time.Instant;
import org.springframework.stereotype.Component;

@Component
public class AuditTrail {

    private final AuditEntryRepository entries;
    private final ObjectMapper json;

    AuditTrail(AuditEntryRepository entries, ObjectMapper json) {
        this.entries = entries;
        this.json = json;
    }

    public void record(String action, String employee, Object before, Object after) {
        try {
            entries.save(new AuditEntry(Instant.now(), action, employee,
                    json.writeValueAsString(before), json.writeValueAsString(after)));
        } catch (JsonProcessingException e) {
            throw new IllegalStateException("Cannot write the audit entry for " + action, e);
        }
    }
}
