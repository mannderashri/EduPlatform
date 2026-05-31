// Authority tasks integration with Django API
document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('taskForm');
  const taskTableBody = document.querySelector('#taskTable tbody');

  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }

  async function fetchTasks() {
    try {
      const res = await fetch('/api/tasks/');
      const json = await res.json();
      const items = json.data || json;
      renderTasks(items || []);
    } catch (err) {
      console.error('Failed to fetch tasks', err);
      taskTableBody.innerHTML = '<tr><td colspan="5">Failed to load tasks.</td></tr>';
    }
  }

  function renderTasks(tasks) {
    taskTableBody.innerHTML = '';
    if (!tasks || tasks.length === 0) {
      taskTableBody.innerHTML = '<tr><td colspan="5">No tasks yet.</td></tr>';
      return;
    }
    tasks.forEach(t => {
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td>${t.title}</td>
        <td>${t.description}</td>
        <td>${t.assigned_to || t.assigned_to}</td>
        <td>${t.progress || t.progress_percentage || 0}</td>
        <td></td>
      `;
      taskTableBody.appendChild(tr);
    });
  }

  if (form) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const title = document.getElementById('taskTitle').value.trim();
      const desc = document.getElementById('taskDesc').value.trim();
      const assign = document.getElementById('taskAssign').value;
      const deadline = document.getElementById('taskDeadline').value.trim();

      if (!title) return alert('Please provide a title');
      if (!deadline) return alert('Please provide a deadline');

      const csrftoken = getCookie('csrftoken');
      const fd = new FormData();
      fd.append('title', title);
      fd.append('desc', desc);
      fd.append('type', 'Task');
      fd.append('assigned_to', assign);
      // send deadline as ISO string (include time)
      fd.append('deadline', new Date(deadline).toISOString());

      try {
        const res = await fetch('/api/tasks/create/', {
          method: 'POST',
          headers: { 'X-CSRFToken': csrftoken },
          body: fd,
          credentials: 'same-origin'
        });
        const data = await res.json();
        if (!res.ok) throw new Error(data.error || 'Failed');
        alert('Task added');
        form.reset();
        fetchTasks();
      } catch (err) {
        console.error(err);
        alert('Failed to add task');
      }
    });
  }

  fetchTasks();
});
