const moduleNumber = 1;

async function request(path, method = "GET") {
    const response = await fetch(path, {
        method,
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        const message = await response.text();
        throw new Error(message || "GPIO 요청에 실패했습니다.");
    }

    return response.json();
}

function updateView(module) {
    document.getElementById("pin").textContent = module.pin;

    const statusElement = document.getElementById("status");
    statusElement.textContent = module.status ? "켜짐" : "꺼짐";
}

async function loadStatus() {
    try {
        const module = await request(`/gpio/${moduleNumber}`);
        updateView(module);
    } catch (error) {
        console.error(error);
        document.getElementById("status").textContent = "조회 실패";
    }
}

async function turnOn() {
    try {
        const module = await request(
            `/gpio/${moduleNumber}/on`,
            "POST",
        );
        updateView(module);
    } catch (error) {
        alert(error.message);
    }
}

async function turnOff() {
    try {
        const module = await request(
            `/gpio/${moduleNumber}/off`,
            "POST",
        );
        updateView(module);
    } catch (error) {
        alert(error.message);
    }
}

async function toggle() {
    try {
        const module = await request(
            `/gpio/${moduleNumber}/toggle`,
            "POST",
        );
        updateView(module);
    } catch (error) {
        alert(error.message);
    }
}

loadStatus();