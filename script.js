async function loadTeams() {
    const teams = await fetch('/get_teams').then(r=>r.json());
    const tasks = await fetch('/get_tasks').then(r=>r.json());
    const projects = await fetch('/get_projects').then(r=>r.json());

    let html = '';
    let isTyping = false;
    for (let team in teams) {
        html += `<div class="team"><h2>${team}</h2>`;

        // PROJECT
        if(projects[team]){
            html += `<h3>📌 ${projects[team].title}</h3>`;
            html += `<p>🎯 ${projects[team].objective}</p>`;
        }

        // MEMBERS
        teams[team].forEach(user => {
            const key = `${team}-${user.name}`;

            html += `<div class="member">
                <h4>${user.name}</h4>

                <input placeholder="Add task"
                onkeydown="if(event.key==='Enter') addTask('${team}','${user.name}',this.value)">

                <ul>`;
            
            if(tasks[key]){
                tasks[key].forEach((t,i)=>{
                    html += `<li>
                        ${t.done 
                            ? '✅ ' + t.task + ' (Completed by ' + t.completed_by + ')' 
                            : `❌ ${t.task} 
                               <button onclick="completeTask('${key}',${i},'${user.name}')">
                                   Mark Done
                               </button>`
                        }
                    </li>`;
                });
            }

            html += `</ul></div>`;
        });

        html += `</div>`;
    }

    document.getElementById('output').innerHTML = html;
}
   // 🔥 ONLY THIS
async function completeTask(key,index,user){
    await fetch('/toggle_task',{
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body:JSON.stringify({key,index,user})
    });

    loadTeams();
}
async function completeProject(team) {
    console.log("Clicked complete for:", team);

    await fetch('/complete_project', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({team})
    });

    // 🔥 force refresh
    await loadTeams();
}
setTimeout(() => {
    document.querySelectorAll("button").forEach(btn => {
        if (btn.innerText.includes("Refresh")) {
            btn.remove();
        }
    });
}, 500);