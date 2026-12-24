`blobs.mjs` is the `@netlify/blobs` package in one file (this site has no package.json and runs no build).

    npm i @netlify/blobs esbuild
    echo 'export { getStore } from "@netlify/blobs";' > e.mjs
    npx esbuild e.mjs --bundle --platform=node --format=esm --target=node20 --outfile=netlify/lib/blobs.mjs
