import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const container = document.getElementById('canvas-container');

// Scene, Camera, Renderer
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x0f172a);
scene.fog = new THREE.FogExp2(0x0f172a, 0.012);

const camera = new THREE.PerspectiveCamera(
    45,
    window.innerWidth / window.innerHeight,
    0.1,
    200
);
camera.position.set(16, 11, 18);

const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.1;
container.appendChild(renderer.domElement);

// OrbitControls
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.dampingFactor = 0.06;
controls.maxPolarAngle = Math.PI / 2 - 0.04;
controls.minDistance = 8;
controls.maxDistance = 42;
controls.autoRotate = true;
controls.autoRotateSpeed = 0.6;
controls.target.set(0, 2, 0);

// Lighting
const hemiLight = new THREE.HemisphereLight(0xdbeafe, 0x1e293b, 0.8);
scene.add(hemiLight);

const dirLight = new THREE.DirectionalLight(0xfffbeb, 1.8);
dirLight.position.set(15, 22, 14);
dirLight.castShadow = true;
dirLight.shadow.mapSize.width = 2048;
dirLight.shadow.mapSize.height = 2048;
dirLight.shadow.camera.near = 1;
dirLight.shadow.camera.far = 60;
const d = 18;
dirLight.shadow.camera.left = -d;
dirLight.shadow.camera.right = d;
dirLight.shadow.camera.top = d;
dirLight.shadow.camera.bottom = -d;
dirLight.shadow.bias = -0.0005;
scene.add(dirLight);

// Ground & Environment
const groundGeo = new THREE.CylinderGeometry(28, 28, 0.6, 64);
const groundMat = new THREE.MeshStandardMaterial({
    color: 0x1e3a2f,
    roughness: 0.9,
    metalness: 0.05
});
const ground = new THREE.Mesh(groundGeo, groundMat);
ground.position.y = -0.3;
ground.receiveShadow = true;
scene.add(ground);

const gridHelper = new THREE.GridHelper(50, 50, 0x334155, 0x1e293b);
gridHelper.position.y = 0.01;
gridHelper.material.opacity = 0.35;
gridHelper.material.transparent = true;
scene.add(gridHelper);

// Dynamic House Group
const houseGroup = new THREE.Group();
scene.add(houseGroup);

// Trees Group
const envGroup = new THREE.Group();
scene.add(envGroup);

function createTree(x, z, scale = 1) {
    const tree = new THREE.Group();
    const trunk = new THREE.Mesh(
        new THREE.CylinderGeometry(0.15 * scale, 0.22 * scale, 1.4 * scale, 8),
        new THREE.MeshStandardMaterial({ color: 0x5c4033, roughness: 0.9 })
    );
    trunk.position.y = 0.7 * scale;
    trunk.castShadow = true;
    tree.add(trunk);

    const foliageMat = new THREE.MeshStandardMaterial({ color: 0x2d6a4f, roughness: 0.8 });
    const cone1 = new THREE.Mesh(new THREE.ConeGeometry(1.1 * scale, 2.2 * scale, 8), foliageMat);
    cone1.position.y = 2.1 * scale;
    cone1.castShadow = true;
    tree.add(cone1);

    const cone2 = new THREE.Mesh(new THREE.ConeGeometry(0.85 * scale, 1.8 * scale, 8), foliageMat);
    cone2.position.y = 3.1 * scale;
    cone2.castShadow = true;
    tree.add(cone2);

    tree.position.set(x, 0, z);
    return tree;
}

[
    [-9, -7, 1.1],
    [-11, 2, 0.9],
    [10, -8, 1.2],
    [11, 6, 0.85],
    [-7, 9, 1.0]
].forEach(([x, z, s]) => envGroup.add(createTree(x, z, s)));

let isNight = false;
let windowMat = new THREE.MeshStandardMaterial({
    color: 0x93c5fd,
    emissive: 0x1d4ed8,
    emissiveIntensity: 0.25,
    roughness: 0.15,
    metalness: 0.8
});

function clearGroup(group) {
    while (group.children.length > 0) {
        const obj = group.children[0];
        group.remove(obj);
        if (obj.geometry) obj.geometry.dispose();
        if (obj.material) {
            if (Array.isArray(obj.material)) obj.material.forEach(m => m.dispose());
            else obj.material.dispose();
        }
    }
}

