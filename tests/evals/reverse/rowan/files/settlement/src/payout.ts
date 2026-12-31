const GRADE_PERCENT: Record<string, number> = { A: 100, B: 80, C: 45 };

export function payout(weightKg: number, grade: string, centsPerKg: number, bonusPercent: number): number {
  const gradePercent = GRADE_PERCENT[grade];
  if (gradePercent === undefined) throw new Error(`Unknown grade ${grade}`);
  return Math.round((weightKg * centsPerKg * gradePercent * (100 + bonusPercent)) / 10_000);
}
