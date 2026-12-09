"use client";

import { useEffect, useRef, useState } from "react";
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

export function ExerciseViewer() {
  const hostRef = useRef<HTMLDivElement>(null);
  const [message, setMessage] = useState("Carregando modelo anatômico…");

  useEffect(() => {
    const host = hostRef.current;
    if (!host) return;
    let disposed = false;
    let frameId = 0;
    let mixer: THREE.AnimationMixer | null = null;
    let duration = 0;
    let progress = 0;
    let playing = true;
    let speed = 1;

    const scene = new THREE.Scene();
    scene.background = new THREE.Color("#101219");
    const camera = new THREE.PerspectiveCamera(36, 1, 0.05, 100);
    camera.position.set(3.2, 1.9, 4.1);
    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.75));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.1;
    host.appendChild(renderer.domElement);

    scene.add(new THREE.HemisphereLight(0xc5d4ff, 0x211914, 2.1));
    const key = new THREE.DirectionalLight(0xffe3c6, 3);
    key.position.set(-3, 5, 4);
    scene.add(key);
    const rim = new THREE.DirectionalLight(0xf07440, 1.8);
    rim.position.set(3, 3, -4);
    scene.add(rim);
    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.075;
    controls.minDistance = 1.6;
    controls.maxDistance = 7;
    controls.maxPolarAngle = Math.PI * 0.49;
    const clock = new THREE.Clock();

    const resize = () => {
      const width = host.clientWidth;
      const height = host.clientHeight;
      if (!width || !height) return;
      renderer.setSize(width, height, false);
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
    };
    const observer = new ResizeObserver(resize);
    observer.observe(host);
    resize();

    new GLTFLoader().load("/api/character/model", (gltf) => {
      if (disposed) return;
      const model = gltf.scene;
      scene.add(model);
      model.traverse((object) => {
        if (object instanceof THREE.Mesh) {
          object.castShadow = true;
          object.receiveShadow = true;
          if (Array.isArray(object.material)) object.material.forEach((material) => material.side = THREE.DoubleSide);
          else object.material.side = THREE.DoubleSide;
        }
      });
      const bounds = new THREE.Box3().setFromObject(model);
      const center = bounds.getCenter(new THREE.Vector3());
      const size = bounds.getSize(new THREE.Vector3());
      const radius = Math.max(size.x, size.y, size.z) * 0.66;
      controls.target.copy(center);
      camera.position.set(center.x + radius * 1.5, center.y + radius * 0.75, center.z + radius * 1.65);
      camera.near = Math.max(0.01, radius / 100);
      camera.far = radius * 20;
      camera.updateProjectionMatrix();
      controls.minDistance = radius * 0.8;
      controls.maxDistance = radius * 4;
      if (gltf.animations.length) {
        mixer = new THREE.AnimationMixer(model);
        gltf.animations.forEach((clip) => mixer?.clipAction(clip).play());
        duration = Math.max(...gltf.animations.map((clip) => clip.duration));
      }
      setMessage("Arraste para girar · pinça para aproximar");
    }, undefined, () => setMessage("A mídia 3D não carregou; as instruções continuam disponíveis."));

    const animate = () => {
      frameId = requestAnimationFrame(animate);
      const delta = Math.min(clock.getDelta(), 0.05);
      if (mixer && duration && playing) {
        progress = (progress + delta * speed / duration) % 1;
        mixer.setTime(progress * duration);
      }
      controls.update();
      renderer.render(scene, camera);
    };
    animate();

    const controlsRow = document.createElement("div");
    controlsRow.className = "viewer-controls";
    const playButton = document.createElement("button");
    playButton.type = "button";
    playButton.textContent = "Ⅱ Pausar";
    playButton.setAttribute("aria-label", "Pausar ou reproduzir animação");
    playButton.onclick = () => {
      playing = !playing;
      playButton.textContent = playing ? "Ⅱ Pausar" : "▶ Reproduzir";
    };
    const speedSelect = document.createElement("select");
    speedSelect.setAttribute("aria-label", "Velocidade da animação");
    [[0.5, "0,5×"], [1, "1×"], [1.5, "1,5×"], [2, "2×"]].forEach(([value, label]) => {
      const option = document.createElement("option");
      option.value = String(value);
      option.textContent = String(label);
      if (value === 1) option.selected = true;
      speedSelect.appendChild(option);
    });
    speedSelect.onchange = () => speed = Number(speedSelect.value);
    controlsRow.append(playButton, speedSelect);
    host.appendChild(controlsRow);

    return () => {
      disposed = true;
      cancelAnimationFrame(frameId);
      observer.disconnect();
      controls.dispose();
      renderer.dispose();
      renderer.domElement.remove();
      controlsRow.remove();
    };
  }, []);

  return <div className="viewer-wrap"><div ref={hostRef} className="exercise-viewer" aria-label="Modelo 3D do supino reto" /><p className="viewer-caption">{message} · animação visual em revisão biomecânica</p></div>;
}
