const Bill = require("../model/bill.model");

// MOCK: Create payment session (no real gateway)
const createCheckoutSession = async (req, res) => {
  try {
    const { billId, amount } = req.body;
    if (!billId || amount === undefined) {
      return res.status(400).json({ success: false, message: "billId and amount required" });
    }
    // Return a mock session - frontend will handle the UI
    return res.status(200).json({
      success: true,
      billId,
      amount,
      currency: "INR",
      mockSession: true,
    });
  } catch (error) {
    return res.status(500).json({ success: false, message: error.message });
  }
};

// MOCK: Verify & complete payment instantly
const verifyPayment = async (req, res) => {
  try {
    const { billId, cardNumber, amount } = req.body;

    // Simulate processing delay (already done on frontend)
    // Just mark bill as paid
    const bill = await Bill.findById(billId);
    if (!bill) return res.status(404).json({ success: false, message: "Bill not found" });

    bill.payment = {
      status: "paid",
      provider: "mock",
      paidAt: new Date(),
      transactionId: `MOCK_TXN_${Date.now()}`,
      amount,
    };
    await bill.save();

    return res.status(200).json({
      success: true,
      message: "Payment successful",
      transactionId: bill.payment.transactionId,
    });
  } catch (error) {
    return res.status(500).json({ success: false, message: error.message });
  }
};

// Mark bill paid (for success page)
const markBillPaid = async (req, res) => {
  try {
    const { billId } = req.params;
    const bill = await Bill.findById(billId);
    if (!bill) return res.status(404).json({ success: false, message: "Bill not found" });

    bill.payment = { status: "paid", provider: "mock", paidAt: new Date() };
    await bill.save();

    return res.status(200).json({ success: true, message: "Bill marked as paid" });
  } catch (error) {
    return res.status(500).json({ success: false, message: error.message });
  }
};

module.exports = { createCheckoutSession, verifyPayment, markBillPaid };