function getParams() {
    return {
        OverallQual: Number(document.getElementById('OverallQual').value) || 7,
        GrLivArea: Number(document.getElementById('GrLivArea').value) || 1800,
        GarageCars: Number(document.getElementById('GarageCars').value) || 2,
        GarageArea: Number(document.getElementById('GarageArea').value) || 500,
        TotalBsmtSF: Number(document.getElementById('TotalBsmtSF').value) || 900,
        YearBuilt: Number(document.getElementById('YearBuilt').value) || 2005
    };
}

function rebuildHouse() {
    clearGroup(houseGroup);
    const p = getParams();

    // Normalize dimensions
    const areaFactor = THREE.MathUtils.clamp(p.GrLivArea / 1800, 0.6, 3.2);
    const houseW = 5.2 * Math.sqrt(areaFactor);
    const houseD = 4.4 * Math.sqrt(areaFactor);
    const hasSecondStory = p.GrLivArea >= 2000;
    const storyH = 2.6;
    const mainH = hasSecondStory ? storyH * 1.9 : storyH;

    // Basement height
    const bsmtH = p.TotalBsmtSF > 0 ? THREE.MathUtils.clamp((p.TotalBsmtSF / 1200) * 1.1, 0.4, 2.2) : 0.15;

    // Architectural style based on YearBuilt & OverallQual
    const isModern = p.YearBuilt >= 2000;
    const qualRatio = THREE.MathUtils.clamp((p.OverallQual - 1) / 9, 0, 1);

    const wallColor = isModern
        ? new THREE.Color(0xe2e8f0).lerp(new THREE.Color(0xf8fafc), qualRatio)
        : new THREE.Color(0xd6b49c).lerp(new THREE.Color(0xc27d58), qualRatio);

    const roofColor = isModern ? 0x1e293b : 0x5c2c24;
    const trimColor = isModern ? 0x334155 : 0xf1f5f9;

    const wallMat = new THREE.MeshStandardMaterial({
        color: wallColor,
        roughness: isModern ? 0.55 : 0.85,
        metalness: isModern ? 0.1 : 0.02
    });
    const roofMat = new THREE.MeshStandardMaterial({
        color: roofColor,
        roughness: 0.7,
        metalness: 0.15
    });
    const bsmtMat = new THREE.MeshStandardMaterial({
        color: 0x64748b,
        roughness: 0.9
    });
    const trimMat = new THREE.MeshStandardMaterial({
        color: trimColor,
        roughness: 0.5
    });

    // 1. Basement / Foundation
    const bsmtGeo = new THREE.BoxGeometry(houseW + 0.25, bsmtH, houseD + 0.25);
    const bsmtMesh = new THREE.Mesh(bsmtGeo, bsmtMat);
    bsmtMesh.position.set(0, bsmtH / 2, 0);
    bsmtMesh.castShadow = true;
    bsmtMesh.receiveShadow = true;
    houseGroup.add(bsmtMesh);

    // 2. Main House Body
    const bodyGeo = new THREE.BoxGeometry(houseW, mainH, houseD);
    const bodyMesh = new THREE.Mesh(bodyGeo, wallMat);
    bodyMesh.position.set(0, bsmtH + mainH / 2, 0);
    bodyMesh.castShadow = true;
    bodyMesh.receiveShadow = true;
    houseGroup.add(bodyMesh);

    // 3. Roof
    if (isModern && p.OverallQual >= 7) {
        // Sleek flat/overhang modern roof
        const roofGeo = new THREE.BoxGeometry(houseW + 0.8, 0.35, houseD + 0.8);
        const roofMesh = new THREE.Mesh(roofGeo, roofMat);
        roofMesh.position.set(0, bsmtH + mainH + 0.175, 0);
        roofMesh.castShadow = true;
        houseGroup.add(roofMesh);
    } else {
        // Pitched pyramid/hip roof
        const roofH = 1.8 + qualRatio * 0.6;
        const roofGeo = new THREE.ConeGeometry(Math.max(houseW, houseD) * 0.78, roofH, 4);
        const roofMesh = new THREE.Mesh(roofGeo, roofMat);
        roofMesh.rotation.y = Math.PI / 4;
        roofMesh.position.set(0, bsmtH + mainH + roofH / 2, 0);
        roofMesh.castShadow = true;
        houseGroup.add(roofMesh);
    }

    // 4. Front Door
    const doorGeo = new THREE.BoxGeometry(0.95, 1.95, 0.12);
    const doorMat = new THREE.MeshStandardMaterial({
        color: isModern ? 0x0f172a : 0x7c2d12,
        roughness: 0.4
    });
    const door = new THREE.Mesh(doorGeo, doorMat);
    door.position.set(0, bsmtH + 1.0, houseD / 2 + 0.04);
    houseGroup.add(door);

    // Front Porch Steps
    const stepsGeo = new THREE.BoxGeometry(1.6, bsmtH, 0.9);
    const steps = new THREE.Mesh(stepsGeo, bsmtMat);
    steps.position.set(0, bsmtH / 2, houseD / 2 + 0.45);
    steps.receiveShadow = true;
    houseGroup.add(steps);

    // 5. Windows (Ground & Second Story)
    const winW = 0.9 + qualRatio * 0.3;
    const winH = 1.1 + qualRatio * 0.25;
    const winGeo = new THREE.BoxGeometry(winW, winH, 0.1);

    const xOffsets = [-houseW * 0.3, houseW * 0.3];
    xOffsets.forEach(xOff => {
        const wFront = new THREE.Mesh(winGeo, windowMat);
        wFront.position.set(xOff, bsmtH + 1.4, houseD / 2 + 0.03);
        houseGroup.add(wFront);

        const wBack = new THREE.Mesh(winGeo, windowMat);
        wBack.position.set(xOff, bsmtH + 1.4, -houseD / 2 - 0.03);
        houseGroup.add(wBack);

        if (hasSecondStory) {
            const wFront2 = new THREE.Mesh(winGeo, windowMat);
            wFront2.position.set(xOff, bsmtH + storyH + 1.3, houseD / 2 + 0.03);
            houseGroup.add(wFront2);

            const wBack2 = new THREE.Mesh(winGeo, windowMat);
            wBack2.position.set(xOff, bsmtH + storyH + 1.3, -houseD / 2 - 0.03);
            houseGroup.add(wBack2);
        }
    });

    // 6. Attached Garage (based on GarageCars & GarageArea)
    if (p.GarageCars > 0 && p.GarageArea > 0) {
        const garageFactor = THREE.MathUtils.clamp(p.GarageArea / 500, 0.6, 2.8);
        const garW = 2.6 * Math.sqrt(garageFactor) + (p.GarageCars - 1) * 0.6;
        const garD = 3.2 * Math.sqrt(garageFactor);
        const garH = 2.3;

        const garGeo = new THREE.BoxGeometry(garW, garH, garD);
        const garMesh = new THREE.Mesh(garGeo, wallMat);
        const garX = houseW / 2 + garW / 2 - 0.1;
        const garZ = houseD / 2 - garD / 2;
        garMesh.position.set(garX, bsmtH * 0.4 + garH / 2, garZ);
        garMesh.castShadow = true;
        garMesh.receiveShadow = true;
        houseGroup.add(garMesh);

        // Garage Roof
        const garRoof = new THREE.Mesh(
            new THREE.BoxGeometry(garW + 0.3, 0.25, garD + 0.3),
            roofMat
        );
        garRoof.position.set(garX, bsmtH * 0.4 + garH + 0.125, garZ);
        garRoof.castShadow = true;
        houseGroup.add(garRoof);

        // Garage Bay Doors
        const bays = Math.min(Math.max(Math.round(p.GarageCars), 1), 6);
        const bayW = (garW - 0.5) / bays - 0.15;
        for (let i = 0; i < bays; i++) {
            const bayDoor = new THREE.Mesh(
                new THREE.BoxGeometry(bayW, 1.75, 0.1),
                trimMat
            );
            const offsetX = -garW / 2 + 0.35 + bayW / 2 + i * (bayW + 0.18);
            bayDoor.position.set(garX + offsetX, bsmtH * 0.4 + 0.9, garZ + garD / 2 + 0.04);
            houseGroup.add(bayDoor);
        }

        // Driveway
        const driveGeo = new THREE.BoxGeometry(garW + 0.4, 0.05, 5.5);
        const driveMat = new THREE.MeshStandardMaterial({ color: 0x475569, roughness: 0.95 });
        const drive = new THREE.Mesh(driveGeo, driveMat);
        drive.position.set(garX, 0.025, garZ + garD / 2 + 2.75);
        drive.receiveShadow = true;
        houseGroup.add(drive);
    }
}

