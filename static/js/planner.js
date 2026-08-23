// Planner Form Interactive Dynamics
document.addEventListener('DOMContentLoaded', () => {
  // Interest tag chips multi-selection toggle
  const chips = document.querySelectorAll('.interest-chip');
  chips.forEach(chip => {
    chip.addEventListener('click', () => {
      chip.classList.toggle('selected');
      const checkbox = chip.querySelector('input[type="checkbox"]');
      if (checkbox) {
        checkbox.checked = !checkbox.checked;
      }
    });
  });

  // Demo Scenario Quick-Fill Preset Button
  const demoPresetBtn = document.getElementById('fill-demo-scenario');
  if (demoPresetBtn) {
    demoPresetBtn.addEventListener('click', (e) => {
      e.preventDefault();
      
      const destSelect = document.getElementById('destination_id');
      if (destSelect) destSelect.value = "2"; // Mahabaleshwar
      
      const numDays = document.getElementById('num_days');
      if (numDays) numDays.value = "3";
      
      const budget = document.getElementById('budget');
      if (budget) budget.value = "12000";
      
      const groupType = document.getElementById('travel_group_type');
      if (groupType) groupType.value = "Friends";
      
      const travelers = document.getElementById('num_travelers');
      if (travelers) travelers.value = "4";
      
      const pace = document.getElementById('pace');
      if (pace) pace.value = "Moderate";
      
      const hotelPref = document.getElementById('hotel_type_preference');
      if (hotelPref) hotelPref.value = "Mid-range";
      
      const title = document.getElementById('title');
      if (title) title.value = "Mahabaleshwar 3-Day Nature & Adventure Escape";

      // Select Nature, Adventure, Photography chips
      chips.forEach(chip => {
        const val = chip.getAttribute('data-value');
        const cb = chip.querySelector('input[type="checkbox"]');
        if (['nature', 'adventure', 'photography'].includes(val)) {
          chip.classList.add('selected');
          if (cb) cb.checked = true;
        } else {
          chip.classList.remove('selected');
          if (cb) cb.checked = false;
        }
      });
    });
  }
});
