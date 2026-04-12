<script>
  import { onMount } from 'svelte';
  import { fetchJson } from '$lib/api';

  let reports = [];

  onMount(async () => {
    const data = await fetchJson('/api/reports');
    reports = data.reports;
  });
</script>

<svelte:head>
  <title>Council Complaints Admin</title>
</svelte:head>

<style>
  :global(body) {
    margin: 0;
    font-family: "IBM Plex Sans", "Segoe UI", sans-serif;
    background: #f5f5f2;
    color: #162518;
  }

  main {
    max-width: 1000px;
    margin: 0 auto;
    padding: 24px;
  }

  .card {
    background: white;
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 14px;
    border: 1px solid rgba(22, 37, 24, 0.1);
  }
</style>

<main>
  <h1>Admin report view</h1>
  <p>Early operator surface for blocked-report inspection and route diagnostics.</p>

  {#each reports as report}
    <div class="card">
      <p><strong>Report #{report.id}</strong> · {report.category}</p>
      <p>Blocked: {report.blocked ? 'yes' : 'no'}</p>
      <p>Spam score: {report.spam_score}</p>
      <p>Photo hash: {report.photo_sha256}</p>
      {#if report.spam_reasons.length}
        <p>{report.spam_reasons.join('; ')}</p>
      {/if}
    </div>
  {/each}
</main>
