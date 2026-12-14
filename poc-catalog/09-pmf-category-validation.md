# 09 — PMF action-category validation

Original file: `09_pmf_category_bit.py`

## Reported behavior
The article reports inconsistent interpretation of the action-category byte between the robust-frame check and handler dispatch.

## Code areas
Protected Management Frames validation and action-frame category dispatch.

## Evidence
The article reports hardware testing for selected categories. It does not claim every action handler was tested.

## Safe validation
Create parser unit tests for category values and ensure the exact same normalized category is used by both the protection decision and handler dispatch.

## Expected invariant
Unknown or reserved category encodings are rejected; no request handler receives a frame that failed robust-frame validation.
