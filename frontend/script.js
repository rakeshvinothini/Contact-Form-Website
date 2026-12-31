
const contactForm = document.getElementById("contactForm");
const responseMessage = document.getElementById("responseMessage");

contactForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const submitButton = contactForm.querySelector("button");

    const contactData = {
        name: document.getElementById("name").value.trim(),
        email: document.getElementById("email").value.trim(),
        phone: document.getElementById("phone").value.trim(),
        subject: document.getElementById("subject").value.trim(),
        message: document.getElementById("message").value.trim()
    };

    submitButton.disabled = true;
    submitButton.textContent = "Sending...";
    responseMessage.textContent = "";

    try {
        const response = await fetch(""https://contact-form-website.onrender.com/contact"", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(contactData)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Submission failed.");
        }

        if (result.success) {
            responseMessage.textContent =
                result.email_sent
                    ? "Message submitted successfully! Email notification sent."
                    : "Message saved, but email notification failed.";

            responseMessage.style.color =
                result.email_sent ? "green" : "orange";

            contactForm.reset();
        } else {
            throw new Error("Unable to submit your message.");
        }

    } catch (error) {
        responseMessage.textContent =
            "Error: " + error.message;

        responseMessage.style.color = "red";

        console.error("Contact form error:", error);

    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Send Message";
    }
});
