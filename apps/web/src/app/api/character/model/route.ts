import { readFile } from "node:fs/promises";
import { resolve } from "node:path";

export async function GET() {
  try {
    const modelPath = resolve(process.cwd(), "../../assets/character/personagem_supino_v01.glb");
    const model = await readFile(modelPath);
    return new Response(model, {
      headers: {
        "Content-Type": "model/gltf-binary",
        "Content-Length": String(model.byteLength),
        "Cache-Control": "public, max-age=3600, stale-while-revalidate=86400",
        "X-Content-Type-Options": "nosniff",
      },
    });
  } catch {
    return Response.json({ error: "Modelo de exercício indisponível neste build." }, { status: 404 });
  }
}
