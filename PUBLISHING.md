# Publishing to GitHub Pages

Follow these steps to publish your project on GitHub Pages:

1. **Create a public repository:** Log in to GitHub, click the **+** icon in the top-right corner, and choose **New repository**. Give it a name (for example, `warehouse-shipment-summary`), set it to **Public**, and click **Create repository**.
2. **Upload the five files at the top level:** Click **uploading an existing file** (or **Add file** > **Upload files**). Drag and drop `index.html`, `shipment_summary.py`, `orders.csv`, `README.md`, and `PUBLISHING.md` directly into the main repository folder (do not put them inside a subfolder), then click **Commit changes**.
3. **Open Settings:** In your repository, click the **Settings** tab near the top right.
4. **Open Pages:** In the left sidebar, scroll down to the *Code and automation* section and click **Pages**.
5. **Configure the branch:** Under *Build and deployment*, set **Source** to **Deploy from a branch**. Under **Branch**, select **main** and choose **/ (root)** for the folder, then click **Save**.
6. **Open the link:** Wait 1–2 minutes and refresh the Pages settings screen. A banner will appear at the top with your live site URL—click **Visit site** to open it.

## Troubleshooting

- **Missing file error (`Could not find shipment_summary.py or orders.csv`):** Make sure all five files are uploaded at the top level (root) of your repository and that their filenames match `shipment_summary.py` and `orders.csv` in exact lowercase. Also avoid opening `index.html` by double-clicking it directly from your local folder (`file://`), as browsers block `fetch()` requests for local files unless served via GitHub Pages or a local web server.
- **Changes do not appear yet:** GitHub Pages takes 1 to 3 minutes to rebuild after you commit changes. Refresh the page using a hard reload (`Ctrl + Shift + R` on Windows/Linux or `Cmd + Shift + R` on Mac) to clear your browser cache.
