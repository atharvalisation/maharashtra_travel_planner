// AI Recommendations & Animated Multi-Step Processing Loader
document.addEventListener('DOMContentLoaded', () => {
  const loaderContainer = document.getElementById('ai-loader-container');
  const resultsContainer = document.getElementById('ai-results-container');

  if (loaderContainer && resultsContainer) {
    const steps = [
      { id: 'step-1', text: 'Vectorizing user interest profile (11-D feature space)...' },
      { id: 'step-2', text: 'Computing cosine similarity across attraction matrices...' },
      { id: 'step-3', text: 'Balancing heuristic factors: Ratings, Popularity & Budget...' },
      { id: 'step-4', text: 'Synthesizing Explainable AI (XAI) recommendation rationales...' }
    ];

    let currentStep = 0;

    const interval = setInterval(() => {
      if (currentStep < steps.length) {
        const stepEl = document.getElementById(steps[currentStep].id);
        if (stepEl) {
          stepEl.classList.add('completed');
          stepEl.classList.remove('active');
          stepEl.innerHTML = `<span>✓</span> <span>${steps[currentStep].text}</span>`;
        }
        currentStep++;
        if (currentStep < steps.length) {
          const nextEl = document.getElementById(steps[currentStep].id);
          if (nextEl) nextEl.classList.add('active');
        }
      } else {
        clearInterval(interval);
        setTimeout(() => {
          loaderContainer.style.display = 'none';
          resultsContainer.style.display = 'block';
          resultsContainer.classList.add('animate-fade-in');
        }, 400);
      }
    }, 600);
  }
});