// Initial build
rebuildHouse();

// Sync sliders & inputs
const fieldIds = ['OverallQual', 'GrLivArea', 'GarageCars', 'GarageArea', 'TotalBsmtSF', 'YearBuilt'];
fieldIds.forEach(id => {
    const numInput = document.getElementById(id);
    const rangeInput = document.getElementById(`${id}-range`);
    if (numInput && rangeInput) {
        numInput.addEventListener('input', () => {
            rangeInput.value = numInput.value;
            rebuildHouse();
        });
        rangeInput.addEventListener('input', () => {
            numInput.value = rangeInput.value;
            rebuildHouse();
        });
    }
});

// Form submission via /api/predict (no page reload)
const form = document.getElementById('predict-form');
const resultBox = document.getElementById('result-box');
const predictBtn = document.getElementById('predict-btn');
const historySection = document.getElementById('history-section');
const historyList = document.getElementById('history-list');

const PRESETS = {
    starter: { OverallQual: 5, GrLivArea: 1100, GarageCars: 1, GarageArea: 280, TotalBsmtSF: 600, YearBuilt: 1985 },
    family:  { OverallQual: 7, GrLivArea: 2200, GarageCars: 2, GarageArea: 520, TotalBsmtSF: 1100, YearBuilt: 2010 },
    villa:   { OverallQual: 10, GrLivArea: 4800, GarageCars: 4, GarageArea: 1200, TotalBsmtSF: 2400, YearBuilt: 2024 }
};

