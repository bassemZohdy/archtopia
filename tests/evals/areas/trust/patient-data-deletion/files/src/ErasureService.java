package practice.privacy;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class ErasureService {

    private final PatientRepository patients;
    private final AppointmentRepository appointments;
    private final LetterRepository letters;
    private final AuditTrail audit;

    ErasureService(PatientRepository patients, AppointmentRepository appointments,
                   LetterRepository letters, AuditTrail audit) {
        this.patients = patients;
        this.appointments = appointments;
        this.letters = letters;
        this.audit = audit;
    }

    @Transactional
    public void erase(long patientId, String employee) {
        Patient patient = patients.findById(patientId).orElseThrow();
        letters.deleteByPatientId(patientId);
        appointments.deleteByPatientId(patientId);
        patients.delete(patient);
        audit.record("PATIENT_ERASED", employee, patient, null);
    }
}
