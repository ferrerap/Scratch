# Codebook: dollar amounts in the US Code

Each packet shows one dollar amount in [[double brackets]] with surrounding text, inflation wording found elsewhere in the section, and amendment notes. Judge the bracketed amount only.

- in_scope: yes / no. "no" for: appropriations or spending authorisations; one-off or historical grants, claims, settlements, land or coin sales; amounts for past years only; an amount used only to round or as an arithmetic example; names or findings. Fees, fines, taxes, thresholds, limits, benefit rates, pay caps and continuing programme limits are "yes".
- type (one):
  penalty_fine: civil or criminal fine, statutory damages, penalty tax
  liability_or_bond_minimum: minimum insurance, bond, capital or financial cover a party must hold
  liability_cap: ceiling on what a party can be made to pay
  specific_tax_or_fee: tax or fee fixed in dollars (per unit, per filing, per year)
  tax_threshold: tax bracket, exemption, deduction, credit, contribution limit or phase-out amount
  benefit_or_wage: benefit rate, minimum wage, allowance, pay of ordinary beneficiaries or members of the public
  eligibility_limit: income or asset ceiling for getting a benefit or service
  coverage_threshold: size at which a rule, duty, report, offence grade or court jurisdiction starts to apply
  public_payment_limit: ceiling or floor on a government loan, grant, contract, project or official's pay
  other
- erosion_helps: suppose prices rise and the amount stays fixed. Who gains, relative to when it was set?
  payer: the private party that pays, is fined, is taxed, is insured or is regulated (its real burden falls)
  public: government or the people the rule protects or taxes others for (the private party's real burden rises, or more parties are caught)
  beneficiary_loses: a recipient of a benefit, wage, loan or eligibility loses value (use this for benefit_or_wage, eligibility_limit and most public_payment_limit)
  unclear
- indexed: yes_section (this amount is adjusted for inflation or wages under this section or a cross-reference stated in the packet) / yes_other_law (another law clearly adjusts it: most CIVIL monetary penalties outside title 26 and title 19 are raised yearly under the Federal Civil Penalties Inflation Adjustment Act; criminal fines are NOT) / rule_adjustable (an agency may change it at its discretion) / no. Inflation wording in the section may concern a different amount: check.
- year_set: four-digit year this amount was last set to its current value. Use the amendment notes that mention the amount; otherwise the year the relevant subsection was added or generally amended; otherwise the enactment year. If the notes shown do not settle it, give your best reading and set year_conf to low.
- year_conf: high / low
