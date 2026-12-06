// Select the weather card and its elements
const weatherCard = document.querySelector("#weatherCard");
const temperature = document.querySelector("#temperature");
const description = document.querySelector("#weatherDescription");


// Retrieve the coordinates from the HTML
const latitude = weatherCard.dataset.latitude;
const longitude = weatherCard.dataset.longitude;


// Request current weather from Open-Meteo
fetch(`https://api.open-meteo.com/v1/forecast?latitude=${latitude}&longitude=${longitude}&current=temperature_2m,weather_code&timezone=auto`)

    .then(response => {

        if (!response.ok) {
            throw new Error("Weather request has failed!");
        }

        return response.json();

    })


    // Display the received weather information
    .then(data => {

        temperature.textContent = data.current.temperature_2m + "°C";

        const code = data.current.weather_code;

        if (code === 0) {
            description.textContent = "The sky is CLEAR! Perfect day to visit our shop";
        } else if (code === 1) {
            description.textContent ="Mostly clear, good day to visit our shop";
        } else if (code <= 3) {
            description.textContent = "Cloudy, an okay day to visit our shop";
        } else if (code <= 48) {
            description.textContent = "FOG...";
        } else if (code <= 67) {
            description.textContent = "Today you need an UMBRELLA to visit our shop!";
        } else if (code <= 77) {
            description.textContent = "Snow???";
        } else if (code <= 82) {
            description.textContent = "Rain showers";
        } else if (code === 85 || code === 86) {
            description.textContent = "Snow showers";
        } else if (code >= 95) {
            description.textContent = "Thunderstorms, please shop online instead!";
        } else {
            description.textContent = "Unknown weather conditions, for backup please look outside";
        }
    })

    .catch(error => {
        console.log("Weather error:", error);
        temperature.textContent = "Weather not available";
        description.textContent = "Could not load weather data.";
    });