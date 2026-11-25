import { useBill } from "@/context/billContext";
import React, { useState } from "react";

const baseUrl = import.meta.env.VITE_SERVER_URL;

const Bill_section = () => {
  const { formData, billData, finished, exportBill } = useBill();
  const [showPayModal, setShowPayModal] = useState(false);
  const [payStep, setPayStep] = useState("form"); // "form" | "processing" | "success"
  const [card, setCard] = useState({ number: "", expiry: "", cvv: "", name: "" });

  const customer_name  = billData?.customer_name  || formData.customer_name  || "---";
  const customer_phone = billData?.customer_phone || formData.customer_phone || "---";
  const customer_email = billData?.customer_email || formData.customer_email || "---";
  const customer_address = billData?.customer_address || formData.customer_address || "---";
  const products = billData?.products || [];

  const formatCard = (val) =>
    val.replace(/\D/g, "").slice(0, 16).replace(/(.{4})/g, "$1 ").trim();
  const formatExpiry = (val) =>
    val.replace(/\D/g, "").slice(0, 4).replace(/(.{2})/, "$1/");

  const handlePay = async () => {
    if (!card.number || !card.expiry || !card.cvv || !card.name) {
      alert("Please fill all card details!"); return;
    }
    setPayStep("processing");

    // Simulate processing delay
    await new Promise((r) => setTimeout(r, 2500));

    try {
      // 1. Create payment session
      const res = await fetch(`${baseUrl}/api/payment/create-payment`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        credentials: "include",
        body: JSON.stringify({ billId: billData._id, amount: billData.total_amount || 0 }),
      });
      const data = await res.json();
      if (!data.success) throw new Error("Session failed");

      // 2. Verify / mark paid
      const vRes = await fetch(`${baseUrl}/api/payment/verify-payment`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        credentials: "include",
        body: JSON.stringify({ billId: billData._id, amount: billData.total_amount }),
      });
      const vData = await vRes.json();
      if (!vData.success) throw new Error("Verification failed");

      setPayStep("success");

      // 3. Auto-download PDF after 1.5s
      setTimeout(async () => {
        await exportBill(billData._id);
        setShowPayModal(false);
        setPayStep("form");
        setCard({ number: "", expiry: "", cvv: "", name: "" });
      }, 1500);
    } catch (err) {
      alert("Payment failed: " + err.message);
      setPayStep("form");
    }
  };

  return (
    <>
      {/* ───── BILL SUMMARY CARD ───── */}
      <div className="w-full max-w-xl mx-auto p-5 rounded-xl shadow-lg border border-white/10 bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white backdrop-blur-md">
        <h2 className="text-2xl font-bold tracking-wide mb-4 bg-gradient-to-r from-orange-400 to-yellow-400 bg-clip-text text-transparent">
          Bill Summary
        </h2>

        <div className="space-y-2 text-slate-300 text-sm">
          <p>Customer Name: <span className="font-semibold text-white">{customer_name}</span></p>
          <p>Phone: <span className="font-semibold text-white">{customer_phone}</span></p>
          <p>Email: <span className="font-semibold text-white">{customer_email}</span></p>
          <p>Address: <span className="font-semibold text-white">{customer_address}</span></p>
        </div>

        <div className="border-t border-white/10 pt-4 mt-4">
          <p className="text-lg font-semibold mb-2">Items:</p>
          {products.length === 0 ? (
            <p className="text-slate-400">No items added yet...</p>
          ) : (
            <div className="space-y-2">
              {products.map((item) => (
                <div key={item._id} className="flex justify-between text-sm border-b border-white/10 pb-1">
                  <span>{item.product_name} × {item.quantity}</span>
                  <span className="font-semibold text-white">₹{item.subtotal}</span>
                </div>
              ))}
              <div className="flex justify-between pt-3 text-lg font-bold">
                <span>Total</span>
                <span className="text-orange-400">₹{billData?.total_amount || 0}</span>
              </div>
            </div>
          )}
        </div>

        <div className="mt-6 flex justify-end">
          <button
            disabled={!finished}
            onClick={() => setShowPayModal(true)}
            className="px-6 py-2 rounded-lg bg-gradient-to-r from-green-500 to-emerald-600 hover:from-green-600 hover:to-emerald-700 disabled:opacity-40 disabled:cursor-not-allowed transition-all text-white font-semibold shadow-lg"
          >
            💳 Pay Now  ₹{billData?.total_amount || 0}
          </button>
        </div>
      </div>

      {/* ───── MOCK PAYMENT MODAL ───── */}
      {showPayModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 backdrop-blur-sm">
          <div className="w-full max-w-sm mx-4 rounded-2xl shadow-2xl overflow-hidden">

            {/* Card visual */}
            <div className="bg-gradient-to-br from-indigo-600 via-purple-600 to-pink-600 p-6 text-white">
              <div className="flex justify-between items-start mb-6">
                <div>
                  <p className="text-xs opacity-70">AutoBill Payment</p>
                  <p className="text-lg font-bold">₹{billData?.total_amount || 0}</p>
                </div>
                <div className="text-right">
                  <div className="w-10 h-6 bg-yellow-400 rounded-sm opacity-90" />
                </div>
              </div>
              <p className="text-xl tracking-widest font-mono mb-4">
                {card.number || "•••• •••• •••• ••••"}
              </p>
              <div className="flex justify-between text-sm">
                <span>{card.name || "CARD HOLDER"}</span>
                <span>{card.expiry || "MM/YY"}</span>
              </div>
            </div>

            {/* Form / Processing / Success */}
            <div className="bg-slate-900 p-6">
              {payStep === "form" && (
                <>
                  <h3 className="text-white font-bold text-lg mb-4">Enter Card Details</h3>
                  <div className="space-y-3">
                    <input
                      type="text"
                      placeholder="Card Number"
                      value={card.number}
                      onChange={(e) => setCard({ ...card, number: formatCard(e.target.value) })}
                      className="w-full bg-slate-800 text-white border border-white/10 rounded-lg px-3 py-2 text-sm placeholder:text-slate-500 focus:outline-none focus:border-purple-500"
                    />
                    <input
                      type="text"
                      placeholder="Card Holder Name"
                      value={card.name}
                      onChange={(e) => setCard({ ...card, name: e.target.value.toUpperCase() })}
                      className="w-full bg-slate-800 text-white border border-white/10 rounded-lg px-3 py-2 text-sm placeholder:text-slate-500 focus:outline-none focus:border-purple-500"
                    />
                    <div className="flex gap-3">
                      <input
                        type="text"
                        placeholder="MM/YY"
                        value={card.expiry}
                        onChange={(e) => setCard({ ...card, expiry: formatExpiry(e.target.value) })}
                        className="w-1/2 bg-slate-800 text-white border border-white/10 rounded-lg px-3 py-2 text-sm placeholder:text-slate-500 focus:outline-none focus:border-purple-500"
                      />
                      <input
                        type="password"
                        placeholder="CVV"
                        maxLength={3}
                        value={card.cvv}
                        onChange={(e) => setCard({ ...card, cvv: e.target.value.replace(/\D/g, "").slice(0, 3) })}
                        className="w-1/2 bg-slate-800 text-white border border-white/10 rounded-lg px-3 py-2 text-sm placeholder:text-slate-500 focus:outline-none focus:border-purple-500"
                      />
                    </div>
                  </div>
                  <div className="flex gap-3 mt-5">
                    <button
                      onClick={() => setShowPayModal(false)}
                      className="flex-1 py-2 rounded-lg border border-white/20 text-slate-400 hover:text-white hover:border-white/40 transition text-sm"
                    >
                      Cancel
                    </button>
                    <button
                      onClick={handlePay}
                      className="flex-1 py-2 rounded-lg bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-bold transition text-sm"
                    >
                      Pay ₹{billData?.total_amount || 0}
                    </button>
                  </div>
                </>
              )}

              {payStep === "processing" && (
                <div className="flex flex-col items-center py-6 gap-4">
                  <div className="w-14 h-14 border-4 border-purple-500 border-t-transparent rounded-full animate-spin" />
                  <p className="text-white font-semibold">Processing Payment...</p>
                  <p className="text-slate-400 text-sm">Please wait, do not close</p>
                </div>
              )}

              {payStep === "success" && (
                <div className="flex flex-col items-center py-6 gap-3">
                  <div className="w-16 h-16 rounded-full bg-green-500/20 flex items-center justify-center">
                    <span className="text-4xl">✅</span>
                  </div>
                  <p className="text-green-400 font-bold text-xl">Payment Successful!</p>
                  <p className="text-slate-400 text-sm">Downloading your bill PDF...</p>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </>
  );
};

export default Bill_section;
