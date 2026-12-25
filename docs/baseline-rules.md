# How to read the public baseline

You are given extracts from official sources about one country's public health system. For each of the 15 areas, say
what the **standard adult** below gets from the public system, using only the text given. Do not use anything you
know that the text does not say.

**The standard adult** is 18 to 64, lives legally in the country, works and pays social insurance, and has an average
income. They have no medical card, no fee exemption, no disability and no long-term illness. For `maternity` only,
assume the same person is pregnant.

## Status
- `covered`: the text says the public system provides this care to people like the standard adult. Having to pay part
  of the price is still `covered`.
- `partial`: the standard adult gets only some of the care in the area, for example only certain dental treatments, or
  care abroad only in certain countries.
- `not_covered`: the text says the public system does not provide it to the standard adult. This includes care the text
  gives only to groups the standard adult is not in, and care it says such people must get privately.
- `not_stated`: the text does not settle it. A general promise of "all necessary care" does not settle an area. The area,
  or a service that clearly belongs to it, must be named.

## Charge (only for `covered` and `partial`)
- `free`: the text says the standard adult pays nothing for it when they use it the normal way, with a referral where
  the system asks for one.
- `charged`: the text says the standard adult pays something for it. Emergency care that is free only with a referral
  is `charged`, because people normally go without one.
- `not_stated`: the text does not say. Do not infer that care is free because no charge is mentioned.

## Areas
- `inpatient`: hospital stay, surgery with a stay
- `day_case`: day surgery, day hospital
- `outpatient_gp`: general practitioner, primary care doctor
- `outpatient_specialist`: hospital or specialist consultations
- `diagnostics`: tests, scans, x-rays
- `emergency`: hospital emergency department
- `maternity`: pregnancy care and birth
- `mental_health`: psychiatry, psychology
- `dental`: dentist
- `optical`: glasses, lenses, routine eye tests. Eye disease seen by a specialist is not optical.
- `therapies`: physiotherapy, rehabilitation, occupational and speech therapy
- `pharmacy`: prescription medicines outside hospital
- `oncology`: cancer care, named as such
- `overseas_emergency`: unplanned care while abroad
- `telemedicine`: remote consultations with a doctor or nurse. A phone line that only gives advice is not enough.

## Evidence
- Each quote is copied exactly from the text, in its own language, at most 25 words, with the source id and page
  printed above that text. Give the quote that decides the answer. For a charge, prefer the one with the amount.
- One to three quotes per answer.
