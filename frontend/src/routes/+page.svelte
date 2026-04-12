<script>
  import { onMount } from 'svelte';
  import { fetchJson } from '$lib/api';

  const nowIso = new Date().toISOString();
  let playbook = null;
  let reports = [];
  let error = '';
  let result = null;
  let loading = false;
  let videoElement;
  let canvasElement;
  let stream = null;
  let previewDataUrl = '';

  let form = {
    category: 'fly-tipping',
    resident_name: '',
    resident_email: '',
    resident_address: '',
    incident_address: '',
    incident_latitude: 51.5406,
    incident_longitude: -0.1028,
    description: '',
    camera_source: 'camera_capture',
    photo_captured_at: nowIso,
    photo_data_url: '',
    location_match_meters: 30
  };

  async function startCamera() {
    error = '';
    try {
      stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: 'environment' },
        audio: false
      });
      videoElement.srcObject = stream;
    } catch (cameraError) {
      error = `Camera access failed: ${cameraError.message}`;
    }
  }

  function capturePhoto() {
    if (!videoElement || !canvasElement) {
      return;
    }

    const width = videoElement.videoWidth || 1280;
    const height = videoElement.videoHeight || 720;
    canvasElement.width = width;
    canvasElement.height = height;
    const ctx = canvasElement.getContext('2d');
    ctx.drawImage(videoElement, 0, 0, width, height);
    previewDataUrl = canvasElement.toDataURL('image/jpeg', 0.88);
    form.photo_data_url = previewDataUrl;
    form.photo_captured_at = new Date().toISOString();
  }

  async function useMyLocation() {
    if (!navigator.geolocation) {
      error = 'Geolocation is not available in this browser.';
      return;
    }

    navigator.geolocation.getCurrentPosition(
      ({ coords }) => {
        form.incident_latitude = Number(coords.latitude.toFixed(6));
        form.incident_longitude = Number(coords.longitude.toFixed(6));
      },
      (geoError) => {
        error = `Location lookup failed: ${geoError.message}`;
      }
    );
  }

  async function loadData() {
    playbook = await fetchJson('/api/councils/islington');
    const reportData = await fetchJson('/api/reports');
    reports = reportData.reports;
  }

  async function submit() {
    loading = true;
    error = '';
    result = null;

    try {
      result = await fetchJson('/api/reports', {
        method: 'POST',
        body: JSON.stringify(form)
      });
      await loadData();
    } catch (submissionError) {
      error = submissionError.message;
    } finally {
      loading = false;
    }
  }

  onMount(async () => {
    await loadData();
  });
</script>

<svelte:head>
  <title>Council Complaints</title>
  <meta
    name="description"
    content="Camera-first civic reporting for borough issues with hardcoded council playbooks."
  />
</svelte:head>

