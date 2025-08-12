# File System Indexing Project Plan

## Goal
Create a cross-OS solution to monitor the entire disk for file creations/edits using system events, index them into OpenSearch with minimal custom code, leveraging existing tools like FSCrawler and Docker.

## Why This Approach
- FSCrawler is a ready-made tool for crawling file systems, extracting content/metadata (via Tika), and indexing into Elasticsearch/OpenSearch.
- It supports watching for changes (--watch mode) using Java's WatchService (cross-OS: Linux, macOS, Windows).
- OpenSearch via official Docker image for easy setup.
- Minimal custom code: No new scripts; just configuration and setup instructions.
- Potential issues: Indexing entire disk may be resource-intensive; start with specific directories and expand.
- Cross-OS: Java-based FSCrawler runs anywhere with JVM; Docker for OpenSearch is portable.

## High-Level Steps (Split into Small PRs)
1. **PR1: Project Setup and Plan** - Initialize repo structure, add this plan.md (current).
2. **PR2: OpenSearch Setup** - Add docker-compose.yml for OpenSearch single-node cluster with security disabled for simplicity.
3. **PR3: FSCrawler Integration** - Add FSCrawler config files, installation script/instructions, and example job config to index a directory into OpenSearch.
4. **PR4: Watching Configuration** - Configure FSCrawler for --watch mode on a test directory; document how to extend to full disk (e.g., mount points like / or C:\).
5. **PR5: Testing and Docs** - Add README with setup/run instructions, testing steps, and notes on performance/security (e.g., exclude sensitive dirs).

## Detailed Implementation Notes
- **OpenSearch**: Use `opensearchproject/opensearch:2.x` Docker image. Expose port 9200. Set `discovery.type=single-node` and disable security plugin via env vars.
- **FSCrawler**: Download from https://github.com/dadoonet/fscrawler/releases. Configure `_settings.yaml` for OpenSearch URL, index name, and job specifics (e.g., fs.url="/path/to/index", fs.update_rate="5m" for polling fallback, but prefer watch).
- **Indexing All Files**: Set fs.url to root (e.g., "/" on Linux). Use includes/excludes to filter file types. For content extraction, FSCrawler uses Tika automatically.
- **System Events**: --watch uses native FS events where possible; falls back to polling.
- **Docker Integration**: Run OpenSearch in Docker; run FSCrawler on host for direct FS access (easier for entire disk). If containerizing FSCrawler, mount host dirs as volumes (e.g., -v /:/hostfs).
- **Dependencies**: Java 11+ for FSCrawler. No Python/venv needed unless extending later.
- **Improvements**: If FSCrawler lacks features, consider alternatives like Python's watchdog + opensearch-py, but only if necessary (more code).

## Risks/Alternatives
- Risk: Performance on full disk; mitigate by indexing incrementally and excluding temp/large dirs.
- Alternative: Custom Python script with watchdog (cross-OS lib) for watching + opensearch-py for indexing, but this adds code – avoid unless FSCrawler insufficient.
- Be critical: FSCrawler is mature but Java-heavy; if user prefers lightweight, switch to Python but that violates "least custom code".

Progress tracked here; update after each PR/commit. 