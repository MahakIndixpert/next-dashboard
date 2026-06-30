import "bootstrap/dist/css/bootstrap.min.css";

export const metadata = {
  title: "Secure Payment",
  description: "Pay securely with Razorpay",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <head>
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css" />
      </head>
      <body>{children}</body>
    </html>
  );
}
