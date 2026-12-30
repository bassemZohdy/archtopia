# Release 7, tomorrow at 11:00

1. The pipeline replaces the four pods one by one. For about ten minutes old and new pods work side by side.
2. `new-checkout-share` is set to 5. Next week we raise it step by step.
3. If something goes wrong, we set the share to 0. If that is not enough, we deploy the image of release 6 again.
