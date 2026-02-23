let socket;

function connect() {
    const token = document.getElementById("token").value;
    socket = new WebSocket(`ws://localhost:8000/ws/${token}`);

    socket.onmessage = function(event) {
        const li = document.createElement("li");
        li.innerText = event.data;
        document.getElementById("messages").appendChild(li);
    };
}

function sendMessage() {
    const receiver = document.getElementById("receiver").value;
    const message = document.getElementById("message").value;

    socket.send(JSON.stringify({
        receiver_id: parseInt(receiver),
        message: message
    }));
}
