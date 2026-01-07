async function selectMood(mood) {
    const container = document.getElementById('playlist-container');
    const loading = document.getElementById('loading');
    const error = document.getElementById('error');

    loading.classList.remove('hidden');
    error.classList.add('hidden');
    container.classList.add('hidden');

    try {
        const response = await fetch('/api/suggest', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ mood: mood })
        });

        if (!response.ok) {
            throw new Error('Failed to fetch playlist');
        }

        const data = await response.json();
        displayPlaylist(data);
        loading.classList.add('hidden');
        container.classList.remove('hidden');

    } catch (err) {
        loading.classList.add('hidden');
        error.textContent = 'Error loading playlist. Please try again.';
        error.classList.remove('hidden');
    }
}

function displayPlaylist(data) {
    const title = document.getElementById('playlist-title');
    const songs = document.getElementById('playlist-songs');

    title.textContent = `${data.mood.toUpperCase()} Playlist (${data.count} songs)`;
    songs.innerHTML = '';

    data.playlist.forEach((song, index) => {
        const songDiv = document.createElement('div');
        songDiv.className = 'song-item';
        songDiv.innerHTML = `
            <div class="song-name">${index + 1}. ${song.song}</div>
            <div class="artist-name">by ${song.artist}</div>
        `;
        songs.appendChild(songDiv);
    });
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('Emotion-Based Music Suggestion app loaded!');
});
