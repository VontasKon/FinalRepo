const checkoutForm = document.getElementById("checkoutForm");
const cardName = document.getElementById("cardName");
const cardNumber = document.getElementById("cardNumber");
const cardCVV = document.getElementById("cardCVV");
const paymentError = document.getElementById("paymentError");


// Format the card number
cardNumber.addEventListener("input", function () {
    let number = cardNumber.value.replace(/\D/g, "");
    number = number.slice(0, 16);
    cardNumber.value = number.replace(
        /(.{4})/g, "$1 "
    ).trim();
});

// Restrict CVV to three digits
cardCVV.addEventListener("input", function () {
    cardCVV.value = cardCVV.value
        .replace(/\D/g, "")
        .slice(0, 3);
});

// Display validation errors
function showPaymentError(message) {
    paymentError.textContent = message;
    paymentError.classList.remove("d-none");
}

// Validate the simulated payment
checkoutForm.addEventListener("submit", function (event) {
    paymentError.classList.add("d-none");
    const name = cardName.value.trim();
    const number = cardNumber.value.replace(/\s/g, "");
    const cvv = cardCVV.value.trim();


    if (name.length < 2) {
        event.preventDefault();
        showPaymentError(
            "Please enter a valid cardholder name."
        );
        return;
    }


    if (!/^\d{16}$/.test(number)) {
        event.preventDefault();
        showPaymentError(
            "The card number must contain 16 digits."
        );
        return;
    }

    if (!/^\d{3}$/.test(cvv)) {
        event.preventDefault();
        showPaymentError(
            "The CVV must contain exactly 3 digits."
        );
        return;
    }
    // Clear card information before submission
    cardName.value = "";
    cardNumber.value = "";
    cardCVV.value = "";
});