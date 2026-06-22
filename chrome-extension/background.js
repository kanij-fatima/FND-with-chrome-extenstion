chrome.runtime.onMessage.addListener(function(request, sender, sendResponse) {
    if (request.type === 'predict') {
      fetch('http://localhost:5000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ text: request.text })
      })
      .then(response => response.json())
      .then(data => {
        sendResponse({ prediction: data.prediction });
      })
      .catch(error => {
        sendResponse({ prediction: "Error in prediction." });
      });
      return true;  // Indicates that we will send a response asynchronously
    }
  });
  