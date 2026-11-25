const express = require("express");
const router = express.Router();
const { createCheckoutSession, verifyPayment, markBillPaid } = require("../controller/payment.controller");

router.post("/create-payment", createCheckoutSession);
router.post("/verify-payment", verifyPayment);
router.patch("/mark-paid/:billId", markBillPaid);

module.exports = router;