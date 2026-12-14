# Order Management: Intake, Changes, and Exceptions

**Document type:** Public-source reference plus clearly marked sample workflow  
**Jurisdiction:** U.S. examples where CMS rules are mentioned; plan and state rules vary  
**Source review date:** 2026-12-07

> This assistant has no connection to a live order, claims, inventory, or payer system. This guide cannot confirm an order, coverage decision, authorization, shipment, or payment. The workflow below is a starting point for an organization to adapt and approve; it is not a legal deadline or a substitute for its SOP.

## 1. Sample order lifecycle

Use the organization’s order-management system as the source of truth. A useful lifecycle for adaptation is:

1. **Receive:** Capture the request in the approved system and acknowledge receipt without implying acceptance.
2. **Match:** Confirm the order reference, requested product/service, quantity, destination, and requestor authority using the organization’s approved identity and access procedure. Avoid collecting unnecessary health or identity details in chat.
3. **Validate:** Check completeness, product/catalogue match, prescription or authorization requirements where applicable, and any required documentation. Route clinical decisions to a licensed professional and coverage questions to the plan/benefits team.
4. **Hold or accept:** Record the actual status and reason. If required details, authorization, stock, or safety checks are missing, place the order in the approved exception queue; do not silently treat it as accepted.
5. **Fulfil:** Use approved inventory and fulfilment systems to allocate, pick, quality-check, and dispatch. Do not claim a live status unless it has been checked in the source system.
6. **Close:** Record delivery/collection evidence or the final disposition, communicate it through an approved channel, and retain records under the organization’s retention schedule.

Example status labels to customize: **received**, **needs information**, **under review**, **awaiting authorization**, **on hold**, **accepted**, **in fulfilment**, **shipped**, **delivered/collected**, **cancelled**, and **exception/escalated**. Define each status locally, including the permitted actor and the event that moves an order forward. These labels are examples, not standard regulatory terms.

## 2. Documentation and authorization

Keep the order record linked to its supporting documents and any payer decision in the approved system. Record the source and timestamp for a status change, who made it, outstanding items, customer communication, next owner, and next follow-up point. Use role-based access, retention, and secure transmission rules established by the organization.

CMS prior-authorization rules are program-specific. For example, CMS states that the response timeframes under its 2024 Interoperability and Prior Authorization rule apply to specified impacted payers and **medical items and services, excluding drugs**: generally up to seven calendar days for standard requests and 72 hours for expedited requests, subject to the applicable program and exceptions. These are payer decision timeframes, not a universal order-fulfilment or shipment promise. Check the current [CMS prior-authorization FAQ](https://www.cms.gov/initiatives/burden-reduction/overview/interoperability/frequently-asked-questions/improving-prior-authorization-processes), the relevant plan, and the specific program before giving a deadline.

When a coverage decision is unfavorable, preserve the notice and its appeal instructions. CMS describes separate appeal paths for Original Medicare and Medicare Advantage; commercial plans and other programs differ. See the [CMS Original Medicare appeals page](https://www.cms.gov/medicare/appeals-grievances/fee-for-service) and the [CMS Medicare Advantage appeals overview](https://www.cms.gov/medicare/appeals-grievances/managed-care-appeals-grievances/appeals-overview). Tell the customer how to reach the responsible plan/team; do not predict the appeal outcome.

## 3. Order changes, cancellations, and returns

Before changing an order, confirm the requester is allowed to make that change and check the exact order state. Apply only the organization’s approved cutoff, cancellation, return, substitution, and refund rules. Preserve the original request and change history. If the order is already packed, shipped, dispensed, or delivered, route it to the relevant fulfilment, pharmacy, or quality team rather than promising a reversal.

Do not recommend a therapeutic substitution. A change involving ingredient, strength, dosage form, route, prescription, or clinical suitability must go to an authorized pharmacist or prescriber. Suspected counterfeit, tampered, recalled, or otherwise suspect prescription products should follow the applicable pharmacy and drug-supply-chain process; FDA describes quarantine and investigation responsibilities for covered dispensers under DSCSA in its [pharmacist guidance](https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/pharmacists-utilize-dscsa-requirements-protect-your-patients).

## 4. Exception handling and customer updates

For an incomplete request, explain what approved information is missing and how to submit it securely. For inventory, authorization, identity, or documentation mismatch, put the case in the defined queue and name the next owner. For an urgent clinical concern, route to a clinician or emergency service; customer support should not triage symptoms beyond the organization’s approved script. For a suspected privacy incident or wrong-recipient delivery, invoke the applicable incident process promptly.

A clear update states: the latest verified status and timestamp; what is still pending; who owns the next action; what the customer should do, if anything; and when/how another update will be provided. Never invent a status or ETA.

## Public source links

- [CMS: Improving prior-authorization processes FAQ](https://www.cms.gov/initiatives/burden-reduction/overview/interoperability/frequently-asked-questions/improving-prior-authorization-processes)
- [CMS: Original Medicare appeals](https://www.cms.gov/medicare/appeals-grievances/fee-for-service)
- [CMS: Medicare Advantage appeals overview](https://www.cms.gov/medicare/appeals-grievances/managed-care-appeals-grievances/appeals-overview)
- [FDA: DSCSA guidance for pharmacists](https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/pharmacists-utilize-dscsa-requirements-protect-your-patients)
