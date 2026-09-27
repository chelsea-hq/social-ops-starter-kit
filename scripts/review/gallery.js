/* Shared review logic also runs under Node's built-in test runner. */
(function () {
  "use strict";
  const labels = { pending: "Needs review", approved: "Approved", revise: "Needs changes", rejected: "Rejected" };
  const types = { image: "Graphic", video: "Video", audio: "Audio", text: "Written content", document: "PDF" };

  function createReview(data, storage, warn = () => {}) {
    const decisions = new Map();
    let changed = 0;
    try {
      const raw = storage.getItem(data.storageKey);
      if (raw) {
        const saved = JSON.parse(raw);
        if (saved.version !== 2 || !Array.isArray(saved.decisions)) throw new Error("Invalid review data");
        const previous = new Map(saved.decisions.filter(item => item && typeof item.id === "string").map(item => [item.id, item]));
        for (const asset of data.assets) {
          const record = previous.get(asset.id);
          if (!record) continue;
          if (record.revision !== asset.revision) { changed++; continue; }
          if (!Object.hasOwn(labels, record.status)) continue;
          const valid = record.status !== "approved" || (!(data.issues.length || asset.issues.length) && (!asset.manualCopyCheck || record.copyChecked === true));
          decisions.set(asset.id, { status: valid ? record.status : "pending", note: typeof record.note === "string" ? record.note : "", copyChecked: record.copyChecked === true });
        }
      }
    } catch (_) {
      warn("Saved reviews could not be loaded. This batch starts with all assets needing review. Download your decisions before closing.");
    }
    function get(asset) { return decisions.get(asset.id) || { status: "pending", note: "", copyChecked: false }; }
    function receipt() {
      return { version: 2, exported_at: new Date().toISOString(), brand: data.brand, batch: data.batch,
        review_only: true, decisions: data.assets.map(asset => ({ id: asset.id, title: asset.title, platform: asset.platform,
          path: asset.path, revision: asset.revision, ...get(asset) })) };
    }
    function save() {
      try { storage.setItem(data.storageKey, JSON.stringify(receipt())); }
      catch (_) { warn("This browser cannot save your review. Keep this page open and download your decisions before leaving."); }
    }
    function set(asset, status, note, copyChecked) {
      if (!Object.hasOwn(labels, status)) return false;
      if (status === "approved" && (data.issues.length || asset.issues.length || (asset.manualCopyCheck && !copyChecked))) return false;
      decisions.set(asset.id, { status, note, copyChecked });
      save();
      return true;
    }
    function reset() { decisions.clear(); save(); }
    function summary() {
      const result = [`# ${data.batch}`, "", `Brand: ${data.brand}`, "Review receipt only. No publishing or scheduling authorized.", ""];
      for (const status of ["approved", "revise", "rejected", "pending"]) {
        result.push(`## ${labels[status]}`);
        const assets = data.assets.filter(asset => get(asset).status === status);
        if (!assets.length) result.push("None.");
        for (const asset of assets) {
          result.push(`- ${asset.title} (${asset.id})`, `  File: ${asset.path}`, `  Revision: ${asset.revision}`);
          if (asset.platform) result.push(`  Platform: ${asset.platform}`);
          if (get(asset).note) result.push(`  Feedback: ${get(asset).note.replace(/\n/g, "\n  ")}`);
        }
        result.push("");
      }
      return result.join("\n");
    }
    return { get, set, reset, receipt, summary, changed };
  }
  if (typeof module !== "undefined" && module.exports) module.exports = { createReview };
  if (typeof document === "undefined") return;

  const data = JSON.parse(document.getElementById("review-data").textContent);
  const $ = id => document.getElementById(id);
  const el = (tag, text, className) => {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  };
  const warn = text => { $("storage-warning").textContent = text; $("storage-warning").hidden = false; };
  // Access localStorage inside the proxy: some browsers throw on property access.
  const storage = { getItem: key => window.localStorage.getItem(key), setItem: (key, value) => window.localStorage.setItem(key, value) };
  const review = createReview(data, storage, warn);
  let active = null;
  let sequence = [];
  let exportReceipt = null;
  const mediaErrors = new Set();

  $("brand").textContent = data.brand;
  $("batch").textContent = data.batch;
  if (data.issues.length) {
    $("batch-warning").textContent = data.issues.join(" ") + " Fix the batch details and rebuild before approval.";
    $("batch-warning").hidden = false;
  }
  if (review.changed) warn(`${review.changed} changed asset(s) need a fresh review. Earlier decisions for those versions were cleared.`);
  function matches(asset) {
    const search = $("search").value.trim().toLowerCase();
    return (!search || [asset.title, asset.platform, asset.caption, asset.text].join(" ").toLowerCase().includes(search)) &&
      ($("status-filter").value === "all" || review.get(asset).status === $("status-filter").value) &&
      ($("type-filter").value === "all" || asset.type === $("type-filter").value);
  }
  function badge(status) {
    const node = el("span", labels[status], "badge"); node.dataset.status = status; return node;
  }
  function thumbnail(asset) {
    if (asset.type === "image") {
      const img = el("img"); img.src = asset.url; img.alt = ""; img.loading = "lazy";
      img.addEventListener("error", () => { img.replaceWith(el("span", "Preview unavailable. Open to review.", "file-thumbnail")); });
      return img;
    }
    if (asset.type === "text") {
      const box = el("div", undefined, "text-thumbnail"); box.append(el("p", asset.text.slice(0, 420))); return box;
    }
    const box = el("div", undefined, "file-thumbnail");
    box.append(el("strong", types[asset.type]), el("span", asset.type === "document" ? "Open the document to review" : "Open to play and review", "quiet"));
    return box;
  }
  function refreshGrid() {
    const visible = data.assets.filter(matches);
    const approved = data.assets.filter(asset => review.get(asset).status === "approved").length;
    const reviewed = data.assets.filter(asset => review.get(asset).status !== "pending").length;
    $("counts").textContent = `${reviewed} of ${data.assets.length} reviewed | ${approved} approved`;
    $("progress").max = Math.max(1, data.assets.length); $("progress").value = reviewed;
    $("result-count").textContent = `${visible.length} asset${visible.length === 1 ? "" : "s"} shown`;
    $("grid").replaceChildren();
    for (const asset of visible) {
      const card = el("article", undefined, "asset-card");
      const preview = el("button", undefined, "card-preview");
      preview.setAttribute("aria-label", `Preview ${asset.title}`); preview.append(thumbnail(asset));
      preview.addEventListener("click", () => openReview(asset, visible));
      const body = el("div", undefined, "card-body");
      const top = el("div", undefined, "card-top"); top.append(el("span", types[asset.type], "quiet"), badge(review.get(asset).status));
      body.append(top, el("h2", asset.title), el("p", asset.platform || "Platform not specified", "card-platform"));
      if (asset.issues.length) body.append(el("p", "Copy or file needs attention", "card-warning"));
      const open = el("button", "Review asset", "card-open"); open.dataset.asset = asset.id;
      open.addEventListener("click", () => openReview(asset, visible)); body.append(open);
      card.append(preview, body); $("grid").append(card);
    }
    $("empty").hidden = visible.length !== 0;
    $("empty-title").textContent = data.assets.length ? "No matching assets" : "Your review space is ready";
    $("empty-copy").textContent = data.assets.length ? "Try a different search or clear your filters." : "Ask your assistant to add your drafts and graphics to this batch, then rebuild the review page.";
    $("clear-filters").hidden = !data.assets.length;
    $("export").disabled = !data.assets.length; $("reset").disabled = !data.assets.length;
  }
  function stopMedia() { $("preview").querySelectorAll("video,audio").forEach(node => node.pause()); }
  function controls() {
    if (!active) return;
    const blocked = data.issues.length || active.issues.length || mediaErrors.has(active.id) || (active.manualCopyCheck && !$("copy-checked").checked);
    $("approve").disabled = Boolean(blocked);
    $("media-warning").hidden = !mediaErrors.has(active.id);
    $("review-status").textContent = labels[review.get(active).status];
    $("review-status").dataset.status = review.get(active).status;
    $("undo").disabled = review.get(active).status === "pending";
    $("previous").disabled = sequence.indexOf(active) === 0;
    $("next").disabled = sequence.indexOf(active) === sequence.length - 1;
  }
  function showAsset(asset) {
    stopMedia(); active = asset;
    const saved = review.get(asset);
    $("preview").replaceChildren();
    $("review-title").textContent = asset.title;
    $("review-platform").textContent = [types[asset.type], asset.platform].filter(Boolean).join(" / ");
    $("review-position").textContent = `Asset ${sequence.indexOf(asset) + 1} of ${sequence.length}`;
    $("review-context").textContent = asset.notes;
    $("caption").textContent = asset.caption; $("caption-section").hidden = !asset.caption;
    $("review-note").value = saved.note;
    $("copy-issues").replaceChildren(...asset.issues.map(issue => el("li", issue)));
    $("copy-warning").hidden = !asset.issues.length;
    $("visual-check").hidden = !asset.manualCopyCheck;
    $("copy-checked").checked = saved.copyChecked;
    $("original").hidden = !asset.canOpenOriginal;
    if (asset.canOpenOriginal) $("original").href = asset.url;
    else $("original").removeAttribute("href");
    $("decision-feedback").textContent = "";
    let preview;
    if (asset.type === "text") preview = el("pre", asset.text, "copy");
    else if (asset.type === "document") {
      preview = el("div", undefined, "pdf-preview");
      preview.append(el("h3", "Review the full PDF"), el("p", "Open the original document, then return here to leave feedback and decide."));
      const link = el("a", "Open PDF"); link.href = asset.url; link.target = "_blank"; link.rel = "noopener noreferrer"; preview.append(link);
    } else {
      preview = el(asset.type === "image" ? "img" : asset.type);
      if (asset.type === "image") preview.alt = asset.title;
      else { preview.controls = true; preview.preload = "metadata"; }
      preview.addEventListener("error", () => {
        mediaErrors.add(asset.id);
        // Do not leave an older approval visible after discovering a failed preview.
        if (review.get(asset).status === "approved") review.set(asset, "pending", review.get(asset).note, false);
        if (active === asset) { controls(); refreshGrid(); }
      });
      preview.src = asset.url;
    }
    $("preview").append(preview); controls();
  }
  function openReview(asset, visible) { sequence = [...visible]; showAsset(asset); $("review-dialog").showModal(); }
  $("close-review").addEventListener("click", () => $("review-dialog").close());
  $("review-dialog").addEventListener("close", () => {
    stopMedia();
    const button = [...document.querySelectorAll(".card-open")].find(node => node.dataset.asset === active?.id);
    (button || $("search")).focus();
  });
  $("previous").addEventListener("click", () => { showAsset(sequence[sequence.indexOf(active) - 1]); $("review-title").scrollIntoView({ block: "nearest" }); });
  $("next").addEventListener("click", () => { showAsset(sequence[sequence.indexOf(active) + 1]); $("review-title").scrollIntoView({ block: "nearest" }); });
  $("review-note").addEventListener("input", () => { review.set(active, review.get(active).status, $("review-note").value, $("copy-checked").checked); });
  $("copy-checked").addEventListener("change", () => {
    const status = review.get(active).status === "approved" && !$("copy-checked").checked ? "pending" : review.get(active).status;
    review.set(active, status, $("review-note").value, $("copy-checked").checked); controls(); refreshGrid();
  });
  document.querySelectorAll("[data-decision]").forEach(button => button.addEventListener("click", () => {
    if (button.dataset.decision === "approved" && mediaErrors.has(active.id)) return;
    if (review.set(active, button.dataset.decision, $("review-note").value, $("copy-checked").checked)) {
      $("decision-feedback").textContent = `${labels[button.dataset.decision]}. Use Next asset to continue.`;
      controls(); refreshGrid();
    }
  }));
  $("undo").addEventListener("click", () => { review.set(active, "pending", $("review-note").value, $("copy-checked").checked); controls(); refreshGrid(); $("decision-feedback").textContent = "Decision cleared."; });
  for (const id of ["search", "status-filter", "type-filter"]) $(id).addEventListener(id === "search" ? "input" : "change", refreshGrid);
  $("clear-filters").addEventListener("click", () => { $("search").value = ""; $("status-filter").value = "all"; $("type-filter").value = "all"; refreshGrid(); $("search").focus(); });
  $("reset").addEventListener("click", () => { if (window.confirm("Clear decisions and notes for this batch only?")) { review.reset(); refreshGrid(); } });
  $("export").addEventListener("click", () => {
    exportReceipt = review.receipt(); $("export-text").value = review.summary(); $("export-feedback").textContent = "";
    $("export-dialog").showModal();
  });
  $("close-export").addEventListener("click", () => $("export-dialog").close());
  function download(name, text, type) {
    const url = URL.createObjectURL(new Blob([text], { type }));
    const link = el("a"); link.href = url; link.download = name; document.body.append(link); link.click(); link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    $("export-feedback").textContent = "Download requested. Attach the saved file when you return to your assistant.";
  }
  $("download-json").addEventListener("click", () => download("approval-decisions.json", JSON.stringify(exportReceipt, null, 2) + "\n", "application/json"));
  $("download-md").addEventListener("click", () => download("approval-summary.md", $("export-text").value, "text/markdown"));
  $("copy-summary").addEventListener("click", async () => {
    try { await navigator.clipboard.writeText($("export-text").value); $("export-feedback").textContent = "Summary copied. Paste it back to your assistant."; }
    catch (_) { $("export-text").focus(); $("export-text").select(); $("export-feedback").textContent = "Automatic copy is unavailable. Copy the selected text or download the summary."; }
  });
  refreshGrid();
})();