function addHistoryItem(params, priceText) {
    historySection.classList.remove('hidden');
    const li = document.createElement('li');
    const summary = `${params.GrLivArea} sf • Q${params.OverallQual} • ${params.YearBuilt}`;
    const shortPrice = priceText.replace('Estimated House Price ', '');
    li.innerHTML = `<span>${summary}</span><span class="price-tag">${shortPrice}</span>`;
    historyList.prepend(li);
    if (historyList.children.length > 5) {
        historyList.removeChild(historyList.lastChild);
    }
}

async function runPrediction() {
    predictBtn.disabled = true;
    predictBtn.textContent = 'Calculating...';
    const params = getParams();

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(params)
        });
        const data = await response.json();
        resultBox.textContent = data.prediction_text;
        resultBox.classList.remove('hidden');
        resultBox.classList.add('pulse');
        setTimeout(() => resultBox.classList.remove('pulse'), 500);
        addHistoryItem(params, data.prediction_text);
    } catch (err) {
        resultBox.textContent = 'Error predicting price. Please try again.';
        resultBox.classList.remove('hidden');
    } finally {
        predictBtn.disabled = false;
        predictBtn.textContent = 'Predict Price';
    }
}

document.querySelectorAll('.preset-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const preset = PRESETS[btn.dataset.preset];
        if (!preset) return;
        Object.entries(preset).forEach(([key, val]) => {
            const numInput = document.getElementById(key);
            const rangeInput = document.getElementById(`${key}-range`);
            if (numInput) numInput.value = val;
            if (rangeInput) rangeInput.value = val;
        });
        rebuildHouse();
        runPrediction();
    });
});

form.addEventListener('submit', (e) => {
    e.preventDefault();
    runPrediction();
});

// 3D Toolbar Controls
document.getElementById('toggle-rotate').addEventListener('click', (e) => {
    controls.autoRotate = !controls.autoRotate;
    e.currentTarget.classList.toggle('active', controls.autoRotate);
});

document.getElementById('reset-camera').addEventListener('click', () => {
    camera.position.set(16, 11, 18);
    controls.target.set(0, 2, 0);
    controls.update();
});

document.getElementById('toggle-theme').addEventListener('click', (e) => {
    isNight = !isNight;
    e.currentTarget.textContent = isNight ? '☀️ Day' : '🌙 Night';
    if (isNight) {
        scene.background.setHex(0x020617);
        scene.fog.color.setHex(0x020617);
        dirLight.intensity = 0.35;
        dirLight.color.setHex(0x93c5fd);
        hemiLight.intensity = 0.3;
        windowMat.emissive.setHex(0xfbbf24);
        windowMat.emissiveIntensity = 1.4;
    } else {
        scene.background.setHex(0x0f172a);
        scene.fog.color.setHex(0x0f172a);
        dirLight.intensity = 1.8;
        dirLight.color.setHex(0xfffbeb);
        hemiLight.intensity = 0.8;
        windowMat.emissive.setHex(0x1d4ed8);
        windowMat.emissiveIntensity = 0.25;
    }
});

// Resize Handler
window.addEventListener('resize', () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
});

// Animation Loop
function animate() {
    requestAnimationFrame(animate);
    controls.update();
    renderer.render(scene, camera);
}
animate();
