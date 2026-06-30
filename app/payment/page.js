"use client";

import "bootstrap/dist/css/bootstrap.min.css";

export default function PaymentPage() {
    return (
        <div className="payment-bg min-vh-100 d-flex align-items-center py-5">

            <div className="container">
                <div className="row justify-content-center">

                    <div className="col-lg-6 col-md-8 col-12">

                        {/* CARD */}
                        <div className="card border-0 rounded-5 shadow-lg payment-card">

                            {/* HEADER */}
                            <div className="card-header text-center text-white py-4 gradient-header">
                                <div className="badge bg-light text-dark mb-2 px-3 py-2 rounded-pill">
                                    <i className="bi bi-lock-fill me-1"></i> Secure Checkout
                                </div>

                                <h4 className="fw-bold mb-1">Complete Your Payment</h4>
                                <p className="small text-white-50 mb-0">
                                    Safe & encrypted payment gateway
                                </p>
                            </div>

                            {/* BODY */}
                            <div className="card-body p-4 p-md-5">

                                <form>

                                    <div className="mb-3">
                                        <label className="form-label fw-semibold">Full Name</label>
                                        <input className="form-control input-ui" placeholder="John Doe" />
                                    </div>

                                    <div className="mb-3">
                                        <label className="form-label fw-semibold">Email</label>
                                        <input className="form-control input-ui" placeholder="john@gmail.com" />
                                    </div>

                                    <div className="mb-3">
                                        <label className="form-label fw-semibold">Phone</label>
                                        <input className="form-control input-ui" placeholder="+91 98765 43210" />
                                    </div>

                                    <div className="mb-3">
                                        <label className="form-label fw-semibold">Address</label>
                                        <input className="form-control input-ui" placeholder="Enter full address" />
                                    </div>

                                    <div className="mb-3">
                                        <label className="form-label fw-semibold">Amount</label>
                                        <div className="input-group">
                                            <span className="input-group-text bg-light">₹</span>
                                            <input className="form-control input-ui" placeholder="0.00" />
                                        </div>
                                    </div>

                                    {/* SUMMARY CARD */}
                                    <div className="summary-box d-flex justify-content-between align-items-center mb-4">
                                        <span className="fw-semibold">Total Payable</span>
                                        <span className="fw-bold text-primary fs-5">₹0.00</span>
                                    </div>

                                    {/* BUTTON */}
                                    <button className="btn btn-gradient w-100 py-3 fw-bold rounded-pill">
                                        <i className="bi bi-credit-card me-2"></i>
                                        Pay Now Securely
                                    </button>

                                </form>

                                {/* FOOTER */}
                                <div className="text-center mt-4">

                                    <p className="small text-muted mb-2">
                                        <i className="bi bi-shield-check me-1 text-success"></i>
                                        100% Secure & Encrypted Payment
                                    </p>

                                    <div className="d-flex flex-wrap justify-content-center gap-2">
                                        <span className="badge soft-badge">SSL Secure</span>
                                        <span className="badge soft-badge">PCI Compliant</span>
                                        <span className="badge soft-badge">Trusted Platform</span>
                                    </div>

                                </div>

                            </div>
                        </div>

                    </div>

                </div>
            </div>

            <style jsx>{`
    .payment-bg {
        background: linear-gradient(135deg, #e0f2fe, #f3e8ff, #ecfeff);
        animation: bgMove 10s ease-in-out infinite alternate;
        background-size: 200% 200%;
    }

    @keyframes bgMove {
        0% { background-position: left top; }
        100% { background-position: right bottom; }
    }

    .payment-card {
        backdrop-filter: blur(12px);
        background: rgba(255,255,255,0.85);
        transition: all 0.4s ease;
        animation: fadeUp 0.8s ease-in-out;
    }

    .payment-card:hover {
        transform: translateY(-8px) scale(1.01);
        box-shadow: 0 25px 50px rgba(0,0,0,0.15);
    }

    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .gradient-header {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        position: relative;
        overflow: hidden;
    }

    /* moving shine effect */
    .gradient-header::after {
        content: "";
        position: absolute;
        top: 0;
        left: -100%;
        width: 50%;
        height: 100%;
        background: rgba(255,255,255,0.2);
        transform: skewX(-20deg);
        animation: shine 3s infinite;
    }

    @keyframes shine {
        0% { left: -100%; }
        100% { left: 200%; }
    }

    .input-ui {
        border-radius: 12px;
        padding: 12px;
        border: 1px solid #e5e7eb;
        transition: all 0.3s ease;
    }

    .input-ui:focus {
        border-color: #6366f1;
        box-shadow: 0 0 0 4px rgba(99,102,241,0.15);
        transform: scale(1.02);
    }

    .summary-box {
        background: #f8fafc;
        padding: 14px 18px;
        border-radius: 14px;
        border: 1px dashed #cbd5e1;
        animation: pulseBox 2s infinite;
    }

    @keyframes pulseBox {
        0% { box-shadow: 0 0 0 rgba(99,102,241,0.2); }
        50% { box-shadow: 0 0 15px rgba(99,102,241,0.2); }
        100% { box-shadow: 0 0 0 rgba(99,102,241,0.2); }
    }

    .btn-gradient {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        border: none;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }

    .btn-gradient:hover {
        transform: scale(1.03);
        box-shadow: 0 15px 30px rgba(99,102,241,0.3);
    }

    /* button shine animation */
    .btn-gradient::after {
        content: "";
        position: absolute;
        top: 0;
        left: -100%;
        width: 40%;
        height: 100%;
        background: rgba(255,255,255,0.3);
        transform: skewX(-20deg);
        transition: 0.5s;
    }

    .btn-gradient:hover::after {
        left: 200%;
    }

    .soft-badge {
        background: #f1f5f9;
        color: #334155;
        padding: 6px 10px;
        border-radius: 20px;
        font-size: 12px;
        transition: 0.3s;
    }

    .soft-badge:hover {
        transform: translateY(-2px);
        background: #e2e8f0;
    }
`}</style>
        </div>
    );
}