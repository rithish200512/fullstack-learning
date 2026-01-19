function showMessage() {
    fetch('http://localhost:8000/students')
        .then(response => response.json())
        .then(data => {
            let msg = "Student List:\n";
            data.forEach(s => {
                msg += `${s.id} - ${s.name} - ${s.age}\n`;
            });
            alert(msg);
        })
        .catch(err => console.error(err));
}
