document.getElementById('predictButton').addEventListener('click', function() {
    const newsText = document.getElementById('newsText').value;
    if (newsText.trim()) {
      chrome.runtime.sendMessage({ type: 'predict', text: newsText }, function(response) {
        document.getElementById('predictionResult').textContent = response.prediction;
      });
    }
  });
  