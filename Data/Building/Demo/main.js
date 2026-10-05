const status = document.querySelector("#status");
const modelPath = "../Example_1/Final_Deliverables/office_building_1.ifc";

async function start() {
  const THREE = await import("three");
  const { OrbitControls } = await import(
    "three/examples/jsm/controls/OrbitControls.js"
  );
  const { IFCLoader } = await import("web-ifc-three");

  // 创建场景
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0xeef1f5);

  // 创建相机
  const camera = new THREE.PerspectiveCamera(
    45,
    window.innerWidth / window.innerHeight,
    0.1,
    10000
  );
  camera.position.set(20, 20, 20);

  // 创建画布
  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  document.body.appendChild(renderer.domElement);

  // 鼠标控制
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;

  // 灯光
  scene.add(new THREE.HemisphereLight(0xffffff, 0x666666, 1.5));

  const light = new THREE.DirectionalLight(0xffffff, 1);
  light.position.set(30, 50, 20);
  scene.add(light);

  // 配置 IFC 解析器
  const loader = new IFCLoader();

  loader.ifcManager.ifcAPI.SetWasmPath(
    "https://cdn.jsdelivr.net/npm/web-ifc@0.0.41/",
    true
  );

  await loader.ifcManager.applyWebIfcConfig({
    COORDINATE_TO_ORIGIN: true
  });

  async function loadModel() {
    const url = new URL(modelPath, document.baseURI).href;
    status.textContent = "正在读取模型，大文件可能需要等待……";

    // 先显示提示，再开始解析
    await new Promise(resolve => setTimeout(resolve, 100));

    let model;

    try {
      model = await loader.loadAsync(url, event => {
        if (event.lengthComputable && event.total > 0) {
          const percent = Math.round(event.loaded / event.total * 100);
          status.textContent = percent < 100
            ? `正在读取模型：${percent}%`
            : "文件读取完成，正在解析模型……";
        }
      });

      const box = new THREE.Box3().setFromObject(model);
      if (box.isEmpty()) {
        throw new Error("文件中没有可显示的三维几何体");
      }

      scene.add(model);

      // 根据模型大小自动调整相机
      const center = box.getCenter(new THREE.Vector3());
      const sphere = box.getBoundingSphere(new THREE.Sphere());
      const radius = Math.max(sphere.radius, 1);

      const verticalHalfFov = THREE.MathUtils.degToRad(camera.fov / 2);
      const horizontalHalfFov = Math.atan(
        Math.tan(verticalHalfFov) * camera.aspect
      );
      const fitHalfFov = Math.min(verticalHalfFov, horizontalHalfFov);
      const distance = (radius / Math.sin(fitHalfFov)) * 1.2;

      const direction = new THREE.Vector3(1, 0.7, 1).normalize();
      camera.position.copy(center).addScaledVector(direction, distance);

      camera.near = Math.max(radius / 1000, 0.01);
      camera.far = distance + radius * 100;
      camera.updateProjectionMatrix();

      controls.target.copy(center);
      controls.update();

      status.textContent =
        "左键旋转 · 滚轮缩放 · 右键平移";
    } catch (error) {
      console.error(error);
      if (model) loader.ifcManager.close(model.modelID, scene);
      status.textContent =
        `加载失败：${error.message || error}。请刷新页面重试。`;
    }
  }

  // 持续绘制
  renderer.setAnimationLoop(() => {
    controls.update();
    renderer.render(scene, camera);
  });

  // 浏览器窗口变化时调整画布
  window.addEventListener("resize", () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
  });

  await loadModel();
}

start().catch(error => {
  console.error(error);
  status.textContent =
    `查看器初始化失败，请检查网络或 CDN 连接：${error.message || error}`;
});
