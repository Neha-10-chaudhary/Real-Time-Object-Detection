class ObjectDetectorUI {
    constructor() {
        this.isDetecting = false;
        this.snapshotCount = 0;
        this.fps = 0;
        this.frameCount = 0;
        this.lastTime = Date.now();
        
        this.init();
    }
    
    init() {
        this.startFPSCounter();
        this.setupEventListeners();
    }
    
    startFPSCounter() {
        setInterval(() => {
            const now = Date.now();
            this.fps = Math.round((this.frameCount * 1000) / (now - this.lastTime));
            this.frameCount = 0;
            this.lastTime = now;
            
            document.getElementById('fpsCounter').textContent = `FPS: ${this.fps}`;
        }, 1000);
    }
    
    setupEventListeners() {
        // Count frames for FPS calculation
        const videoFeed = document.getElementById('videoFeed');
        videoFeed.addEventListener('load', () => {
            this.frameCount++;
        });
    }
    
    toggleDetection() {
        this.isDetecting = !this.isDetecting;
        const button = document.getElementById('toggleBtn');
        
        if (this.isDetecting) {
            button.textContent = 'Stop Detection';
            button.style.background = '#f44336';
        } else {
            button.textContent = 'Start Detection';
            button.style.background = '#4CAF50';
        }
    }
    
    takeSnapshot() {
        const videoFeed = document.getElementById('videoFeed');
        const canvas = document.createElement('canvas');
        const context = canvas.getContext('2d');
        
        canvas.width = videoFeed.videoWidth || videoFeed.width;
        canvas.height = videoFeed.videoHeight || videoFeed.height;
        
        context.drawImage(videoFeed, 0, 0, canvas.width, canvas.height);
        
        const snapshotUrl = canvas.toDataURL('image/jpeg');
        this.snapshotCount++;
        
        this.addSnapshotToGallery(snapshotUrl, `Snapshot ${this.snapshotCount}`);
    }
    
    addSnapshotToGallery(imageUrl, title) {
        const container = document.getElementById('snapshotsContainer');
        const snapshotDiv = document.createElement('div');
        snapshotDiv.className = 'snapshot';
        
        snapshotDiv.innerHTML = `
            <img src="${imageUrl}" alt="${title}">
            <div class="objects">${title}</div>
        `;
        
        container.appendChild(snapshotDiv);
    }
    
    updateObjectCount(count) {
        document.getElementById('objectCount').textContent = `Objects detected: ${count}`;
    }
}

// Global functions for HTML onclick events
const detectorUI = new ObjectDetectorUI();

function toggleDetection() {
    detectorUI.toggleDetection();
}

function takeSnapshot() {
    detectorUI.takeSnapshot();
}