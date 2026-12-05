
const contactForm = document.querySelector("#contactForm");

if (contactForm) {
    contactForm.addEventListener("submit", function(event) {
        //select the form fields

        const name = document.querySelector("#name");
        const email = document.querySelector("#email");
        const subject = document.querySelector("#subject");
        const message = document.querySelector("#message");


        //white spaces need to be removed

        name.value = name.value.trim();
        email.value = email.value.trim();
        subject.value = subject.value.trim();
        message.value = message.value.trim();


        //check for empty fields after remobval of whitespaces
        if (
            name.value === "" ||
            email.value === "" ||
            subject.value === "" ||
            message.value === ""
        ) {

            event.preventDefault();
            alert(
                "Please fill in all fields. Spaces alone are not accepted."
            );

            return;
        }

        // ceck the HTML validation

        if (!contactForm.checkValidity()) {
            event.preventDefault();
            contactForm.reportValidity();
            return;
        }

        //valid information is submitted finally
    });
}