<style>
  :global(body) {
    margin: 0;
    font-family: "IBM Plex Sans", "Segoe UI", sans-serif;
    background:
      radial-gradient(circle at top left, rgba(255, 211, 88, 0.45), transparent 28%),
      linear-gradient(180deg, #f5f1e8 0%, #fffef8 48%, #eef4f2 100%);
    color: #132319;
  }

  .shell {
    max-width: 1120px;
    margin: 0 auto;
    padding: 24px;
  }

  .hero {
    display: grid;
    gap: 16px;
    padding: 28px;
    background: rgba(255, 255, 255, 0.82);
    border: 1px solid rgba(19, 35, 25, 0.12);
    border-radius: 24px;
    box-shadow: 0 20px 60px rgba(19, 35, 25, 0.08);
  }

  h1, h2, h3 {
    margin: 0;
    font-family: "Space Grotesk", "IBM Plex Sans", sans-serif;
  }

  .grid {
    display: grid;
    grid-template-columns: 1.3fr 1fr;
    gap: 20px;
    margin-top: 20px;
  }

  .panel {
    padding: 24px;
    background: rgba(255, 255, 255, 0.82);
    border-radius: 22px;
    border: 1px solid rgba(19, 35, 25, 0.1);
  }

  .field {
    display: grid;
    gap: 6px;
    margin-bottom: 14px;
  }

  video, canvas, img.preview {
    width: 100%;
    border-radius: 18px;
    background: #0e1711;
  }

  .camera-actions {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 14px;
  }

  label {
    font-size: 0.92rem;
    font-weight: 700;
  }

  input, textarea, select, button {
    font: inherit;
    padding: 12px 14px;
    border-radius: 14px;
    border: 1px solid rgba(19, 35, 25, 0.16);
  }

  textarea {
    min-height: 110px;
    resize: vertical;
  }

  button {
    background: #132319;
    color: white;
    font-weight: 700;
    cursor: pointer;
  }

  .pill {
    display: inline-flex;
    gap: 8px;
    align-items: center;
    padding: 8px 12px;
    border-radius: 999px;
    background: #e6efe8;
    font-size: 0.88rem;
    margin-right: 8px;
  }

  .danger {
    color: #7b1c1c;
  }

  .route {
    padding: 14px;
    border-radius: 16px;
    background: #f6f9f7;
    border: 1px solid rgba(19, 35, 25, 0.08);
    margin-top: 12px;
  }

  .report {
    padding: 14px;
    border-radius: 16px;
    background: #f9faf7;
    border: 1px solid rgba(19, 35, 25, 0.08);
    margin-top: 12px;
  }

  @media (max-width: 900px) {
    .grid {
      grid-template-columns: 1fr;
    }
  }
</style>

<div class="shell">
  <section class="hero">
    <div>
      <div class="pill">Islington pilot</div>
      <div class="pill">Camera-only evidence</div>
      <div class="pill">Private by default</div>
    </div>
    <h1>Civic reporting without borough bureaucracy</h1>
    <p>
      The app starts from a captured photo, picks the correct council route, blocks low-trust
      submissions, and keeps the route logic hardcoded per borough so the process stays legible.
    </p>
  </section>

  <div class="grid">
    <section class="panel">
      <h2>Quick report draft</h2>
      <p>Current demo flow enforces <strong>camera_capture</strong> and runs the first Islington spam checks.</p>

      <div class="field">
        <label for="category">Issue category</label>
        <select id="category" bind:value={form.category}>
          <option value="fly-tipping">Fly-tipping</option>
          <option value="street-cleaning">Street cleaning</option>
          <option value="roads-and-pavements">Roads and pavements</option>
          <option value="street-lights">Street lights</option>
        </select>
      </div>

      <div class="field">
        <label for="resident_name">Resident name</label>
        <input id="resident_name" bind:value={form.resident_name} />
      </div>

      <div class="field">
        <label for="resident_email">Resident email</label>
        <input id="resident_email" bind:value={form.resident_email} />
      </div>

      <div class="field">
        <label for="resident_address">Resident address</label>
        <input id="resident_address" bind:value={form.resident_address} />
      </div>

      <div class="field">
        <label for="incident_address">Incident address</label>
        <input id="incident_address" bind:value={form.incident_address} />
      </div>

      <div class="field">
        <label for="distance">Camera to pin distance in metres</label>
        <input id="distance" type="number" bind:value={form.location_match_meters} />
      </div>

      <div class="field">
        <label for="description">Description</label>
        <textarea id="description" bind:value={form.description}></textarea>
      </div>

      <div class="field">
        <label for="camera-preview">Camera capture</label>
        <video id="camera-preview" bind:this={videoElement} autoplay playsinline muted></video>
        <canvas bind:this={canvasElement} style="display: none;"></canvas>
        <div class="camera-actions">
          <button type="button" on:click={startCamera}>Open camera</button>
          <button type="button" on:click={capturePhoto}>Capture frame</button>
          <button type="button" on:click={useMyLocation}>Use current location</button>
        </div>
        {#if previewDataUrl}
          <img class="preview" src={previewDataUrl} alt="Captured report evidence" />
        {/if}
      </div>

      <button on:click={submit} disabled={loading}>
        {#if loading}Submitting...{:else}Run Islington routing and spam checks{/if}
      </button>

      {#if error}
        <p class="danger">{error}</p>
      {/if}

      {#if result}
        <div class="route">
          <h3>Submission result</h3>
          <p><strong>Status:</strong> {result.status}</p>
          <p><strong>Spam score:</strong> {result.spam_assessment.score}</p>
          {#if result.spam_assessment.reasons.length}
            <p><strong>Reasons:</strong> {result.spam_assessment.reasons.join('; ')}</p>
          {/if}
          <p><strong>Primary route:</strong> {result.route_summary.primary_route.name}</p>
        </div>
      {/if}
    </section>

    <section class="panel">
      <h2>Islington playbook</h2>
      {#if playbook}
        <p>{playbook.summary}</p>
        {#each playbook.categories as category}
          <div class="route">
            <h3>{category.label}</h3>
            {#each category.routes as route}
              <p><strong>{route.name}</strong> · {route.channel}</p>
              <p>{route.notes}</p>
              <p><strong>SLA:</strong> {route.sla}</p>
            {/each}
          </div>
        {/each}
      {/if}
    </section>
  </div>

  <section class="panel" style="margin-top: 20px;">
    <h2>Recent reports</h2>
    {#if reports.length === 0}
      <p>No reports yet.</p>
    {:else}
      {#each reports as report}
        <div class="report">
          <p><strong>#{report.id}</strong> · {report.category} · {report.blocked ? 'blocked' : 'accepted'}</p>
          <p>Spam score: {report.spam_score}</p>
          {#if report.spam_reasons.length}
            <p>{report.spam_reasons.join('; ')}</p>
          {/if}
        </div>
      {/each}
    {/if}
  </section>
</div>
